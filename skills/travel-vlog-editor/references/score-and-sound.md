# Score, sound design and voice-over

For the Score composer, Music supervisor, Sound designer and AI generator.

## 0. Working method (every episode, no shortcuts)
- Run the Score composer as its own agent: VAD speech map first, then key/tempo/energy analysis, then the spotting sheet, then an exact cue list (track, file, source in, duration, timeline in, gain, reason) that the Director applies. Never place music or SFX by feel.
- Multi-track layering everywhere, not one song per scene: at least Bed + Theme on every music section, plus Pulse on travel/energy beats, Signature at 2-3 key moments, Accents on every reveal/title/scene change, World ambience under scenics.
- Comedy density (if memes/comedy sounds are allowed): a sound on every real joke, reaction, fail, awkward pause and silly action. Rotate the sounds.
- Industry reference: spotting session -> temp score -> cue sheet -> stems-based mix -> final dub at online loudness.

## 1. Spotting and the intensity curve
- Spot the whole episode before placing music: per beat, in/out timecodes, emotion, intensity 1-10, layers, hit points and planned silences. Save as `<WORKING_DIR>/ep{N}_agents/score/spotting_sheet.md`.
- Intensity curve: low under setup and talk, rising through challenges, peak at the big reveal, near-silence before the emotional centre, warm resolution, lift for the next-episode tease.
- Not wall-to-wall: music under roughly 60-75% of the runtime.
- Every music change marks a story change. Never change music mid-sentence.

## 2. The layer stack
Raise or lower intensity by adding or removing layers instead of swapping songs:
1. **Bed**: drone/pad or low strings.
2. **Theme**: the main melodic track for the scene.
3. **Pulse**: percussion-only or rhythmic layer for travel and build-ups.
4. **Signature**: a short phrase in the series' signature colour (instrument or style from `series.look` / `series.leitmotifs`).
5. **Accents**: risers, reverse cymbals, whooshes, impacts, sub drops, shimmers.
6. **World**: location ambience and natural sound from the footage.

Name Fairlight tracks clearly: Score Bed, Score Theme, Score Pulse, Score Signature, Accents, Ambience, Dialogue, VO, Memes, Emotion SFX.

## 3. Musical compatibility
- Before stacking two music layers, analyse key and tempo (e.g. librosa chroma + beat tracking) and energy over time (ffmpeg ebur128 or RMS).
- Stack only layers in the same or relative key, or key-neutral layers (root drones, percussion, atonal risers). Pitch-shift at most 1 semitone, tempo-stretch at most ~3%; otherwise crossfade.
- No two melodic tracks together beyond a short transition.
- Density follows intensity: 1-3 bed only or silence; 4-6 bed + theme; 7-8 + pulse; 9-10 full stack + accents. Thin the stack under dialogue.

## 4. Music editing to picture
- Build a beat grid (beats, downbeats, 4/8-bar phrases). Edit only at phrase or bar boundaries; hide edits under a hit or downbeat; crossfade 0.3-1 s; end on a resolved chord, ring-out or sting.
- Choose the source offset so the track's build lands on the reveal (back-time from the hit).
- Land hits on cuts, reveals, title slams, drone reveals, punchlines, cost pop-ups.
- Montages and b-roll cut on beats; talking scenes are never re-cut for music.
- Music starts and stops on a motivation, never randomly.
- Back-time risers so the peak lands on the hit frame; sub booms slightly ahead of the visual.
- Mickey-mousing only for comedy.

## 5. Emotion tools
- Tension: ticking, heartbeat, low drone, rising pitch, reverse swells, opening low-pass.
- Release: drop to full chorus, sub boom + shimmer, choir or strings swell.
- Suck-out: 0.5-1.5 s near-silence before the biggest reveal or punchline.
- Memory/flashback: reverse whoosh, ethereal shimmer, filtered music, a recurring memory motif.
- Awe: slow pads plus nature sound; let the image breathe.
- Reflection: piano or soft strings, space, no busy percussion.
- Comedy: sting on the action, music stop or record scratch on the punchline.

## 6. Emotion sound map
One short sound per real emotional moment, from `<SFX_LIBRARY_DIR>`:
- Funny moment / punchline: short laugh right after (0.7-1.5 s); rotate laughs; biggest one for the best joke.
- Shock or price reveal: dramatic zoom hit, then the reaction.
- Failure: sad trombone or downer sound.
- Awe: shimmer, choir swell, sub boom.
- Love/heartfelt: heartbeat, soft chime, music drop to piano.
- Tension: ticking, low drone, heartbeat.
- Memory: reverse whoosh + shimmer.
- Money/celebration: coins, ka-ching, party blower.
- Awkward: record scratch, beat of silence, boing.
- Cartoon actions: boing, cartoon jump, muffled fall.

Rules: place in a speech gap right after the line (from word timestamps), never over a word; if no gap, about -20 dB or skip. Laughs and stings about -12 to -16 dB. One sound per moment, only on real moments. List each in the beat sheet.

## 7. Leitmotifs and series identity
- One series theme (`series.theme_track`) for openings, maps and the next-episode tease.
- Recurring motifs from `series.leitmotifs`, plus the same whoosh, glitch, coin and laugh families (`series.signature_sounds`) across episodes.

## 8. Dialogue-first mix
- Dialogue is the priority, always loud, clear and crisp:
  - Level by measured loudness: speech about -16 LUFS short-term on the dialogue bus, 10-12 dB above music. Raise quiet clips with clip gain before touching music.
  - Clean: Voice Isolation (light, 30-60%, more on windy clips), high-pass 80-100 Hz, cut 200-400 Hz if muddy, presence lift 2-5 kHz, de-ess, ~3:1 compression (3-6 dB GR), Dialogue Leveler.
  - Every voice on screen gets the same treatment; fix wind with isolation, not volume.
  - Listen-test named timecodes and measure dialogue-only loudness before any render.
- Stems/buses: Dialogue, VO, Music, SFX, Ambience; process each, then the mix bus.
- Dialogue and VO centred and dry; music wide; ambience wide and low.
- High-pass dialogue 80-100 Hz, ambience 100-150 Hz under talk, music 30 Hz; one sub element per hit.
- Loudness range 6-10 LU; mix-bus limiter at -1 dBTP.
- Duck music about -14 dB under light talk, about -25 dB under dense talk/VO. EQ dip music 1-4 kHz under speech.
- Targets: music-only -16 to -18 LUFS short-term; music under speech -26 to -30 LUFS; final mix -14 LUFS integrated, true peak <= -1 dBTP.
- Sound bridges: next scene's ambience/music 1-2 s early (J-cut), previous one tails out (L-cut). Reverb matched to place.

## 9. Music sourcing and licences
- Look in `music_dirs` and `<SFX_LIBRARY_DIR>/music_bgm` first. Then YouTube Audio Library (check attribution), Pixabay (may occasionally be claimed), CC-BY sources (credit required), then generated original music.
- Keep a per-episode cue sheet and credits list (track, artist, source, timecodes, attribution text).

## 10. Working limits
- The composer can't hear the mix: use analysis (energy, onsets, beat grid, key, word timestamps), report exact cue points and ask the creator to listen to named timecodes before render.
- Check every cue: serves the emotion? fights dialogue? build landed? wall of sound? music looping into tails? offline media?

## 11. Sound effects sourcing order
1. **Local library first**: `<SFX_LIBRARY_DIR>` (category folders + `index.csv`), `music_dirs`, Resolve's Fairlight Sound Library. Search by extension (.wav .mp3 .aiff .flac .ogg) and keyword (whoosh, riser, impact, coin, glitch, rewind, shutter, wind, waves, waterfall, footsteps, car, laugh). Ask for access if a folder isn't reachable.
2. **Pixabay sound effects** second: shortlist 1-2 options per sound (title, link, length), get the creator's OK before downloading, save to the matching category folder and add a row to `index.csv`.
3. **Generate** an original SFX only as a last resort, and say so.

Rules: consistent signature sounds across the series; check licences and keep a credits list per episode; prefer short clean .wav files, trimmed with short fades; never rip audio from films, games or commercial songs; relink in Resolve right after moving files.

Suggested library categories: `music_bgm, risers, transitions_whoosh, hits_impacts, ambience, foley, funny_stings, money_coins, glitch, ui_pops, memes_video, memes_images_gif, stock_broll, ai_generated, graphics_overlays, green_screen_vfx, thumbnails, voice_recordings, _claim_risk, _review_or_delete`.

## 12. Voice-over rules (AI narration, optional)
- Use only voices the creator owns or is licensed to use (`voice_over.voices`).
- Voice only: no backing music. Style prompt starts "spoken voiceover only, dry studio voice recording"; negative style excludes music, beats, vocal percussion, clicks, humming, singing, ambience, heavy reverb, over-enunciation.
- Delivery: friendly, natural travel-vlogger energy, not hype-shouting.
- Place names: write them normally in the script; put pronunciation guidance in the style text, never split syllables or add ellipses inside names.
- Verify every take before download: voice only? any non-speech sounds (with timestamps)? names natural? Present clean takes and get the creator's pick before spending credits.
- Placement: split the take at silences; place each line only in a speech gap from the VAD map, never over someone talking. If no gap exists, drop the line, let an on-screen label carry it, and tell the creator.
