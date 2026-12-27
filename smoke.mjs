import { chromium } from "playwright-core";
const browser = await chromium.launch({
  executablePath: process.env.CHROME_PATH || "/usr/bin/chromium",
  args: ["--no-sandbox", "--enable-unsafe-swiftshader"],
});
const page = await browser.newPage({ viewport: { width: 1360, height: 940 } });
page.on("pageerror", console.error);
page.on("console", (m) => console.log(m.text().slice(0, 180)));
await page.goto("http://localhost:4173/");
import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
await page.getByText("10.30 dB", { exact: true }).waitFor();
await page.screenshot({ path: "/tmp/app.png" });
await page.click("#play");
await page.waitForFunction(
  () => document.querySelector("#clock").innerText !== "00:00:00",
);
await page.click("#reset");
await page.selectOption("#preset", "1");
await page.getByText("-5.70 dB", { exact: true }).waitFor();
await page.click("#share");
const link = await page.inputValue("#url");
await page.goto("about:blank");
await page.goto(link);
await page.getByText("-5.70 dB", { exact: true }).waitFor();
await page.selectOption("#preset", "0");
await page.getByText("10.30 dB", { exact: true }).waitFor();
async function download(id) {
  await page.click("#export");
  const file = page.waitForEvent("download");
  await page.click("#" + id);
  return (await file).path();
}
const csv = await download("csv");
import { readFileSync } from "node:fs";
const results = readFileSync(csv, "utf8").trim().split("\n");
const native = execFileSync("cargo", ["run", "--quiet"], {
  maxBuffer: 8e6,
  encoding: "utf8",
})
  .trim()
  .split("\n");
assert.equal(results[0], native[0]);
assert.equal(results.length, 722);
results.slice(1).forEach((row, i) => {
  const expected = native[1 + i * 12].split(",").map(Number);
  row
    .split(",")
    .forEach((v, j) => assert.ok(Math.abs(+v - expected[j]) < 1e-6));
});
const json = await download("json");
await page.selectOption("#preset", "2");
await page.setInputFiles("#file", json);
await page.getByText("10.30 dB", { exact: true }).waitFor();
await page.setViewportSize({ width: 375, height: 820 });
await page.click("nav button:nth-child(3)");
await page.screenshot({ path: "/tmp/mobile.png", fullPage: true });
assert.ok(
  await page.evaluate(() => document.documentElement.scrollWidth <= 375),
);
console.log("Browser checks and 721 native comparisons passed");
await browser.close();
