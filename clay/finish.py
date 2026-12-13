"""Burn the original story into the print and mux the existing stereo master."""
from pathlib import Path
import argparse
import json
import os
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
SOUND = 'tidepost/public/tidepost.m4a'
PRINT = 'Tide-Post-Office-Clay.mp4'
FOLDER = Path('frames/post')
SUBS = 'frames/post.ass'
FPS = 12
LENGTH = 180
FFMPEG = ['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y']


def clock(seconds):
    minutes, sec = divmod(round(seconds*100), 6000)
    return f'0:{minutes:02d}:{sec//100:02d}.{sec%100:02d}'


def subtitles():
    # Keep a single source of truth for the original wording and timings.
    text = Path('tidepost/src/Composition.tsx').read_text(encoding='utf-8')
    cues = re.findall(
        r'<Sequence name="[^"]+" from=\{([\d.]+) \* fps\} durationInFrames=\{([\d.]+) \* fps\}>\s*'
        r'<Story>\s*<Interactive.Div>([^<]+)</Interactive.Div>', text)
    if len(cues) != 20:
        raise ValueError(f'Expected 20 story lines. Found {len(cues)}')
    lines = ['''[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
ScaledBorderAndShadow: yes
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Tide,Noto Serif SC,72,&H00DCFAFF,&H00FFFFFF,&H201D1007,&H70110A09,-1,0,0,0,100,100,3.1,0,1,2.2,2,2,42,42,53,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text''']
    for start, duration, sentence in cues:
        interval = f'{clock(float(start))},{clock(float(start)+float(duration))}'
        for layer, effect in enumerate((r'\bord8\blur10\3a&H46&\shad0', r'\blur0.5')):
            lines.append(f'Dialogue: {layer},{interval},Tide,,0,0,0,,'
                         + r'{\fad(420,460)' + effect + '}' + sentence)
    Path(SUBS).write_text('\n'.join(lines)+'\n', encoding='utf-8-sig')


def encode():
    for i in range(1, LENGTH*FPS+1):
        path = FOLDER/f'{i:04}.png'
        if not path.is_file() or path.stat().st_size == 0:
            raise FileNotFoundError(path)
    # Expose every photograph twice. Only the captions and fades run at 24 fps.
    vf = ('scale=out_color_matrix=bt709,format=yuv420p,hqdn3d=1:0.8:1.8:1.4,'
          f'fps=24,ass={SUBS},fade=t=in:d=0.72,fade=t=out:st=178.25:d=1.7')
    inputs = ['-framerate', str(FPS), '-start_number', '1', '-i', str(FOLDER/'%04d.png')]
    video = ['-vf', vf, '-c:v', 'libx264', '-b:v', '3980k', '-preset', 'slow',
             '-passlogfile', 'frames/post-pass', '-color_primaries', 'bt709',
             '-colorspace', 'bt709', '-color_trc', 'iec61966-2-1', '-t', str(LENGTH)]
    subprocess.run(FFMPEG+inputs+video+['-an', '-pass', '1', '-f', 'null', os.devnull], check=True)
    subprocess.run(FFMPEG+inputs+['-i', SOUND]+video+[
        '-pass', '2', '-map', '0:v:0', '-map', '1:a:0', '-c:a', 'copy', '-movflags',
        '+faststart', '-metadata', 'title=听潮邮局 · 黏土定格版', PRINT], check=True)
    subprocess.run(FFMPEG+['-i', str(FOLDER/'0175.png'), '-frames:v', '1', '-q:v', '1',
                           '-pix_fmt', 'yuvj444p', 'Tide-Post-Office-Clay.jpg'], check=True)


def verify():
    streams = json.loads(subprocess.check_output([
        'ffprobe', '-v', 'error', '-count_frames', '-show_streams', '-of', 'json', PRINT]))['streams']
    video, audio = streams
    if (video['width'], video['height'], video['avg_frame_rate'], int(video['nb_read_frames'])) != (
            1920, 1080, '24/1', LENGTH*24):
        raise ValueError(video)
    if audio['channels'] != 2 or any(float(s['duration']) != LENGTH for s in streams):
        raise ValueError(streams)

    def audio_hash(file):
        return subprocess.check_output(FFMPEG+['-i', file, '-map', '0:a:0', '-c:a', 'copy',
                                                '-f', 'hash', '-hash', 'sha256', '-'])
    if audio_hash(PRINT) != audio_hash(SOUND):
        raise ValueError('AAC stream differs from the original mix')
    print(f'{PRINT}   {video["nb_read_frames"]} frames   {audio["duration"]} s   '
          f'{Path(PRINT).stat().st_size:,} bytes   AAC verified')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--subs-only', action='store_true')
    parser.add_argument('--verify-only', action='store_true')
    args = parser.parse_args()
    os.chdir(ROOT)
    if not args.verify_only:
        subtitles()
        if not args.subs_only:
            encode()
    if not args.subs_only:
        verify()
