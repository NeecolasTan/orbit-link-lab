import assert from "node:assert/strict";
import { existsSync } from "node:fs";
import { chromium } from "playwright-core";
import { preview } from "vite";

const executablePath = [
  process.env.CHROME_PATH,
  "/usr/bin/chromium",
  "/opt/google/chrome/chrome",
  "/usr/bin/google-chrome",
].find((path) => path && existsSync(path));
const browser = await chromium.launch({
  executablePath,
  args: ["--enable-unsafe-swiftshader"],
});
const server = await preview({ preview: { host: "127.0.0.1", port: 0 } });
try {
  const page = await browser.newPage({
    viewport: { width: 1280, height: 900 },
  });
  const failures = [];
  page.on("pageerror", (error) => failures.push(error.message));
  page.setDefaultTimeout(6000);
  const url = server.resolvedUrls.local[0];
  const seek = async (value) =>
    page.locator("#seek").evaluate((slider, t) => {
      slider.value = String(t);
      slider.dispatchEvent(new Event("input"));
    }, value);
  const time = async () => Number(await page.inputValue("#seek"));
  const read = (selector) => page.textContent(selector);
  for (let week = 1; week <= 8; week++) {
    await page.goto(url + "?week=" + week);
    await page.waitForSelector("h1:not(:empty)");
    if (week >= 3) await page.waitForSelector("#stage[data-geometries]");
    if (week === 1) {
      await page.waitForSelector("#parsed:not(:empty)");
      assert.match(await read("#parsed"), /550.0/);
      await page.fill("#source", "invalid");
      await page.click("#parse");
      await page.waitForSelector("#status.error");
    }
    if (week === 2) {
      await page.selectOption("#sat", "B");
      await seek(30);
      assert.equal(await read("#position"), "0 / 0 / 6921");
    }
    if (week === 3) {
      await page.setViewportSize({ width: 390, height: 800 });
      const bounds = await page.locator("#stage canvas").boundingBox();
      assert.ok(bounds.width <= 390);
      await page.mouse.move(160, 380);
      await page.mouse.down();
      await page.mouse.move(220, 410);
      await page.mouse.up();
      await page.mouse.wheel(0, -100);
      await page.click("#reset");
      await page.setViewportSize({ width: 1280, height: 900 });
    }
    if (week === 4) assert.equal(await page.locator("#stage span").count(), 6);
    if (week === 5) {
      await page.check("#trace");
      await page.check("#vary");
      await seek(30);
      assert.equal(await read("#height"), "500.00");
    }
    if (week === 6) {
      await page.selectOption("#speed", "10");
      await page.click("#play");
      await page.waitForFunction(
        () => Number(document.querySelector("#seek").value) > 1,
      );
      await page.click("#play");
      const paused = await time();
      await page.waitForTimeout(100);
      assert.equal(await time(), paused);
      await seek(119.9);
      await page.click("#play");
      await page.waitForFunction(
        () => document.querySelector("#play").textContent === "Play",
      );
      assert.equal(await time(), 120);
    }
    if (week === 7) {
      await page.selectOption("#sat", "B");
      await page.selectOption("#sat", "A");
      await page.selectOption("#sat", "B");
      await page.waitForTimeout(500);
      assert.match(await read("#status"), /Received B/);
      assert.match(await read("#snapshot"), /6921.*6771/);
    }
    console.log("Opened lesson", week);
  }
  const count = () => page.getAttribute("#stage", "data-geometries");
  const initial = await count();
  for (let i = 0; i < 10; i++) {
    await page.setInputFiles("#file", "public/demo.csv");
    await page.waitForFunction(
      () => document.querySelector("#status").textContent === "demo.csv",
    );
    await seek(30);
    assert.equal(await read("#position"), "0 / 6771 / 0");
    await page.click("#demo");
  }
  await page.waitForTimeout(100);
  assert.equal(await count(), initial);
  await page.selectOption("#sat", "B");
  for (const [index, bad] of ["1,A,,0,0", "0,A,1,0,0", "1,,1,0,0"].entries()) {
    const csv = "time_s,id,x_km,y_km,z_km\n0,A,1,0,0\n" + bad;
    await page.setInputFiles("#file", {
      name: "bad.csv",
      mimeType: "text/csv",
      buffer: Buffer.from(csv),
    });
    await page.waitForSelector("#status.error");
    assert.match(await read("#status"), /Row 3/);
    assert.equal(await read("#height"), "550.00");
    await page.click("#demo");
    await page.selectOption("#sat", "B");
  }
  await page.reload();
  await page.waitForSelector("#stage[data-geometries]");
  assert.equal(await read("#height"), "400.00");
  assert.deepEqual(failures, []);
  console.log(
    "Passed all lessons and import checks in Chromium",
    browser.version(),
  );
} finally {
  await browser.close();
  await server.close();
}
