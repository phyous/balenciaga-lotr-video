# One Does Not Simply Walk

A Balenciaga x Lord of the Rings AI music video: the Fellowship walks from the
Shire to Mount Doom as if it were the last look of a runway show. About five
minutes, 124 BPM runway techno, 94 shots.

Watch it: https://one-does-not-simply-walk.agent-alpha.workers.dev

This is an unofficial fan parody. It is not affiliated with or endorsed by
Balenciaga, the Tolkien Estate, or any rights holder.

## Status of this repo

The repo is partial. It holds:

- the **song stage** in full (`song/`): the lyrics and composition plan, the
  generator, the audio analysis that produces the timing data the video was cut
  to, and the lyric intelligibility check;
- the timing data for the take used in the released video
  (`song/data/w2.json`);
- an **early still-image test** from the project's first incarnation as a Game
  of Thrones video (`gen.py`, `style_test.py`, `style_test.json`).

The scripts for the later stages (stills, depth maps, animation, renderer,
deploy) are **not in the repo**. They are described below from the build notes
so the whole pipeline is on one page, and each stage is marked as included or
not.

## Pipeline

| # | Stage | Tool | Script | In repo |
|---|-------|------|--------|---------|
| 1 | Song with word timestamps | ElevenLabs Music | `song/songs.py`, `song/generate.py` | yes |
| 2 | Timing data: beat grid, sections, timed lyric lines, energy envelopes | numpy + ffmpeg | `song/analyze.py` | yes |
| 3 | Lyric intelligibility check | Whisper (MLX) | `song/qa_lines.py` | yes |
| 4 | Shot list and prompts | | `lotr/shots.py` -> `shots.json` | no |
| 5 | Stills | Codex CLI image generation | `lotr/cgen.py` | no |
| 6 | Depth maps | Depth Anything V2 | `lotr/depth.py` | no |
| 7 | Animate every still | Kling image-to-video on fal.ai | `lotr/animate.py` + `motion.json`, `extract.py` | no |
| 8 | Edit plan | | `plan.py` -> `render/timeline.json` | no |
| 9 | Render: WebGL renderer with kinetic type, driven frame by frame in headless Chrome | | `render/studio.js`, `render.mjs` | no |
| 10 | Deploy as HLS to Cloudflare Workers static assets | wrangler | `deploy/deploy.py` | no |

### 1. Song (`song/songs.py`, `song/generate.py`)

`songs.py` is the song as data: twelve chunks (intro, verses, pre-choruses,
choruses, drops, bridge, outro), each with its lyrics, a duration, and positive
and negative style tags. Durations are written in bars at 124 BPM
(`B = 60 / 124 * 4`), so every section boundary falls on a bar line and is known
before any audio exists.

`generate.py` posts that plan to ElevenLabs `/v1/music/detailed` with
`with_timestamps` on, and writes `song/media/<slug>-take<N>.mp3` plus a JSON file
holding the per-word timestamps. The response is multipart (JSON part and audio
part); it is parsed with the standard library `email` module.

### 2. Timing data (`song/analyze.py`)

Decodes the mp3 with ffmpeg and writes `song/data/<name>.json`:

- `beats`: a beat grid, found by sweeping tempo (within 4% of the planned BPM)
  and phase against sub-bass spectral flux and keeping the best fit;
- `sections`: name, type and start/end, taken straight from the plan durations;
- `lines`: each lyric line with per-word start and end times;
- `env` and `kick`: four band-energy envelopes and a kick envelope at 60 fps,
  stored as base64 `uint8` so a renderer can index them by frame.

`song/data/w2.json` is this file for the take used in the released video.

### 3. Lyric check (`song/qa_lines.py`)

Cuts the audio at each line's timestamps, transcribes the window with Whisper,
and scores the transcript against the intended lyric. Lines under 60% are
flagged. Take 1 of this song had 5 flagged lines of 33, take 2 had 1, so take 2
was used.

### 4-10. Stills to deploy (not in repo)

From the build notes: a shot list is expanded into one prompt per shot; stills
are generated through the Codex CLI in parallel; each still gets a depth map;
every still is animated to a short clip with Kling image-to-video on fal.ai,
with a per-shot motion prompt, and the clips are extracted to frame sequences;
an edit plan cuts shots to the beat grid and sections from stage 2; a WebGL
page draws the shot frames and the kinetic type for any time `t`, and a Node
script steps headless Chrome through it frame by frame; the result is segmented
to HLS and uploaded in batches with wrangler.

### Early still test (`gen.py`, `style_test.py`)

The project started as a Game of Thrones video. `style_test.py` writes six test
prompts to `style_test.json`; `gen.py` renders a shot list locally with Z-Image
Turbo through `mflux`, loading the model once and skipping images that already
exist. It ran for a couple of test shots before the project moved to Lord of
the Rings and to hosted image generation, so it is kept as a standalone
local-generation example. The Game of Thrones song plan was overwritten by the
Lord of the Rings one and is not here.

## Requirements

- Python 3 with `numpy`
- `ffmpeg` on the PATH
- `mlx-whisper` for the lyric check (Apple Silicon)
- `mflux` for `gen.py` (Apple Silicon; the one logged run peaked at about 32 GB
  of memory at 1664x928)

Environment variables:

| Variable | Used by | Notes |
|----------|---------|-------|
| `ELEVENLABS_API_KEY` | `song/generate.py` | required |
| `TAKE`, `SEED` | `song/generate.py` | optional; take number for the filename, generation seed |
| `OUT` | `gen.py` | optional output directory, default `img` |
| `HF_TOKEN` | model downloads for `gen.py` and `qa_lines.py` | optional, raises Hugging Face rate limits |

The stages that are not in the repo additionally needed a fal.ai key
(`FAL_KEY`), a logged-in Codex CLI, and a Cloudflare account with wrangler.

## How to run

Song stage, from `song/`:

```sh
cd song
export ELEVENLABS_API_KEY=...

# 1. generate a take -> media/walk-take2.mp3 and media/walk-take2.json
TAKE=2 python generate.py walk

# 2. analyze.py and qa_lines.py read media/<name>.mp3 and media/<name>.json
cp media/walk-take2.mp3 media/w2.mp3
cp media/walk-take2.json media/w2.json

# 3. timing data -> data/w2.json
python analyze.py w2

# 4. flag lyric lines the vocal did not land
python qa_lines.py w2
```

Music generation is not deterministic across takes. A new take will have
different timings from the `data/w2.json` in the repo, and step 3 overwrites
that file.

Early still test, from the repo root:

```sh
python style_test.py                     # rewrites style_test.json
python gen.py style_test.json            # all shots -> img/<id>_<seed>.png
python gen.py style_test.json t_close    # one shot
```

## Cost

- Animation: per the build notes, animating all 94 stills on fal.ai came to
  about $53.
- Song: two takes of the final song (and two of the abandoned Game of Thrones
  song) on ElevenLabs Music. The cost was not recorded.
- Stills: per the build notes, generated through a Codex CLI login rather than
  a metered API key, so there is no per-image figure.

## What's not in the repo

- All media: the song audio, stills, depth maps, animated clips, frame
  sequences, the rendered video, HLS segments, fonts and reference footage.
- API keys and any credential files. Keys are read from environment variables.
- The ElevenLabs response JSON (`song/media/*.json`), run logs, and the Whisper
  transcript dump.
- The scripts for stages 4-10, as described above.

## Lessons and gotchas

Checkable against the code here:

1. **Write the song in bars.** Giving every chunk a duration in whole bars
   means section boundaries are known up front. `analyze.py` never has to
   detect a chorus or a drop; it reads them from the plan, and only the beat
   phase is fitted from audio. The fit came back at exactly 124.00 BPM.
2. **Stage directions count as words.** Lines like `{riser, snare roll}` steer
   the arrangement and are not sung, but the API's word-timestamp list still
   contains their tokens. `analyze.py` consumes those tokens to stay aligned,
   drops the line, and asserts that the total token count matches the
   response, so a drift fails loudly instead of shifting every caption after
   it.
3. **Check sung lyrics by machine, then by ear.** Generated vocals garble
   lines. Transcribing each line's window with Whisper turned "which take is
   better" into a count (5 unclear lines against 1). It is a triage signal
   only: Whisper heard "Mordor" as "motor" and "mortar", and "Sméagol" as
   "Smegall", on lines that sound fine.
4. **A beat grid does not need a beat tracker** when the tempo is known. A
   brute-force sweep over tempo and phase against sub-bass flux is about a
   dozen lines of numpy and was good enough to cut to.
5. **Local image generation is memory-hungry.** Z-Image Turbo through `mflux`
   at 1664x928 peaked near 32 GB in the one logged run.

From the build notes and the live site (the code involved is not in this repo):

6. **Character names in prompts trip the video model's content filter.**
   Describe the person (age, hair, clothes) instead of naming them.
7. **Parallel image-generation runs can return each other's image.** After a
   parallel batch, hash every output and regenerate duplicates.
8. **Cloudflare Workers static assets do not serve `Range` requests**, so a
   single mp4 will not seek. The video ships as HLS (4-second segments, with
   hls.js for browsers without native HLS). A ranged request for a segment on
   the live site returns `200` with the whole file. The playlist can also 404
   for a minute after a deploy while the edge catches up.
