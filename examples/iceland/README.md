# Example: Iceland road-trip vlog series

This example shows how the `travel-vlog-editor` skill was tuned for a multi-day Iceland trip: one episode per day, footage from two phones and a drone, edited in DaVinci Resolve Studio. Copy [`vlog.config.yaml`](vlog.config.yaml) to your project root and replace the `<PLACEHOLDERS>`.

## Series-specific choices

**Look.** Cool teal shadows, warm natural skin, muted greens, slightly lifted blacks and soft highlight roll-off. Location LUTs (waterfalls, black-sand beaches) are references only, never applied to HDR phone clips. A drone log-to-Rec.709 LUT is used on log drone clips only.

**Story patterns that worked.**
- Acts per day: Day → Evening → Night → Turn → Lift and sign-off, with a one-line theme per episode.
- Hook as a question that a later act answers (e.g. "Why does this town light up in red at night?").
- Missed aurora handled as a real sad beat: "No aurora tonight… 💔" on screen, sad piano, the honest line, then a lift. A flashback to an earlier aurora is labelled and never contradicts it.
- A map hop before every stop so no jump between places is unexplained.

**Place names in voice-over.** Write names normally in the script (Möðrudalur, Krafla, Hverir, Grjótagjá, Hverfjall, Dimmuborgir, Skógafoss) and put pronunciation guidance in the voice style text: each name "once, as one smooth natural word, like a local guide".

**Fact checking.** Every on-screen claim (geology, history, temperatures, folklore such as the 13 Yule Lads, prices with the exchange rate and its date) is verified by web search and drone GPS before it is built.

**Effects used.**
- Location title behind a mountain ridge (text behind subject).
- Map hop with a route line drawing stop by stop.
- A poster montage for the 13 Yule Lads: one AI portrait per name in a consistent style, swapped on each spoken name with a stamp hit.
- Animated cost cards with coin SFX and a dated exchange-rate footnote.
- Letterbox and speed ramps on drone hero shots; ambience-only slow-motion establishing shots.

**Sound.** The waterfall, wind and footsteps on snow are kept as the World layer under scenics. A near-silent suck-out comes before the biggest reveals. The series theme plays on openings, map hops and the next-episode tease.

## Folder layout used

```
<RAW_FOOTAGE_DIR>/main_phone/day{N}/
<RAW_FOOTAGE_DIR>/second_phone/day{N}/
<DRONE_FOOTAGE_DIR>/day-{N}/
<WORKING_DIR>/ep{N}_agents/<role>/        # agent outputs
<SFX_LIBRARY_DIR>/<category>/ + index.csv
<EXPORT_DIR>/Iceland_Day{N}_Final.mp4 (+ .srt, Shorts)
```
