"""Star Tide. Animate in seconds, on twos at 24 fps."""
import sys
from pathlib import Path
from math import sin, cos, hypot, pi, tau
from random import Random

import bpy

sys.path.insert(0, str(Path(__file__).resolve().parent))
from film import (root, s, cam, pip, body, head, wings, eyes, ribbon, star, gem, sparks, ink)
from tide_art import line, pose, glow, prepare_project
from tide_set import build_set
from marina import build_whale
from pip_detail import prepare_pip, animate_pip
from stardust import guide, fountain

s.render.fps = 12
s.frame_end = 60 * s.render.fps
s.render.filepath = '//frames/tide-miniature/'
s.render.resolution_x, s.render.resolution_y = 1920, 1080
s.render.image_settings.color_mode = 'RGB'
s.render.image_settings.compression = 12
s.cycles.samples = 14
s.render.compositor_device = 'GPU' if s.cycles.device == 'GPU' else 'CPU'
cam.data.type = 'PERSP'
distance = hypot(36, 5.55)
cam.data.dof.use_dof = True
cam.data.dof.focus_distance = distance-.6
cam.data.dof.aperture_blades = 8
glow()
for obj in [cam, cam.data, head, body, ribbon, star, *eyes, *(w for _,w in wings)]:
    obj.animation_data_clear()
for obj in sparks:
    obj.hide_render = True

build_set()
rng = Random(38)
rig = prepare_pip()
whale, whale_eyes = build_whale()

# Camera targets use screen width at the plane of Pip.
for t,x,z,w in [(0,-.36,1.4,5.75),(3,.22,1.42,5.9),(4.8,.3,1.48,6.4),(6,.4,2.26,7),(8,0,4.3,8),
        (10,0,6,8),(14,0,10.7,9),(18,-1,10.8,6.4),(22,.33,10,14),
        (26,.82,10,15),(28,-1.03,10.26,10.65),(30,-1.71,10.4,6.15),
        (33,-1.83,10.3,6.42),(34,-1.62,10.42,7.65),
        (36,0,11,10),(39,1,11.55,14),(43,1,12.1,16),(47,0,11,13),
        (50,0,9,10),(52,0,6.4,9),(54,0,3.6,8),(56,0,1.5,7),(60,-.3,1.4,5.8)]:
    pose(cam,t,location=(x,-36,z+5.55))
    pose(cam.data,t,lens=cam.data.sensor_width*distance/(w*1.09))
    pose(cam.data.dof, t, aperture_fstop=6.9/w)

for t,x,z,angle in [(0,15,9,0),(15,14,9,0),(20,6,9.3,-.08),
        (24,1.7,10,.04),(27,2,9.6,-.14),(30,1.62,10,0),(32,1.62,10,0),
        (34,2,9.4,-.12),(36,1.6,10,.05),(38,1.6,9.6,0),(39,1.6,10,0),
        (43,1.6,10,0),(45,.6,9.32,-.1),(47,-3,8.5,.08),(48,-5,9.2,.25),(52,-16,13,.2)]:
    pose(whale,t,location=(x,.4,z),rotation_euler=(0,angle,0))


def closed_lid(eye):
    # Swap glass beads for a clay arc on the two closed exposures.
    pigeon = eye in eyes
    side = -1 if pigeon or eye.location.y < 0 else 1
    width = .148 if pigeon else .255
    points = []
    for j in range(-10, 11):
        u = j/10
        y = (.036-.021*u*u) if pigeon else (.019-.015*u*u)
        points.append((width*u, side*y, width*(.2-.34*u*u)))
    arc = line('Closed lid', points, .019 if pigeon else .03, ink, eye.parent)
    arc.location = eye.location
    arc.rotation_euler.z = eye.location.x*1.94 if pigeon else eye.rotation_euler.z
    arc.scale = (0,)*3
    return arc


lids = {eye: closed_lid(eye) for eye in [*eyes, *whale_eyes]}


def blink(obj,t):
    for df,h in [(-2,1),(-1,.6),(0,0),(1,0),(2,.63),(3,1)]:
        at = t+df/s.render.fps
        pose(obj, at, scale=(1, 1, h) if h else (0,)*3)
        pose(lids[obj], at, scale=(0,)*3 if h else (1,)*3)
for t in [23,28,31,34,38,44]:
    for eye in whale_eyes:
        blink(eye,t)

for t,x,z,turn in [(0,-.46,0,.58),(4,-.46,0,.58),(5,-.46,0,1),
        (6,.35,1,1.1),(9,-1,3.8,.7),(12,1,7.7,.2),(15,-1.3,10,.8),
        (18,-1.6,9.4,1.1),(21,-2.5,9,1.3),(24,-4,8.6,1.1),
        (27,-3.8,9.5,1.1),(30,-2.99,9,1.3),(32,-3.03,9,1.3),
        (34,-3.3,8.6,.9),(36,-2,10,1.1),(39,-1.6,11,.75),
        (42,-2.7,13,.3),(45,.3,11.86,-.85),(46.5,2.42,11.46,-1.12),(48,2.06,9.25,-1.2),
        (51,-1.3,6.7,-.6),(53,.7,4,.7),(55,-.46,.9,.45),
        (55.75,-.46,0,.58),(60,-.46,0,.58)]:
    pose(pip,t,location=(x,0,z),rotation_euler=(0,0,turn))
for i in range(s.frame_end + 1):
    t = i/s.render.fps
    flying = max(0,min(1,(t-4.8)*2,(56-t)*2))
    animate_pip(rig, t, flying)
    squash = sum(a*max(0,1-abs(t-at)/.28) for at,a in [(4.8,-.22),(5.2,.12),(55.83,-.23),(56.17,.09)])
    h = 1+squash+.022*sin(t*4)+flying*.047*sin(t*tau*2-.6)
    pose(body,t,scale=(h**-.5,h**-.5,h))
for t,p,r,y in [(0,0,0,-.55),(.33,0,0,-.55),(.83,-.46,.2,-.4),(1.5,-.45,.2,-.4),
        (2.42,-.12,-.2,.5),(3.1,-.12,-.2,.5),(5,-.5,0,.1),
        (10,-.4,.2,0),(15,-.12,0,.1),(18,.15,-.3,.32),(23,-.25,0,.16),
        (27,.1,.12,0),(29.7,0,0,0),(30.42,0,0,0),(31,.18,.18,-.15),
        (31.25,.18,.18,-.15),(32,0,0,0),(32.33,0,0,0),
        (35,-.47,0,0),(40,-.55,-.2,.4),(43,.12,0,-.6),(48,.22,0,-.2),
        (53,.36,0,-.3),(56,.2,0,0),(57,-.5,0,.1),(59,0,0,-.55),(60,0,0,-.55)]:
    pose(head,t,rotation_euler=(p,r,y))
for t in [1.5,4.75,9,14,19,21,26,31.4,34,39,44,49,54,55.83,58]:
    for e in eyes:
        blink(e,t)
blink(eyes[0],59.5)

for t,x,z,spin in [(0,-.38,2.56,0),(1,-.38,2.7,.3),(2,1.45,1.6,2),
        (3,1.26,2,3),(4,.84,1.75,4),(6,1.79,3.52,6),(9,.52,6.45,9),
        (12,2.97,10.39,12),(15,.54,11.8,15),(18,.4,10.6,18),
        (22,-1,10.8,21),(25,-2,9.7,23),(28,-1.6,10.8,25),
        (30,-1.7,10.59,26),(32,-1.71,10.48,27),(34,-.56,11.6,29),
        (36,1.3,12.28,32),(37,1.3,11.8,33),(38,1.3,11.15,33),
        (39,1.3,11.8,34),(41,1.3,16,38),(43,-.5,15,40),
        (46,-.2,13.4,43),(49,-1.65,9.98,47),(52,2.59,6.24,50),(53,2.52,4.83,51),(55,.95,2,54),
        (56,1.3,1.5,56),(57,.7,2.5,58),(58,-.38,2.55,60),
        (58.25,-.38,2.86,60.2),(58.6,-.38,2.53,60.32),(60,-.38,2.53,60.32)]:
    depth = .4 if 36 <= t <= 39 else (-.55 if 18<t<34 else -.18)
    pose(star,t,location=(x,depth,z),rotation_euler=(0,spin,0))

# Clear the rising fluke, then let Dipper cross above Pip as he turns home.
for t, lift in [(45, 0), (46.12, .78), (47.5, 0)]:
    pose(pip, t, delta_location=(0, 0, lift))
for t, lift in [(43.5, 0), (44.83, .89), (46, .64), (47.5, 0),
                (48.5, 0), (49.92, 1.78), (51.67, 0)]:
    pose(star, t, delta_location=(0, 0, lift))


shower = gem.data.copy()
shower.materials[0] = guide()
fountain(whale)

def little_star():
    obj = gem.copy()
    obj.data = shower
    obj.parent = None
    s.collection.objects.link(obj)
    return obj

# Ballistic jets break into a shower of little stars.
for i in range(84):
    obj = little_star()
    start = 39+i*.067
    v = rng.uniform(3,6)
    dx = rng.uniform(-3.4,3.4)
    depth = rng.uniform(.9,2.75)
    size = rng.uniform(.24,.77)
    for j in range(25):
        dt = j/6
        h = size*min(1,j/2,(24-j)/5)
        pose(obj,start+dt,location=(1.3+dx*dt,depth,11.7+v*dt-1.48*dt**2),
             rotation_euler=(pi/2,i+dt*3,0),scale=(h,)*3)

# Echo the fountain over the roofs, behind the bird.
for i in range(16):
    mote = little_star()
    x = rng.choice([-1,1])*rng.uniform(1.2,3.4)
    start = 53+i*.34
    for j,h in enumerate((0,.29,.21,0)):
        pose(mote,start+j*.68,location=(x-.22*j,2,3.6-.67*j-.16*j*j),
             scale=(h,)*3,rotation_euler=(pi/2,i+j,0))

prepare_project()
s.frame_set(1)
bpy.ops.wm.save_as_mainfile(filepath=str(root/'Star Tide.blend'),compress=True)
