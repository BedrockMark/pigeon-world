# Star Tide

A star leads Pip above the rooftops. Up in the clouds, he meets Marina, a whale with a sky full of stars inside her.

[Watch the one-minute film](Star-Tide.mp4) · [Open the Blender scene](Star%20Tide.blend)

[![Pip meets the glowing star under a hanging moon](Star-Tide.jpg)](Star-Tide.mp4)

The film runs at 1920 × 1080 and 12 fps. All 720 frames are rendered in Cycles.
The Blender file includes the stereo waltz and sound effects.
Try frames 46, 361 and 493 for the rooftop, greeting and fountain.

## The miniature set

Pip has a hand-shaped clay body, a pressed-on bib and a stitched felt scarf.
Curved clay eyelids replace the glass eyes during blinks.
The moon, foil stars, paper clouds and Marina hang from brass eyelets.
The camera looks through these layers toward a cut-paper sunset.

An upper-left softbox shapes the clay. A cool light outlines the wings.
Dipper carries an amber bulb inside a gold bezel and a frosted plastic lens.
Watch its light move across Pip's face as the star approaches.

## Edit the scene

Open the named collections in the Outliner. Pip's wrists fan out his flight feathers.
Marina's **Lift** and **Follow** shape keys bend her tail.
The **Dipper** collection holds the lamp, its animated bulb and its trail.
Look in **Camera and lighting** for the softbox, blue edge light, bounce and sky light.
The **Night sky** collection holds the twelve layers of paper.

For procedural changes, edit the matching script and rebuild.

| Script | Controls |
| --- | --- |
| `tide.py` | Camera, timing, character paths and star shower |
| `pip_detail.py` | Pip's feathers, face, scarf and flight poses |
| `marina.py` | Whale profile, fins, expression and constellation |
| `tide_set.py` | Roof garden, skyline, paper scenery, suspended props and lighting |
| `stardust.py` | Gold-framed star lamp, sparkles and fountain |
| `tide_art.py` | Materials, mesh helpers, compositing and scene organization |
| `tide_score.py` | Music, coos, wingbeats and echoes |

## Rebuild Star Tide

Use Blender 5.3, Python 3 and FFmpeg from the project root.
Save hand edits to a separate file first. The build replaces `Star Tide.blend`.
Generate the soundtrack first so Blender packs it into the scene.

```powershell
python tide_score.py
blender -b --factory-startup --python-exit-code 1 -P tide.py -a
ffmpeg -hide_banner -loglevel error -y -framerate 12 -start_number 1 -i frames/tide-miniature/%04d.png -i tide.wav -t 60 -c:v libx264 -preset slow -vf "hqdn3d=1:0.8:2:1.5,scale=out_color_matrix=bt709,format=yuv420p" -colorspace bt709 -color_primaries bt709 -color_trc iec61966-2-1 -crf 16 -movflags +faststart -c:a aac -b:a 192k Star-Tide.mp4
ffmpeg -v error -y -i frames/tide-miniature/0046.png -frames:v 1 -q:v 1 -pix_fmt yuvj444p Star-Tide.jpg
```

To build just the scene, omit `-a`. To check a few shots, replace it with
`-f 1,46,295,361,410,493,715`. The PNGs go to `frames/tide-miniature/`.
The base puppet and rooftop come from `film.py`. This build leaves Little Dipper intact.

# Little Dipper

Pip watches a falling star over the rooftops. It has plans for his hat.

[Watch the six-second film](Little-Dipper.mp4) · [Open the Blender scene](Little%20Dipper.blend)

## Rebuild

Run from the project root with Blender 5.3, Python 3 and FFmpeg on PATH.
The first command regenerates the scene and replaces its keyframes.
Save hand edits under a different name.

```powershell
blender -b --factory-startup --python-exit-code 1 -P film.py -a
python score.py
ffmpeg -hide_banner -loglevel error -y -framerate 20 -start_number 1 -i frames/%04d.png -i score.wav -c:v libx264 -crf 16 -pix_fmt yuv420p -movflags +faststart -c:a aac -b:a 160k Little-Dipper.mp4
```

The film uses 120 frames at 20 fps. Cycles prefers OptiX, then CUDA, then CPU.
The score is synthesized separately. The MP4 includes both tracks.

To render hand edits, replace the first command with
`blender -b "Little Dipper.blend" -a`.
For a cluster, assign separate frame ranges with `-s 1 -e 30 -a`
and collect the numbered PNGs in `frames/` before encoding.
