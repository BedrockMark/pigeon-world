# 听潮邮局 · The Tide Post Office

大海搬到天上，已经一百年了。星鲸玛琳寄来一封信。
她想再听一次浪拍在岸上的声音。

[观看 3D 黏土定格版](Tide-Post-Office-Clay.mp4) · [打开 Blender 工程](Tide%20Post%20Office.blend) · [制作手记](clay/README.md)

[![听潮邮局。灯塔的光扫过微缩红瓦房。](Tide-Post-Office-Clay.jpg)](Tide-Post-Office-Clay.mp4)

小皮把芦苇的沙沙声、床单的扑响和水滴声折进三只船。
听灯塔数拍。看三种颜色怎样变成一道浪。

## 纸绘原版

[观看三分钟动画](Tide-Post-Office.mp4) · [听潮镇邮路志](GLOSSARY.md) · [动画与音乐工程](tidepost/README.md)

[![听潮邮局的灯塔亮起。纸船越过红瓦屋顶。](Tide-Post-Office.jpg)](Tide-Post-Office.mp4)

# Star Tide

A star leads Pip above the rooftops. Up in the clouds, he meets Marina, a whale with a sky full of stars inside her.

[Watch the one-minute film](Star-Tide.mp4) · [Open the Blender scene](Star%20Tide.blend)

[![Pip meets the glowing star under a hanging moon](Star-Tide.jpg)](Star-Tide.mp4)

The film runs at 1920 × 1080 and 12 fps. All 720 frames are rendered in Cycles.
The Blender file includes the stereo score and sound effects.
Try frames 46, 361 and 493 for the rooftop, greeting and fountain.

## Light Symphony

Pip answers the lamp with a little clarinet tune.
At 0:05 the flute takes over. Plucked strings follow his wingbeats.
Marina calls at 0:18. A horn picks up the tune in a lower register.
Listen for the pause before the fountain opens at 0:39.
The whole orchestra joins in. Chimes follow the larger stars across the sky.
Pip lands at 0:55.75. The clarinet returns and a single chime catches his wink.

The [instrument recordings](orchestra/README.md) are included.
The score uses NumPy and FFmpeg. Blender 5.3 includes NumPy.
You can also run `python tide_score.py` with Python 3.10 or newer and NumPy.
Play `tide.wav` to preview the mix.
To keep the finished picture, copy its video stream into a new file.

```powershell
ffmpeg -i Star-Tide.mp4 -i tide.wav -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -b:a 256k -movflags +faststart Star-Tide-preview.mp4
```

## The miniature set

Pip has a hand-shaped clay body, a pressed-on bib and a stitched felt scarf.
Amber irises turn over ivory glass beads. A pair of clay lids covers each bead
for one exposure on either side of a closed blink.
The moon, foil stars, paper clouds and Marina hang from brass eyelets.
The camera looks through these layers toward a cut-paper sunset.

An upper-left softbox shapes the clay. A cool light outlines the wings.
Dipper carries an amber bulb inside a gold bezel and a frosted plastic lens.
Watch its light move across Pip's face as the star approaches.

## Edit the scene

Open the named collections in the Outliner. Pip's wrists fan out his flight feathers.
In **Pip**, select **Eye aim** to direct both eyes together.
The mark has a key on every frame. For a longer change, edit the cues in
`pip_gaze.py` and rebuild. The cues follow the lamp, Marina's near eye, the roof
or the camera. The head and shoulders turn separately.

Scrub frames 134–185 to see the star lead Pip through a turn.
At frame 361, Pip looks past the lamp to greet Marina.
At frame 669, his feet reach for the roof before he folds his wings.

Marina's **Lift** and **Follow** shape keys bend her tail.
The **Dipper** collection holds the lamp, its animated bulb and its trail.
Look in **Camera and lighting** for the softbox, blue edge light, bounce and sky light.
The **Night sky** collection holds the twelve layers of paper.

For procedural changes, edit the matching script and rebuild.

| Script | Controls |
| --- | --- |
| `tide.py` | Camera, timing, character paths and star shower |
| `pip_detail.py` | Pip's feathers, brows, coos, scarf and flight poses |
| `pip_gaze.py` | Glass eyes, clay lids, focus cues and eye movement |
| `marina.py` | Whale profile, fins, expression and constellation |
| `tide_set.py` | Roof garden, skyline, paper scenery, suspended props and lighting |
| `stardust.py` | Gold-framed star lamp, sparkles and fountain |
| `tide_art.py` | Materials, mesh helpers, compositing and scene organization |
| `tide_score.py` | Themes, orchestration and music levels |
| `tide_cues.py` | Coos, wing motion and star paths shared with the animation |
| `tide_foley.py` | Calls, rustles, footsteps and chimes |
| `tide_audio.py` | Instrument samples, stereo placement and hall reverb |

## Rebuild Star Tide

Use Blender 5.3 and FFmpeg on PATH.
Run the commands from the project root.
Save hand edits to a separate file first. The build replaces `Star Tide.blend`.
Generate the soundtrack first so Blender packs it into the scene.

```powershell
blender -b --factory-startup --python-exit-code 1 -P tide_score.py
blender -b --factory-startup --python-exit-code 1 -P tide.py -a
ffmpeg -hide_banner -loglevel error -y -framerate 12 -start_number 1 -i frames/tide-miniature/%04d.png -i tide.wav -t 60 -c:v libx264 -preset slow -vf "hqdn3d=1:0.8:2:1.5,scale=out_color_matrix=bt709,format=yuv420p" -colorspace bt709 -color_primaries bt709 -color_trc iec61966-2-1 -crf 16 -movflags +faststart -c:a aac -b:a 256k Star-Tide.mp4
ffmpeg -v error -y -i frames/tide-miniature/0046.png -frames:v 1 -q:v 1 -pix_fmt yuvj444p Star-Tide.jpg
```

To build just the scene, omit `-a`. To check a few shots, replace it with
`-f 1,12,46,148,295,361,493,669,715`. The PNGs go to `frames/tide-miniature/`.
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
