# Star Tide

A star leads Pip above the rooftops. Up in the clouds, he meets Marina, a whale with a sky full of stars inside her.

[Watch the one-minute film](Star-Tide.mp4) · [Open the Blender scene](Star%20Tide.blend)

## Rebuild Star Tide

Use Blender 5.3, Python 3 and FFmpeg from the project root.
Save hand edits to a separate file before rebuilding.

```powershell
blender -b --factory-startup --python-exit-code 1 -P tide.py -a
python tide_score.py
ffmpeg -hide_banner -loglevel error -y -framerate 12 -start_number 1 -i frames/tide/%04d.png -i tide.wav -c:v libx264 -crf 16 -pix_fmt yuv420p -movflags +faststart -c:a aac -b:a 160k Star-Tide.mp4
```

The film runs at 12 fps for 720 frames.
`tide.py` imports the rooftop and Pip from `film.py`.
It writes a separate scene and renders to `frames/tide/`.
The MP4 includes the score. The Blender file contains the animation only.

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
