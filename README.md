# Garage Cycling Hero

A personal indoor cycling app: ride a real trail in 3D from the garage, with a
smart trainer, heart rate and Zwift Click shifting over Web Bluetooth.

**Ride it:** https://daltonanthony14-spec.github.io/garage-cycling-hero/

Open that link in **Chrome** (Android tablet or laptop). Bluetooth only works
in Chrome over https, which is why the app lives here instead of in the
claude.ai viewer. In Chrome's ⋮ menu, tap **Add to Home screen** for a
full-screen app icon.

## What's in it

- Real Raging River loop (10.4 km, 477 m climbing) from a GPX ride plus USGS
  3DEP 1 m lidar terrain.
- Gravel (drop bars) or MTB (flat bars) ride modes, cockpit view.
- Power-to-speed physics with rider and bike weight.
- Trainer: Bluetooth FTMS (tested on a JetBlack Victory), sim grade control,
  virtual gears for a Zwift Cog.
- Zwift Click v2 shifting (up to two units), heart rate strap.
- "Device test · no 3D" screen (`#test`, key D) for pairing and logging.
- Graphics: High or Tablet (faster).

## Files

| Path | What it is |
| --- | --- |
| `index.html` | The built app that GitHub Pages serves. Self-contained, works offline. |
| `src/src.html` | The app source. Edit this, then rebuild. |
| `data/raging-river/` | Trail data (`trail.json`) and the scripts that made it. The source GPX ride is kept private, not in this repo. |
| `vendor/three.min.js` | three.js r158 (MIT), inlined by the build. |
| `tools/build.py` | Builds `index.html` from the source and data. |
| `manifest.webmanifest`, `icons/` | Home-screen app name, icon and full-screen mode. |

## Rebuilding

```
python3 tools/build.py
```

Then commit `index.html` along with the source change. GitHub Pages updates the
live link a minute or two after each push to `main`.
