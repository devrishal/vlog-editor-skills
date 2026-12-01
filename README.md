# Vlog Editor Skills

[![Validate skills](https://github.com/devrishal/vlog-editor-skills/actions/workflows/validate.yml/badge.svg)](https://github.com/devrishal/vlog-editor-skills/actions/workflows/validate.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Agent Skills](https://img.shields.io/badge/format-Agent%20Skills-8A2BE2)](https://agentskills.io)

**Turn an AI agent into a full post-production team for your travel and daily-life vlogs in DaVinci Resolve.**

You give it raw footage from your phone, camera or drone. It plans the story with you, edits without ever cutting someone mid-sentence, scores and mixes like a film, grades the footage cinematically, and delivers a 4K episode with subtitles, Shorts and publishing assets. It stops for your approval before anything important happens.

---

## Contents

1. [What is this?](#1-what-is-this)
2. [What you get](#2-what-you-get)
3. [How it works](#3-how-it-works)
4. [The agent team](#4-the-agent-team)
5. [Requirements](#5-requirements)
6. [Install](#6-install)
7. [Configure (placeholders)](#7-configure-placeholders)
8. [Use it](#8-use-it)
9. [What the agent produces](#9-what-the-agent-produces)
10. [The rules it always follows](#10-the-rules-it-always-follows)
11. [Inside the skill (file by file)](#11-inside-the-skill-file-by-file)
12. [Customising for your own style](#12-customising-for-your-own-style)
13. [Worked example: Iceland](#13-worked-example-iceland)
14. [Privacy](#14-privacy)
15. [FAQ and troubleshooting](#15-faq-and-troubleshooting)
16. [Repository layout](#16-repository-layout)
17. [Contributing](#17-contributing)
18. [License](#18-license)

---

## 1. What is this?

An **Agent Skill** is a folder of instructions (a `SKILL.md` plus optional reference files) that teaches an AI agent how to do one kind of job well. The format is an open standard ([agentskills.io](https://agentskills.io)) supported by Claude (Claude Code, Claude.ai and the desktop app), GitHub Copilot and other coding agents.

This repo contains one skill, **`travel-vlog-editor`**, which teaches an agent to edit vlogs the way a professional post-production team would: **story first**, with picture and sound designed together.

It was built and refined while editing a real multi-day Iceland road-trip series, then generalised so anyone can use it.

## 2. What you get

| Area | What the agent does |
|---|---|
| **Story** | Finds the hook, builds an arc (Hook → Setup → Challenges → Turn → Resolution), plants setups and pays them off, and gives each episode one emotional centre |
| **Editing** | Cuts only in silent gaps using a speech map and word timestamps, uses J/L-cuts, puts b-roll over talking, adds pattern breaks to keep viewers watching, and recaps the previous episode |
| **Music** | Uses film-composer methods: a spotting sheet, an intensity curve, and layered music (bed, theme, pulse, signature, accents, world). It only stacks tracks whose key and tempo match, edits music on phrase boundaries, and lands hits on cuts and reveals |
| **Sound design** | Emotion sounds (laughs, shocks, awe, tension), ambience, foley, sound bridges and a dialogue-first mix at -14 LUFS |
| **Colour** | HDR colour management, shot matching across cameras, a consistent series look, careful skin tones, and scope checks |
| **4K delivery** | Super Scale, noise reduction and sharpening in the right order, with every source checked at 100% zoom |
| **Effects** | Trending effects (text behind the subject, tracked labels, map hops, cost cards, speed ramps, match cuts) chosen to serve the story, with limits so they stay special |
| **Facts** | Every claim on screen or in voice-over is checked by web search and footage GPS |
| **Publishing** | SRT subtitles, 3-5 vertical Shorts, title options, thumbnail concepts, chapters, a description with music credits, and an upload checklist |

## 3. How it works

The agent acts as a **Director**. It runs a set of specialists (as sub-agents where the tool supports them) and passes each one only the information it needs.

```mermaid
flowchart TD
    A[0. Pipeline engineer<br/>project, proxies, backups] --> B[1. Footage logger + Drone specialist<br/>clip log, transcript, speech map]
    B --> C[2. Story writer + Fact checker<br/>+ first music, effects and comedy plans]
    C --> D{{STOP: you approve the beat sheet}}
    D --> E[3. Build in a picture–sound sync loop<br/>Editor · Composer · Sound · VFX · Drone · AI]
    E --> F[4. Colourist]
    F --> G[5. Retention reviewer<br/>watches like a first-time viewer]
    G --> H[6. QA reviewer<br/>independent final check]
    H --> I{{STOP: you approve the render}}
    I --> J[7. Subtitles · Shorts · Packaging and publish]
```

### The picture–sound sync loop

Picture and sound are built together, not one after the other:

1. The Story writer and Score composer decide, beat by beat, where music starts and stops, how intense it is, and where silence goes.
2. The Editor builds a rough cut.
3. The Composer analyses the chosen music (beats, phrases, energy, key) and returns hit points.
4. The Editor nudges b-roll cuts onto the beats (never cutting dialogue). The VFX artist times titles to the same points, and the Sound designer places effects in the speech gaps.
5. The Composer refits the music to the final picture and sets the mix.
6. Steps 3-5 repeat after every picture change. **Story and dialogue always win.**

## 4. The agent team

| # | Role | Job |
|---|---|---|
| 1 | **Director** | Owns the plan, approvals and hand-offs. The only role that talks to you |
| 2 | **Footage logger** | Lists every clip, transcribes speech with word timestamps, builds the speech map and tags the best moments |
| 3 | **Story writer** | Writes the arc, beat sheet and voice-over script, and lists lines that might be cut so you can approve them |
| 4 | **Editor** | Builds the timeline from the approved beat sheet |
| 5 | **VFX artist** | Checks current trends and applies effects from the toolkit |
| 6 | **Score composer** | Writes the spotting sheet, layer plan, beat grid and music cue sheet |
| 7 | **Music supervisor** | Finds and clears licence-safe music and keeps the credits |
| 8 | **Sound designer** | Handles SFX, ambience, emotion sounds, dialogue cleanup and the audio acceptance test |
| 9 | **AI generator** | Makes voice-overs, original stingers, AI cutaways and map animations, always with your approval |
| 10 | **Colourist** | Grades the episode to the series look and the 4K standard |
| 11 | **Retention reviewer** | Watches with sound on and flags slow, confusing or flat moments |
| 12 | **QA reviewer** | Does an independent check before render, without having built the edit |
| 13 | **Subtitles** | Writes YouTube-ready `.srt` files, translated naturally |
| 14 | **Shorts** | Cuts 3-5 vertical Shorts with a strong hook and a loopable ending |
| 15 | **Packaging and publish** | Writes titles, thumbnail ideas, chapters, the description and the upload checklist |
| 16 | **Drone specialist** | Rates drone shots by type and story use, and checks locations from GPS |
| 17 | **Fact checker** | Verifies every claim with sources |
| 18 | **Meme and comedy editor** | Times memes and comedy (optional, off by default) |
| 19 | **Pipeline engineer** | Handles Resolve settings, scripting, proxies, relinking, disk space and render estimates |

Full role descriptions: [`references/agents.md`](skills/travel-vlog-editor/references/agents.md).

## 5. Requirements

| Need | Why |
|---|---|
| **DaVinci Resolve Studio** | The paid version includes the scripting API, Magic Mask, Super Scale and Voice Isolation that the skill uses |
| **An agent that supports skills** | Claude Code, Claude.ai or the desktop app, GitHub Copilot, or any agent that reads `AGENTS.md` |
| **ffmpeg** | Audio loudness measurement, keying, rendering stills to clips |
| **Speech-to-text with word timestamps** (e.g. Whisper) | Transcripts and the speech map, so the agent never cuts mid-word |
| **Python + librosa** *(recommended)* | Analysing music key, tempo and beats |
| **A way for the agent to control Resolve** *(optional)* | A Resolve MCP server or computer use, so the agent can build the timeline itself. Without it, the agent gives you exact cue lists and instructions |
| **A voice/TTS tool** *(optional)* | AI voice-over. Only use voices you own or are licensed to use |

## 6. Install

### Claude Code

```text
/plugin marketplace add devrishal/vlog-editor-skills
/plugin install travel-vlog-editor@vlog-editor-skills
```

### Claude.ai or the Claude desktop app

1. Download **`travel-vlog-editor.zip`** from the [latest release](https://github.com/devrishal/vlog-editor-skills/releases/latest).
2. Open **Settings → Capabilities → Skills**, choose **Upload skill**, and select the zip.
3. Make sure code execution is turned on.

### GitHub Copilot

Clone this repo, or copy `skills/travel-vlog-editor/`, `AGENTS.md` and `.github/` into your project.
- Copilot reads `.github/copilot-instructions.md` automatically.
- Pick the **travel-vlog-editor** custom agent from the agent picker (`.github/agents/travel-vlog-editor.agent.md`).

### Other agents (Cursor, Codex, Gemini CLI and others)

Copy `skills/travel-vlog-editor/` into your project and keep `AGENTS.md` at the root. Most agents read `AGENTS.md` automatically.

## 7. Configure (placeholders)

Everything personal (names, folders, voices, series style) lives in **one file** in your project, never inside the skill.

```bash
cp skills/travel-vlog-editor/assets/vlog.config.example.yaml ./vlog.config.yaml
```

Then replace every `<PLACEHOLDER>`:

| Key | Placeholder | What to put there |
|---|---|---|
| `creator.name` | `<CREATOR_NAME>` | Your name or channel persona |
| `co_creators` | `<CO_CREATOR_NAME>` | People who regularly appear or film (optional) |
| `series.name` | `<SERIES_NAME>` | e.g. "Japan Trip" |
| `series.theme_track` | `<SERIES_THEME_TRACK>` | A licence-safe track for openings, maps and next-episode teases |
| `series.look` | `<SERIES_LOOK>` | Your colour style in words |
| `series.signature_sounds` | `<SFX_FILE>` | The whoosh, glitch and coin sounds you reuse every episode |
| `languages.spoken` | `<LANGUAGE_1>` … | Languages spoken in your footage |
| `languages.subtitles` | `<SUBTITLE_LANGUAGE>` | Subtitle languages to produce, e.g. `[en]` |
| `footage.*` | `<RAW_FOOTAGE_DIR>`, `<DRONE_FOOTAGE_DIR>` | One folder per source. `{N}` becomes the episode number |
| `working_dir` | `<WORKING_DIR>` | Where transcripts and agent outputs are saved |
| `export_dir` | `<EXPORT_DIR>` | Final renders, subtitles and Shorts |
| `proxy_dir` | `<PROXY_DIR>` | Resolve proxy media |
| `lut_dir` | `<LUT_DIR>` | Your LUTs |
| `sfx_library` | `<SFX_LIBRARY_DIR>` | Your sound-effects library |
| `music_dirs` | `<MUSIC_DIR>` | Folders with music you're allowed to use |
| `edit.episode_length_minutes` | – | Target length, default 12-15 |
| `edit.max_dialogue_speed` | – | Default 1.05x |
| `edit.memes_allowed` | – | `false` by default. `true` turns on the comedy editor |
| `edit.export_name` | – | e.g. `"MySeries_Ep{N}_Final"` |
| `voice_over.*` | `<VOICE_TOOL>`, `<VOICE_NAME>` | Optional AI narration |
| `hardware.low_power_gpu` | – | `true` turns on laptop-friendly rules: proxies, and heavy effects off while editing |

> The agent **won't start** while any `<PLACEHOLDER>` is left. If the file is missing, it asks you for the values and writes it for you.
> `vlog.config.yaml` is in `.gitignore`, so your real paths are never committed.

### Suggested sound library layout

```text
<SFX_LIBRARY_DIR>/
├── music_bgm/  risers/  transitions_whoosh/  hits_impacts/
├── ambience/   foley/   funny_stings/        money_coins/
├── glitch/     ui_pops/ memes_video/         memes_images_gif/
├── stock_broll/  ai_generated/  graphics_overlays/  green_screen_vfx/
├── thumbnails/   voice_recordings/
├── _claim_risk/        # meme sounds and other audio that may get a copyright claim
├── _review_or_delete/  # suspected junk, for you to decide
└── index.csv           # file, category, source, licence notes
```

## 8. Use it

Ask in plain language:

> Edit episode 3 of my Japan trip using the travel-vlog-editor skill.

> Make a beat sheet for day 5. The emotional centre is the sunrise hike.

> Re-score the second half of episode 2; the music fights the dialogue.

> Make Shorts and a YouTube description for the final episode 4.

**What happens:**

1. The agent checks your config and folders and backs up the Resolve project.
2. It logs and transcribes the footage and builds the speech map.
3. It asks what the emotional centre of the episode is.
4. It shows you a **beat sheet** covering story, music, sound, effects, and any lines it suggests cutting. **Nothing is built until you say OK.**
5. It builds the edit, score, sound and grade, then reviews the cut for retention and quality.
6. It shows you the render-time estimate and the QA results. **Nothing renders until you say OK.**
7. After export, it creates subtitles, Shorts and publishing assets.

You can say **"stop"** at any point and it will stop.

## 9. What the agent produces

Agent outputs are saved under `<WORKING_DIR>/ep{N}_agents/<role>/`:

| File | Made by |
|---|---|
| Clip log, transcript (word timestamps), speech map, moments list | Footage logger |
| `drone_best.md` (rated drone shots) | Drone specialist |
| Beat sheet, voice-over script, list of lines to approve | Story writer |
| `spotting_sheet.md`, layer plan, beat grid, music cue sheet | Score composer |
| Music and SFX credits list | Music supervisor and Sound designer |
| Fact-check report with sources | Fact checker |
| Retention notes with timestamps | Retention reviewer |
| QA report | QA reviewer |

Final deliverables in `<EXPORT_DIR>`:

- `<EXPORT_NAME>.mp4`: 3840×2160, H.265, -14 LUFS
- `<EXPORT_NAME>_<lang>.srt`: subtitles
- 3-5 vertical Shorts at 1080×1920
- Titles, thumbnail concepts, chapters, description and upload checklist

### Beat sheet format

Each beat lists: scene name · emotional job · intensity (1-10) · start/end time · shots and b-roll · cut rhythm and J/L-cuts · audio plan (dialogue, ambience, music layers, hit points, silences, ducking, SFX with file and source) · on-screen text · memes · effects (and why each one serves the beat) · items that need your approval.

### Resolve marker colours

| Colour | Meaning |
|---|---|
| Cyan | Done |
| Yellow | Needs your decision |
| Red | Needs manual work in the Resolve GUI |
| Purple | Meme slot |
| Blue | Voice-over slot |
| Green | Music notes |

## 10. The rules it always follows

1. **Never cuts mid-sentence or mid-word.** It only cuts in silences longer than 0.6 s.
2. **Never drops a line silently.** It lists anything it wants to cut and asks you.
3. **Dialogue speed is at most 1.05x**, and dialogue always sits on top of the mix.
4. **Uses only licence-safe music and sounds.** No commercial songs or long rips.
5. **Asks for your approval** on the beat sheet, every voice-over script, and before any render.
6. **Backs up the timeline** before big changes.
7. **Never guesses facts.** Everything on screen is verified.
8. **Never deletes your files** without explicit permission, and checks copies before removing originals.
9. **Never generates a real person's likeness**, and avoids copyrighted cartoon characters.

Audio acceptance targets: **-14 LUFS integrated, true peak ≤ -1 dBTP**, dialogue 10-12 dB above music, music ducked about -14 dB under light talk and about -25 dB under dense talk or voice-over.

## 11. Inside the skill (file by file)

The skill uses **progressive disclosure**: the agent always reads `SKILL.md`, but opens a reference file only when the current step needs it. This keeps the agent focused and saves tokens.

| File | What's in it | Read by |
|---|---|---|
| [`SKILL.md`](skills/travel-vlog-editor/SKILL.md) | Config loading, hard rules, team and flow, sync loop, story principles, beat sheet format, final checklist | Every agent |
| [`assets/vlog.config.example.yaml`](skills/travel-vlog-editor/assets/vlog.config.example.yaml) | The placeholder config template | You, once |
| [`references/agents.md`](skills/travel-vlog-editor/references/agents.md) | Detailed job description for all 19 roles | The Director, when briefing an agent |
| [`references/score-and-sound.md`](skills/travel-vlog-editor/references/score-and-sound.md) | Spotting, layer stack, key and tempo checks, music editing, emotion tools and sound map, leitmotifs, dialogue-first mix, sourcing and licences, voice-over rules | Composer, Music supervisor, Sound designer, AI generator |
| [`references/color-and-delivery.md`](skills/travel-vlog-editor/references/color-and-delivery.md) | HDR pipeline, grading node order, shot matching, 4K/UHD standard, low-power GPU rules, pre-render checklist, marker colours | Colourist, Pipeline engineer, QA |
| [`references/effects-toolkit.md`](skills/travel-vlog-editor/references/effects-toolkit.md) | How to choose effects, a trend check, and the library (text tricks, masking, transitions, speed, graphics, audio pairings) with Resolve methods and quality checks | VFX artist, Editor, Comedy editor |
| [`references/resolve-automation.md`](skills/travel-vlog-editor/references/resolve-automation.md) | Scripting API quirks (timelines, clip gain, stills, Magic Mask limits) and file and library management | Pipeline engineer |

## 12. Customising for your own style

- **Your look:** describe it in `series.look`, put your LUTs in `<LUT_DIR>`, and the Colourist will match it.
- **Your sound identity:** set `series.theme_track`, `series.leitmotifs` and `series.signature_sounds`. The same whoosh, glitch, coin and laugh families make episodes feel like one series.
- **Comedy:** set `edit.memes_allowed: true` to turn on the Meme and comedy editor.
- **Length and pace:** change `episode_length_minutes` and `max_dialogue_speed`.
- **Laptop editing:** keep `hardware.low_power_gpu: true` so heavy effects stay off until the final render.
- **Deeper changes:** edit the reference files in your copy. For example, add your own effects to `effects-toolkit.md` or change the loudness targets in `score-and-sound.md`.
- **Other genres:** copy `skills/travel-vlog-editor` to a new folder (e.g. `cooking-vlog-editor`), rename the `name:` field, and adjust the story principles.

## 13. Worked example: Iceland

[`examples/iceland/`](examples/iceland) shows the skill tuned for a multi-day Iceland road trip with two phones and a drone:

- **Look:** cool teal shadows, warm skin, muted greens, soft roll-off, print film at about 40%
- **Story patterns:** acts per day, hook-as-question, and a missed aurora handled as a real sad beat followed by a lift
- **Voice-over:** Icelandic place names (Möðrudalur, Grjótagjá, Dimmuborgir and others) pronounced naturally via the style prompt
- **Effects:** titles behind mountain ridges, stop-by-stop map hops, a Yule Lads poster montage, and cost cards with dated exchange rates
- **Sound:** waterfalls, wind and snow footsteps as the world layer, and near-silence before big reveals

Copy its `vlog.config.yaml` as a starting point and replace the placeholders.

## 14. Privacy

- The skill files contain **no personal data**. Everything specific to you is a `<PLACEHOLDER>` in `vlog.config.yaml`.
- Your real `vlog.config.yaml` is **git-ignored**.
- The CI check (`scripts/validate_skills.py`) **fails any PR** that adds absolute drive or home-folder paths.
- The agent asks before downloading sounds, generating voice-overs, deleting files or rendering.

## 15. FAQ and troubleshooting

**Does it work with the free version of DaVinci Resolve?**
Partly. The free version has no external scripting, Magic Mask, Super Scale or Voice Isolation. The agent can still plan the beat sheet, cue sheets, mix targets, subtitles and packaging, and you build the edit by hand.

**The agent says placeholders remain.**
Open `vlog.config.yaml` and search for `<`. Every value in angle brackets needs a real value.

**Resolve freezes during editing.**
Set `hardware.low_power_gpu: true`. The agent then uses proxies, turns off noise reduction and halation while editing, and turns them back on before render. If Resolve freezes, the agent stops and waits for you to restart it.

**Media goes offline after moving files.**
The Pipeline engineer relinks clips after every move. If something slips through, ask: *"check for offline media and relink"*.

**Will I get copyright claims?**
The skill only uses your footage, licence-safe music (your folders, then the YouTube Audio Library, Pixabay, CC-BY or generated) and keeps a credits list per episode. Meme sounds are off by default. When you turn them on, they're kept in a separate `_claim_risk` folder.

**Can it edit in languages other than English?**
Yes. List them in `languages.spoken`. Transcripts, speech gaps and subtitles work in any language your speech-to-text tool supports, and subtitles are translated naturally rather than word for word.

**Can I use only part of it, e.g. just the sound design?**
Yes. Ask for that step directly, for example *"Make a spotting sheet and cue list for this timeline"*, and the agent loads only the sound reference.

## 16. Repository layout

```text
.
├── .claude-plugin/
│   └── marketplace.json            # Claude Code plugin marketplace
├── .github/
│   ├── agents/
│   │   └── travel-vlog-editor.agent.md   # GitHub Copilot custom agent
│   ├── copilot-instructions.md     # Copilot repo instructions
│   └── workflows/
│       ├── validate.yml            # checks skills + marketplace on every push/PR
│       └── release.yml             # builds the skill zip on version tags
├── skills/
│   └── travel-vlog-editor/
│       ├── SKILL.md
│       ├── assets/vlog.config.example.yaml
│       └── references/
│           ├── agents.md
│           ├── score-and-sound.md
│           ├── color-and-delivery.md
│           ├── effects-toolkit.md
│           └── resolve-automation.md
├── examples/
│   └── iceland/                    # worked example (README + config)
├── scripts/
│   ├── validate_skills.py          # spec + personal-data checks
│   └── package_skills.sh           # builds dist/<skill>.zip
├── AGENTS.md                       # instructions for any coding agent
├── CHANGELOG.md
├── CONTRIBUTING.md
├── LICENSE
└── README.md
```

## 17. Contributing

Contributions are welcome: new effects, better mix presets, new examples, or new skills for other genres such as cooking, tech reviews or wedding films.

1. Fork the repo and create a branch.
2. Make your change and keep personal data as `<PLACEHOLDERS>`.
3. Run `python3 scripts/validate_skills.py`.
4. Add a line to [`CHANGELOG.md`](CHANGELOG.md) and open a pull request.

See [CONTRIBUTING.md](CONTRIBUTING.md) for details. Releases are tagged `vX.Y.Z`. Pushing a tag builds the Claude.ai zip automatically.

## 18. License

[MIT](LICENSE). You're free to use, modify and share these skills, including commercially, as long as you keep the license notice.
