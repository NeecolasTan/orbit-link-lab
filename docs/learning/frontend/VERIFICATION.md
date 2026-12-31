# Viewer acceptance run

Run `npm run build` followed by `npm run preview`. Open the printed URL in a fresh tab. Keep the console visible.

| Action | Expected result |
|---|---|
| Open synthetic demo | Two paths and a station appear. A reads 400 km and B reads 550 km at t = 0. |
| Resize, drag, zoom and reset | Earth stays circular, labels follow markers and reset restores the camera. |
| Play at 10× | Two uninterrupted wall seconds advance approximately 20 simulated seconds. |
| Pause and seek | Time remains fixed until a seek. Marker and chart cursor move together. |
| Import [demo.csv](ARCHITECTURE.md) | At 30 s A points along −Z and B along +Y. Rotate to inspect the far side. |
| Alternate selections during delayed generation | Only the latest result appears. |
| Import a blank coordinate, duplicate time or missing ID | The page identifies the row and preserves the previous dataset. |
| Replace the dataset ten times | Geometry count settles, one animation loop remains and console shows no uncaught errors. |
| Reach the last frame | The marker sits at the final coordinate and playback pauses. |

Record browser, viewport, build result and any failing action. Confirm a fresh reload opens the demo.

[Track index](README.md)
