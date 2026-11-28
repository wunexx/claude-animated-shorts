# Claude Animated Shorts

A Claude Code skill that makes 55-70 s vertical cartoon story shorts end to end: the idea, a sourced script, the
voice, a 3D world with flat cel-shaded 2D characters, camera, sound, captions, thumbnails and the post text. Everything
renders with three.js inside Remotion on your own machine, with no AI video generator.

Forked from [mromidev/claude-animated-shorts](https://github.com/mromidev/claude-animated-shorts), the free skill from
the video "How to Make Viral Animated Shorts Using Claude (Full Workflow)" (proven on *The Bridge That Fell for a
Song*). This fork adds a one-command setup that works on any machine, a drama-first story guide, the Look v3 style
with cel-shaded characters, a parts library, a phased workflow that keeps usage down, and a pre-delivery bug checklist.

## Install
1. Clone this repo to `~/.claude/skills/cartoon-3d-short/`.
2. Install Node, Python 3, ffmpeg and (recommended) [uv](https://docs.astral.sh/uv/).
3. Edit `paths.env`: `SHORTS_LIBRARY` = the folder where finished shorts go. Put `ELEVENLABS_API_KEY=...` in a `.env`
   file inside that folder (the narrator voice; never commit it).
4. Run `bash setup.sh`. It builds `studio/` inside this folder (Remotion project with pinned versions, Python 3.12
   venv, all caches) and ends with a one-box smoke render. Nothing is written anywhere else.
5. In Claude Code: *"Use the cartoon short skill and make a short"* (it can pick the idea itself) or *"...about <idea>"*.

## How a short is made
A small conductor conversation runs five phases, each in a fresh context that hands over through `studio/<name>/STATE.md`:

| Phase | What it does |
|---|---|
| A Story + voice | Picks and scores the idea, researches every fact, writes the drama script, makes the voice and word timings |
| B1 World | Builds the places from library parts first |
| B2 Cast + camera | Characters, camera moves timed to words, labels |
| C Look | Look gate, verifier, motion strips, the pre-delivery bug checklist |
| D Sound + finish | Score and SFX mix, 2K render, QA, thumbnails, `POST.md` + `POST.txt`, delivery, cleanup |

Each finished short lands in `SHORTS_LIBRARY/<name>/`: `final.mp4` (1440x2560), `captions.srt`, `SCRIPT.md` (facts
with sources), `POST.md`, `POST.txt` (copy-paste titles and captions) and three thumbnails.

## What's inside
| Path | What it is |
|---|---|
| `SKILL.md` | The skill: folders, phases, the 13-step pipeline, Look v3, the pre-delivery bug checklist |
| `references/STORY_GUIDE.md` | How to find, score and write a drama short: hook formulas, beat timings, retention tricks |
| `references/LESSONS.md` | Every bug and fix from earlier shorts, sorted by topic (searched, never read whole) |
| `references/LOOK_V3.md`, `STYLE_BIBLE.md`, `reports/` | Measured look and style targets |
| `references/frames/`, `sheets/` | Reference frames and contact sheets for style comparison |
| `CHARACTERS.md` | The character kit: outfits, hats, props, poses, expressions, cel shading |
| `templates/storybook/` | The core 3D template every short starts from |
| `templates/audio_storybook/` | Synthesized SFX library, score and mix |
| `templates/scripts/` | Stills, sheets, voice, captions, thumbnails, QA, retention and cleanup tools |
| `library/` | Reusable sets, characters and effects from earlier shorts (`library/LIBRARY.md`) |
| `setup.sh`, `env.sh`, `paths.env` | Setup, environment and the one machine-specific setting |

## Notes
- Two folders only: this skill (with the git-ignored `studio/`) and your output library.
- Stories, characters and voice are always your own; reference material is for style study only.

## License
MIT (see `LICENSE`, copyright Mr omi, kept as required). The reference frames are included for style study only.
