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
from pip_gaze import glass_eyes, direct_gaze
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
aim, half_lids = glass_eyes()
whale, whale_eyes = build_whale()

# Camera targets use screen width at the plane of Pip.
for t,x,z,w in [(0,-.36,1.4,5.75),(3,.22,1.42,5.9),(4.8,.3,1.48,6.4),(6,.4,2.26,7),(8,0,4.3,8),
        (10,0,6,8),(14,0,10.7,9),(18,-1,10.8,6.4),(22,.33,10,14),
        (26,.82,10,15),(28,-1.03,10.26,10.65),(30,-1.8,10.4,6.15),
        (33,-1.89,10.3,6.42),(34,-1.62,10.42,7.65),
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
        if obj in half_lids:
            pose(half_lids[obj], at, scale=(1,)*3 if 0 < h < 1 else (0,)*3)
            h = 1 if h else 0
        pose(obj, at, scale=(1, 1, h) if h else (0,)*3)
        pose(lids[obj], at, scale=(0,)*3 if h else (1,)*3)
for t in [23,28,31,34,38,44]:
    for eye in whale_eyes:
        blink(eye,t)

# Hold both feet on the parapet until the push. Bank after the lamp changes
# sides and look back at Marina on the way home.
for t,x,z,turn in [(0,-.46,0,.58),(4.83,-.46,0,.58),(5.17,-.24,.38,.78),
        (6,.24,1.16,.94),(9,-.63,3.95,.56),(11.25,.65,6.68,.7),
        (12.17,.86,7.87,.08),(13.42,-.16,9.32,-.76),(14.33,-.91,9.86,-.7),
        (15,-1.15,10,.08),(15.83,-1.21,9.92,.72),
        (18,-1.6,9.4,1.03),(21,-2.5,9,1.08),(24,-4,8.6,1.04),
        (27,-3.8,9.5,1.1),(30,-3.13,9,1.14),(32,-3.16,9,1.14),
        (34,-3.3,8.6,.9),(36,-2.15,10,1.1),(38.67,-1.81,10.83,.91),
        (39.33,-2.12,11.32,.72),(42,-2.7,13,.6),(44,-1.15,12.54,.49),
        (45,.3,11.86,-.38),(46.5,2.42,11.46,-1.04),(48,2.06,9.25,-1.09),
        (49.67,-.48,7.8,-.66),(51,-1.3,6.7,.54),(53,.7,4,.78),
        (54.5,-.2,1.54,.16),(55.5,-.46,.24,.58),(55.75,-.46,0,.58),(60,-.46,0,.58)]:
    pose(pip,t,location=(x,0,z),rotation_euler=(0,0,turn))

# Lean into the jump and the turns, then flare and settle over the toes.
for t, lean, bank in [(0,0,0),(2,.042,0),(4.42,0,0),(4.83,.15,0),(5.25,-.05,0),
        (6,.04,-.09),(9,.02,.11),(12.12,0,-.17),(13.66,.04,-.06),
        (14.88,.03,.145),(16.16,0,0),(18,0,0),
        (23.58,.09,0),(25,0,0),(30,0,0),(31,.085,0),(32,0,0),
        (38.58,.12,0),(39.33,-.125,-.05),(40.33,0,0),(43.5,0,.09),
        (45,.015,-.16),(46.75,.105,0),(48,.08,-.09),(50,.04,.15),
        (51.33,.06,0),(53.33,.085,-.14),(54.5,.02,.03),(55.5,-.125,0),
        (55.83,.125,0),(56.25,0,0),(60,0,0)]:
    pose(body,t,rotation_euler=(lean,bank,0))
for i in range(s.frame_end):
    animate_pip(rig, i/s.render.fps)

# Eyes lead each change of subject. Let the bill follow and settle a few
# exposures later. Keep still holds around the answering nod and final wink.
for t,p,r,y in [(0,0,0,-.55),(.5,0,0,-.55),(.92,-.46,.065,-.54),
        (1.33,-.45,.06,-.53),(1.67,-.33,-.04,.04),(2.16,.05,-.09,.28),
        (2.92,-.13,.07,.28),(3.67,-.04,-.12,.23),(4,-.04,-.12,.23),
        (4.58,-.39,0,.17),(4.83,-.43,0,.17),(5.25,-.25,.04,.13),
        (6,-.3,.03,.04),(9,-.41,.06,.15),(11,-.29,.03,.14),
        (11.75,-.44,-.03,-.02),(12.17,-.5,-.06,-.24),(13.42,-.18,.04,-.12),
        (14.17,-.29,.06,-.06),(14.83,-.48,.08,.14),(15.58,-.14,0,.24),
        (16,-.1,-.04,.16),(18,.14,-.08,.015),
        (18.42,.22,.13,.16),(19.5,.05,.04,.03),(21.42,.19,.06,.06),
        (23.42,.02,-.11,.045),(24.5,.2,-.08,-.1),(25.33,.09,.02,.025),
        (27,.21,.08,-.02),(29.75,.11,0,-.03),(30.5,.11,0,-.03),
        (31,.24,.11,-.09),(31.25,.24,.11,-.09),(32,.095,0,-.05),
        (33,.095,0,-.05),(34,-.31,-.06,.05),(35.83,-.17,.04,-.04),
        (37,.01,.06,-.03),(38.5,.22,-.03,.04),(39,.135,0,.06),
        (39.75,-.19,-.075,.13),(41.08,-.36,.06,.2),(43,-.16,.1,.17),
        (44,-.07,.04,.11),(44.5,.37,-.07,-.09),(45.17,.37,.09,-.17),
        (46.75,.255,.085,.055),(47.42,.24,.04,.05),(47.92,-.09,.015,.09),
        (48.75,-.18,0,.09),(49.5,-.28,.07,.17),(50,-.42,0,.3),
        (50.75,-.1,-.08,.34),(51.5,.19,-.1,.23),(53.42,.19,.04,.09),
        (54,.39,.07,-.44),(54.83,.4,.04,-.43),(55.58,.32,0,-.43),
        (55.92,.16,0,-.41),(56.42,.02,.085,.14),(56.83,-.21,.06,.23),
        (57.58,-.41,.035,-.53),(58,-.13,0,-.55),(58.25,-.24,0,-.55),
        (58.67,-.11,0,-.55),(59.14,0,0,-.58),(59.42,0,0,-.58),
        (59.58,-.02,-.075,-.58),(60,0,0,-.58)]:
    pose(head,t,rotation_euler=(p,r,y))
for t in [2.5,4.75,9,13.5,19,22.5,26,31,33.5,38.83,44.75,48.25,52.5,55.83,58]:
    for e in eyes:
        blink(e,t)
blink(eyes[0],59.5)

for t,x,z,spin in [(0,-.38,2.56,0),(1,-.38,2.7,.3),(2,1.45,1.6,2),
        (3,1.26,2,3),(4,.84,1.75,4),(4.58,1.42,2.53,4.8),
        (5.17,1.69,2.86,5.2),(6,1.79,3.52,6),(9,.82,6.45,9),
        (10.67,2.46,8.64,10.67),(11.5,2.04,10.03,11.5),
        (12.25,.34,11.18,12.25),(13.5,-2.04,11.6,13.5),
        (14.17,-2.45,12.42,14.17),(14.92,-1.12,12.88,14.92),
        (15.83,.54,11.89,15.83),(18,.4,10.6,18),
        (22,-1,10.8,21),(25,-2,9.7,23),(28,-1.6,10.8,25),
        (30,-1.8,9.91,26),(32,-1.8,9.89,27),(34,-.56,11.6,29),
        (36,1.3,12.28,32),(37,1.3,11.8,33),(38,1.3,11.15,33),
        (39,1.3,11.8,34),(41,1.3,16,38),(43,-.5,15,40),
        (46,-.2,13.4,43),(49,-1.65,9.98,47),(52,2.59,6.24,50),(53,2.52,4.83,51),(55,.95,2,54),
        (55.75,1.69,1.44,55.75),(56,1.66,1.5,56),(57,.7,2.5,58),(58,-.38,2.55,60),
        (58.25,-.38,2.86,60.2),(58.6,-.38,2.53,60.32),(60,-.38,2.53,60.32)]:
    depth = .4 if 36 <= t <= 39 else (-.55 if 18<t<34 else -.18)
    pose(star,t,location=(x,depth,z),rotation_euler=(0,spin,0))

# Clear the rising fluke, then let Dipper cross above Pip as he turns home.
for t, lift in [(45, 0), (46.12, .78), (47.5, 0)]:
    pose(pip, t, delta_location=(0, 0, lift))
for t, lift in [(43, 0), (43.95, .97), (44.83, 1.22), (46, .74), (47.5, 0),
                (48.5, 1.18), (49.92, 1.78), (51.67, 0)]:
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

direct_gaze(aim, star, whale_eyes[0])
prepare_project()
s.frame_set(1)
bpy.ops.wm.save_as_mainfile(filepath=str(root/'Star Tide.blend'),compress=True)
