# Colour, 4K and delivery standards

For the Colourist, Pipeline engineer and QA reviewer.

## Technical standards
- HDR phone footage (Rec.2100 ST2084): DaVinci YRGB Color Managed v2, timeline Rec.709 Gamma 2.4. Never apply log LUTs to HDR phone clips.
- Audio acceptance test before export (render and measure, with the creator's OK): about -14 LUFS integrated, true peak <= -1 dBTP, no clipping, dialogue clearly above music, music audible in gaps and ducked under speech, no music loops into tails.
- Verify media paths (footage, proxies in `<PROXY_DIR>`, no offline media), check sample frames, confirm free disk space on the `<EXPORT_DIR>` drive.
- Export to `<EXPORT_DIR>/<EXPORT_NAME>` (from `edit.export_name`).

## Cinematic grading
1. Stay in the colour-managed pipeline above.
2. Fixed node order per clip: balance/exposure, white balance, contrast, (NR/stabilise), look, skin, vignette, grain. Correct first, then style.
3. Shot matching: one hero shot per scene; match every source (phones, camera, drone, AI cutaways) to it.
4. Series look on a timeline/group node from `series.look`: film print emulation (Film Look Creator or a 2383-style print LUT) at 30-60%.
5. Skin stays on the vectorscope skin line under every look; light skin smoothing on talking shots.
6. Finishing: subtle halation on highlights, gentle vignette, fine grain (never over NR artefacts).
7. Mood by beat: cooler/desaturated for tension, warmer for happy and emotional-centre beats, within one series look.
8. Check scopes and 100% zoom: no clipped skies, no crushed faces.
9. Organise colour groups by source and mood (e.g. "Ep{N} Drone golden", "Ep{N} Phone night"); pre-clip NR for night clips; timeline nodes for halation, vignette, grain.
10. Creator LUTs in `<LUT_DIR>` are references or starting points; drone log-to-Rec.709 LUTs only on log drone clips.
11. Small targeted colour pops only when they serve the beat.

## 4K / UHD standard
1. Project at 3840x2160 at the footage's native frame rate, set before editing.
2. Native 4K clips stay native; lower-resolution clips get Super Scale (2x for 1080p), sharpness medium.
3. Noise reduction before sharpening: Temporal NR 2 frames, Better, threshold ~10-20; Spatial UltraNR light (~5-10). More only on night/low-light shots.
4. Light sharpening after NR (radius ~0.46-0.48 or Midtone Detail +10 to +20); reject halos; skip extra sharpening on faces.
5. Stabilise shaky handheld shots before NR.
6. Build all text and graphics at 3840x2160.
7. Check sample frames from every source at 100% zoom.
8. Export 3840x2160, H.265 (or H.264), ~60-80 Mbps, timeline frame rate.
9. Show the render-time estimate (Super Scale, NR, Magic Mask and Optical Flow are slow) and get the creator's OK.

## Performance on a low-power GPU (`hardware.low_power_gpu: true`)
- While editing: NR and Halation nodes disabled, Smart Cache off, proxy resolution Quarter, Prefer Proxies. Don't grab frames on the Color page while it is busy.
- If Resolve freezes: stop sending commands, tell the creator, wait for a restart, continue from the last saved state.
- Track every node disabled for performance (list + markers) so they are re-enabled before render.

## Pre-render checklist
1. Re-enable all performance-disabled NR and Halation nodes.
2. Replace every placeholder (meme slots, VO slots) or get the creator's OK.
3. No offline media; all markers done or approved.
4. Show render time and disk space; get the creator's OK; then render.

## Marker convention
Cyan: done. Yellow: needs the creator's decision. Red: needs manual GUI work. Purple: meme slot. Blue: VO slot. Green: music notes.
