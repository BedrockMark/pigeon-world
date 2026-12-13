"""Shared puppets. Keys are set on whole exposures at 12 fps."""
from math import cos, sin, tau
import bpy

from film import (s, cam, pip, body, head, eyes, ribbon, ink, sparks, key)
from pip_detail import prepare_pip
from pip_gaze import glass_eyes
from marina import build_whale
from stage import FPS, line, pulse, size


def closed(eye, bird):
    w = .148 if bird else .245
    y = -.043 if bird else -.033
    lid = line('Sleep', [(w*k/10, y*(1-.55*(k/10)**2), w*(.32*(k/10)**2-.13))
                         for k in range(-10, 11)], .021 if bird else .035, ink, eye.parent)
    lid.location = eye.location
    lid.rotation_euler.z = eye.location.x*1.94 if bird else eye.rotation_euler.z
    return lid


def setup():
    global feet, shoulders, aim, half, brows, quills, jaw, whale, beads, tail, fins, bends, shut
    # film.py supplies the base puppet and an instancing mesh for tide_art.shape.
    for obj in list(s.objects):
        root = obj
        while root.parent:
            root = root.parent
        if obj == sparks[0]:
            s.collection.objects.unlink(obj)
        elif root not in (pip, cam):
            s.collection.objects.unlink(obj)
    feet, shoulders = prepare_pip()
    aim, half = glass_eyes()
    whale, beads = build_whale()
    tail = bpy.data.objects['Fan']
    fins = [o for o in whale.children if o.name.startswith('Pectoral')]
    bends = bpy.data.objects['Marina • mantle and belly'].data.shape_keys
    bends.animation_data_clear()
    brows = [o for o in head.children if o.name.startswith('Brow')]
    quills = [[o for o in wrist.children if o.name.startswith('Primary')]
              for _, _, wrist in shoulders]
    jaw = bpy.data.objects['Chirp']
    shut = {e: closed(e, e in eyes) for e in eyes+beads}
    for obj in s.objects:
        obj.animation_data_clear()
    for root in (pip, whale):
        col = bpy.data.collections.new(root.name)
        s.collection.children.link(col)
        for obj in [root, *root.children_recursive]:
            col.objects.link(obj)
            s.collection.objects.unlink(obj)


def off(shot):
    for frame in (shot.first, shot.last):
        for obj in (pip, whale):
            key(obj, frame, location=(0, 100, 0), scale=size(0))


def blink(shot, t, pair, cues, sleep):
    gap = min([abs(round((t-c)*FPS)-.5) for c in cues] + [100])
    sleeping = gap < 1 or sleep >= .66
    for eye in pair:
        shot.key(eye, t, scale=size(0 if sleeping else 1))
        shot.key(shut[eye], t, scale=size(1 if sleeping else 0))
        if eye in half:
            shot.key(half[eye], t, scale=size(1 if gap < 2 or sleep > .17 else 0))


def bird(shot, t, x, z, scale, *, y=0, turn=.78, look=(.8, 0), lean=0, roll=0,
         fly=0, reach=0, cup=0, sleep=0, blinks=(), surprise=0, squash=0, wind=.08):
    # The gaze jumps slightly ahead of the bill. Aim stays in world space.
    dx, dz = look
    phase = tau*2.25*t
    flap = cos(phase)
    wave = .055*fly*sin(phase)
    shot.key(pip, t, location=(x, y, z+wave*scale), scale=size(scale),
             rotation_euler=(0, 0, turn))
    h = 1+squash+.014*sin(4*t)
    shot.key(body, t, location=(0, 0, .18), scale=(h**-.5, h**-.5, h),
             rotation_euler=(lean, roll*.31, 0))
    shot.key(head, t, rotation_euler=(-.43*dz-.5*lean+.03*cos(3*t), roll,
                                     dx*.42-.32*turn+.036*sin(t*2.3)))
    shot.key(aim, t, location=(x+4.8*dx, y-9, z+1.78*scale+4.2*dz+1))
    for brow in brows:
        side = 1 if brow.location.x > 0 else -1
        lift = .036*surprise-.027*sleep+.012*side*sin(2.5*t)
        shot.key(brow, t, location=(side*.302, -.33+lift, .297+lift),
                 rotation_euler=(0, side*(.14+.18*surprise), side*.67))
    blink(shot, t, eyes, blinks, sleep)
    coo = sum(pulse(shot.start+t, at+.079, .115)+.73*pulse(shot.start+t, at+.24, .09)
              for at in (22.1, 44.35, 82.91, 116.43, 119.43, 153, 176.59))
    shot.key(jaw, t, rotation_euler=(.31*coo+.13*max(0, surprise), 0, 0))
    for i, (side, wing, wrist) in enumerate(shoulders):
        stroke = cos(phase+side*.075)
        lift = fly*(.21+.96*(1.17*stroke-.17*stroke**3))
        # The near wing reaches forward when pressing a crease or touching the shell.
        hand = reach if side*turn < 0 else 0
        shot.key(wing, t, location=(side*(.53+.064*hand), -.11-.49*hand, .95+.071*hand),
                 rotation_euler=(.07*fly+hand*.12, -side*(lift+.24*hand), 0))
        shot.key(wrist, t, rotation_euler=(.14*fly+(.96*cup-.36)*hand, -side*fly*(1.15-.23*sin(phase)),
                                          -side*(fly*(1.26-.12*sin(phase))+hand*3.81)))
        shot.key(feet[i], t, rotation_euler=(fly*(1.94+.09*flap), 0, 0))
        if t == 0 or t >= shot.duration-1/FPS or 0 < fly < 1 or 0 < hand < 1:
            for j, feather in enumerate(quills[i]):
                shot.key(feather, t, rotation_euler=(.085-.056*j+fly*(.45-.157*j), 0, 0),
                         scale=(1, 1+.41*fly, 1))
    shot.key(ribbon, t, rotation_euler=(wind*sin(6*t)+fly*(.25+.13*sin(phase-.9)),
                                       .05*cos(t*4), wind*cos(4*t)+.2*fly))


def marina(shot, t, x, z, scale, *, y=0, angle=0, yaw=0, phase=None, sleep=0, blinks=()):
    shot.key(whale, t, location=(x, y, z), rotation_euler=(0, angle, yaw), scale=size(scale))
    phase = 1.76*t+.32*sin(t*1.3) if phase is None else phase
    shot.key(bends.key_blocks['Lift'], t, value=sin(phase))
    shot.key(bends.key_blocks['Follow'], t, value=-cos(phase))
    shot.key(tail, t, location=(4.02, 0, .89+.85*sin(phase-1.1)),
             rotation_euler=(.18*sin(phase), -.32-.56*sin(phase-1.58), 0))
    for arm in fins:
        side = 1 if arm.location.y > 0 else -1
        shot.key(arm, t, rotation_euler=(side*.13*cos(phase), .62+.45*cos(phase+side*.32),
                                         side*(.47+.16*sin(phase))))
    blink(shot, t, beads, blinks, sleep)
