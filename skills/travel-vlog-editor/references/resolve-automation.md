# DaVinci Resolve automation and file management

For the Pipeline engineer.

## Resolve scripting API notes
- Always `SetCurrentTimeline` before editing: `MediaPool.AppendToTimeline` and `DeleteClips` act on the current timeline; track enable states read wrong on non-current timelines.
- `AppendToTimeline` places clips (startFrame/endFrame in source frames at the clip's own fps, trackIndex, recordFrame, mediaType 1 video / 2 audio). It does not ripple-insert. To change part of a clip's volume, split it by deleting and re-appending segments with continuous source offsets.
- Clip gain: `TimelineItem.SetProperty("AudioVolume", dB)`. Position: Pan, Tilt, ZoomX, ZoomY; crops clamp (CropTop/CropBottom max about 540).
- Stills appended by API come in at a fixed default length and can show Media Offline past the first frame: render stills (polaroid cards, AI images) to short ProRes 4444 alpha .mov clips with ffmpeg (1920x1080 is enough and much faster) and place those instead.
- Speed ramps: `SetSpeed` with Optical Flow on b-roll only, never on dialogue.
- Magic Mask: `CreateMagicMask` only works after subject points are clicked in the Color page GUI; then add an Alpha Output and connect the key; never click Invert by mistake. Do these GUI steps with the creator (or via computer use with their permission).
- No keyframes, retime curves, qualifiers or NR parameters via the API: do them in the GUI or mark them red for the creator.
- Check results with frame grabs after every visual change.
- Duplicate a timeline as a backup before any large replace (music, memes, structure).

## File and library management
- New sounds and assets go into `<SFX_LIBRARY_DIR>` category folders; give unclear files descriptive names that keep the original ID; log moves in a dated `_reorganised_<DATE>.txt`; add sounds to `index.csv`.
- Corrupt files, duplicates and junk go to `_review_or_delete` for the creator; claim-risk audio goes to `_claim_risk`.
- Moving files: copy, verify size, delete verified originals only after the creator's OK; keep personal voice memos unless told otherwise.
- After any move or rename, relink every affected media pool clip (`ReplaceClip`) and confirm no offline media.
- Deleting needs the creator's permission; if not granted, leave the files and say so.
