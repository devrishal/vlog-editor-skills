# Trending effects toolkit

For the VFX artist, Editor and Meme and comedy editor.

## How to choose effects
1. Story first: an effect must serve the beat's emotional job, or it stays out.
2. Trend check: before the beat sheet, web-search what is trending in travel/vlog editing ("trending travel vlog editing effects", "viral vlog transitions", "DaVinci Resolve trending effects"). Shortlist 2-3 ideas that fit the story and house style; present them next to this library.
3. Signature effects need the creator's approval in the beat sheet's Effects column.
4. Small polish without asking: whooshes on transitions, punch-ins, subtle light leaks, SFX hits, caption pops, emotion sounds.
5. Max 1-2 signature effects per scene; never stack several on one shot. Awe, reflection and emotional-centre beats stay clean.
6. Each signature effect at most 2-3 times per episode; vary across episodes.

## Text and subject tricks
- **Text behind subject**: duplicate clip on a top track, Magic Mask the subject on the top copy, Text+ between the two. For location titles behind a person or ridge.
- **Tracked text**: Fusion Tracker / Planar Tracker linked to Text+ for place, landmark, car or hotel labels.
- **Walk-past reveal**: animated mask edge (or Magic Mask) following a subject reveals the text.
- **3D text in scene**: Fusion Camera Tracker + Text3D; sparingly, for big reveals.
- **Masked text fill**: footage inside large title letters (intros/outros).
- **Kinetic typography**: word-by-word, typewriter, pop/bounce, slide, scramble; built at 3840x2160.
- **Lower thirds and info pop-ups**: prices (with coin SFX), temperatures, distances, times, jokes.
- **Movie-style glitch callouts** in a fixed corner as a house style.

## Subject and masking
- Clone effect (locked-off shot, split masks per take).
- Subject freeze cutout: freeze, outline glow, name card to introduce people.
- Background swap/blur, colour pop on one hue, outline/stroke glow.
- Tracked face blur for strangers when needed.

## Transitions
- J/L-cuts for scene changes.
- Whip pan / zoom with a whoosh; object pass-through; mask transitions through doorways, windows, caves, sky.
- Match cuts on shape, motion or pose.
- Seamless spin/zoom-through; subtle light flash/leak.
- Iris reveal at most once per episode (usually the title).
- Dip to black/white for time jumps; smash cut for comedy.

## Speed and motion
- Speed ramps on b-roll (Optical Flow); dialogue never above `max_dialogue_speed`.
- Slow-motion establishing shots; hyperlapse/timelapse for drives, sunsets, skies.
- Freeze frame + caption; rewind replay with rewind SFX; punch-in zooms (110-120%).
- Ken Burns and 2.5D parallax on stills; subtle camera shake; picture-in-picture; split screen.

## Stylised looks and graphics
- **Map hop between every stop**: ~3 s clip in the series map style, route line draws from the last stop to the next (earlier route dimmed), new stop pops with name and "EP {N} · STOP x / y", whoosh in and pop on arrival, narrator names the stop if a gap allows. Render one map clip at a time to avoid running out of memory.
- Map flyovers / route animations (e.g. Google Earth Studio exports).
- Photo freeze -> polaroid/scrapbook collage for recaps; polaroid cards for AI or stock images, beside faces, never over them.
- Name-list montages: a poster that swaps picture and name on each spoken name (timed from word timestamps) with a stamp hit; AI portraits in one consistent, approved style.
- Pop-culture references only via screenshots the creator supplies; never generate a real actor's likeness; never frames with nudity.
- **Green-screen memes**: always keyed and composited over the vlog shot (ffmpeg chromakey + despill to ProRes 4444 alpha, or Resolve 3D Keyer), never full-screen with raw green. Keep the meme's own audio; check a frame for clean keying.
- Vertical clips in 16:9: fill the frame (zoom ~3.2x, reframe on the subject) unless a framed story window is intended.
- Story window: vertical talking clip in a framed window over a full-screen scenic of the place being described.
- Punch-in reaction zoom (2-2.2x for 1-2 s) with a comic sticker and a boing + laugh.
- Letterbox 2.39:1 for scenic sequences; subtle grain and light leaks; glitch/RGB split only for energetic beats; doodles for comedy; VHS look only for flashbacks.
- **Animated cost cards**: ticking numbers, coin SFX, footnote with the verified exchange rate and its date. Costs come from the creator; never invent them.
- Meme inserts (if allowed): 2-4 s clips matched to the line, in a speech gap, followed by a laugh; avoid copyrighted animated characters.

## Audio that goes with effects
Whoosh on every whip/zoom/camera flip; riser into reveals, impact on title hits; coins on costs, glitch on callouts, rewind on replays, shutter on freezes; ambience under scenics; strategic silence before reveals; music ducked under speech.

## Effect quality checks
- Build text, masks and graphics at 3840x2160.
- Check Magic Mask edges at 100% zoom (hair, hands, fast motion); refine or drop chattering masks.
- Include Magic Mask, Optical Flow, Super Scale and NR in the render-time estimate.
- Effects never hide dialogue moments, speaking faces or captions.
