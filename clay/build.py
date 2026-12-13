"""Build the film from the repository root with blender -b -P clay/build.py."""
from pathlib import Path
import sys
import os

import bpy

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT/'clay'), str(ROOT)]
from stage import s, Shot, key, instance, library
import puppets
import mail
import shore
import swell
import rain
from tide_art import arrange_shader

SHOTS = {
    1: ('天海', mail.hundred), 2: ('听潮镇', mail.title),
    3: ('折一声铃', mail.counter), 4: ('升空', mail.climb),
    5: ('来客', mail.guest), 6: ('蓝船', mail.delivery), 7: ('玛琳的信', mail.note),
    8: ('盐原', shore.port), 9: ('空海螺', shore.listen), 10: ('风', shore.rustle),
    11: ('芦苇', shore.reed), 12: ('晾衣绳', shore.laundry), 13: ('水缸', shore.cistern),
    14: ('试音', swell.trial), 15: ('摇篮曲', swell.lullaby), 16: ('灯塔', swell.lantern),
    17: ('应答', swell.answer), 18: ('纸船的潮汐', swell.fleet), 19: ('拍岸', swell.tide),
    20: ('听潮', swell.ear),
    21: ('摆尾', rain.stroke), 22: ('第一滴', rain.descent),
    23: ('回信', rain.reply), 24: ('窗台', rain.coda),
}


def build():
    puppets.setup()
    selected = os.environ.get('POST_SHOTS')
    for n in sorted(SHOTS):
        if selected and str(n) not in selected.split(','):
            continue
        title, fn = SHOTS[n]
        shot = Shot(n, title)
        print(f'Building {n}', flush=True)
        puppets.off(shot)
        with library(shot.name) as col:
            fn(shot)
        stage = instance(col)
        for frame, hide in [(shot.first-1, True), (shot.first, False), (shot.last+1, True)]:
            key(stage, frame, hide_render=hide, hide_viewport=hide)
    s.frame_set(1)
    for screen in bpy.data.screens:
        for area in screen.areas:
            if area.type == 'VIEW_3D':
                view = area.spaces.active
                view.region_3d.view_perspective = 'CAMERA'
                view.shading.color_type = 'MATERIAL'
                view.overlay.show_overlays = False
    for mat in bpy.data.materials:
        if mat.node_tree:
            arrange_shader(mat)
    if not selected:
        # Text is now mesh geometry. Pack only the audio with the film.
        for font in list(bpy.data.fonts):
            if font.filepath != '<builtin>':
                bpy.data.fonts.remove(font, do_unlink=True)
        audio = ROOT/'tidepost/public/tidepost.m4a'
        strip = s.sequence_editor_create().strips.new_sound('听潮邮局', str(audio), 1, 1)
        bpy.ops.file.pack_all()
        if not strip.sound.packed_file:
            raise RuntimeError('Could not pack the soundtrack')
        strip.sound.filepath = '//tidepost/public/tidepost.m4a'
        s.sync_mode = 'AUDIO_SYNC'
        bpy.ops.wm.save_as_mainfile(filepath=str(ROOT/'Tide Post Office.blend'), compress=True)
    s.render.resolution_percentage = int(os.getenv('POST_PERCENT', '100'))
    s.cycles.samples = int(os.getenv('POST_SAMPLES', str(s.cycles.samples)))
    s.render.filepath = str(ROOT/'frames'/os.getenv('POST_OUT', 'post')/'####')


build()
