"""Star Tide. Animate in seconds, on twos at 24 fps."""
import sys
from pathlib import Path
from math import sin, cos, pi, tau
from random import Random

import bpy

sys.path.insert(0, str(Path(__file__).resolve().parent))
from film import (root, s, cam, ramp, group, paint, light, key, rgb,
                  pip, body, head, wings, eyes, ribbon, star, gem, cream,
                  black, white, gold, sparks)

s.render.fps = 12
s.frame_end = 60 * s.render.fps
s.render.filepath = '//frames/tide/'
s.cycles.samples = 10
for obj in [cam, cam.data, head, body, ribbon, star, *eyes, *(w for _,w in wings)]:
    obj.animation_data_clear()
for obj in sparks:
    obj.hide_render = True

def pose(obj, t, **props):
    key(obj, 1 + round(s.render.fps*t), **props)

# Continue the twilight gradient up into deep water colours.
sky = bpy.data.objects['Sky']
sky.scale.x, sky.scale.z = 12, 13
sky.location.z = 10.1
for el in list(ramp.color_ramp.elements):
    el.position *= 5.3/26
for h, code in [(10,'322369'),(15,'174577'),(22,'080e31')]:
    ramp.color_ramp.elements.new((h+2.9)/26).color = rgb(code)
for obj in list(s.objects):
    if obj.type == 'LIGHT' and obj.data.type == 'AREA':
        other = obj.copy()
        s.collection.objects.link(other)
        other.location.z += 10

# Share sphere meshes across the many flecks of clay.
meshes = {}
def shape(name, xyz, size, material, parent=None, rot=(0,0,0)):
    if material not in meshes:
        mesh = sparks[0].data.copy()
        mesh.materials[0] = material
        meshes[material] = mesh
    obj = bpy.data.objects.new(name, meshes[material])
    s.collection.objects.link(obj)
    obj.parent, obj.location, obj.scale, obj.rotation_euler = parent, xyz, size, rot
    return obj

rng = Random(38)
for i in range(158):
    r = rng.uniform(.008,.034)
    shape('Dust',(rng.uniform(-10,10),8,rng.uniform(2,18)),(r,r,r),cream)

foam, shadow = paint('ceb9eb'), paint('867ac1')
for i,(x,z,size) in enumerate([(-4,3.6,1),(4,5,1.4),(-2,6,.65),
        (-6,9,1.4),(5,11,1),(-4,12,.75),(1,14,1.5),(-7,15,1)]):
    cloud = group('Drift',(x,4,z))
    for j in range(-2,3):
        r = size*(.8-.19*abs(j))
        shape('Puff',(.54*j*size,0,.35*r),(.84*size,.65*size,r),foam,cloud)
    shape('Mist',(0,.08,-.14*size),(1.94*size,.6*size,.34*size),shadow,cloud)
    for t in range(0,61,5):
        pose(cloud,t,location=(x+1.4*sin(.14*t+i),4,z+.22*sin(.33*t+i)))

# A calf with a double fluke, pleated chin and gold freckles.
sea, milk, fin, blush = map(paint,['268aa1','ffe4bb','215079','fd8174'])
whale = group('Marina',(0,0,0))
shape('Back',(0,0,0),(3,1.56,1.67),sea,whale)
shape('Chin',(-.38,-.015,-.58),(2.58,1.49,1.19),milk,whale)
tail = group('Peduncle',(1.43,0,0),whale)
shape('Peduncle',(1.13,0,.13),(1.73,.85,.76),sea,tail,(0,-.25,0))
for sign in (-1,1):
    shape('Fluke',(3.06,0,.66+.46*sign),(.95,.31,.38),fin,tail,(0,-.68*sign,0))
for j in range(6):
    x = -2.28+j*.34
    for k in range(11):
        a = .45+.063*k
        r = (1-((x+.38)/2.58)**2)**.5
        shape('Pleat',(x,-.015-1.49*r*cos(a),-.58-1.19*r*sin(a)),
              (.034,.062,.062),milk,whale)
flipper = group('Paddle',(.48,-1.38,-.22),whale)
shape('Paddle',(.76,0,0),(1.21,.38,.49),fin,flipper)
for j in range(10):
    x = -.4+.29*j
    z = .52+.18*sin(j*1.4)
    y = -1.56*(1-(x/3)**2-(z/1.67)**2)**.5
    r = .065+.047*cos(j*2)
    shape('Freckle',(x,y,z),(r,.053,r),gold,whale)
eye = group('Wink',(-1.78,-1.23,.12),whale)
shape('Eye',(0,0,0),(.246,.175,.246),black,eye)
shape('Gleam',(-.072,-.15,.091),(.065,)*3,white,eye)
shape('Rouge',(-1.48,-1.36,-.24),(.275,.065,.135),blush,whale,(0,0,-.32))
for j in range(18):
    x = -2.88+.043*j
    z = -.43+.18*((j-10)/10)**2
    y = min(-1.56*max(0,1-(x/3)**2-(z/1.67)**2)**.5,
            -.015-1.49*max(0,1-((x+.38)/2.58)**2-((z+.58)/1.19)**2)**.5)
    shape('Smile',(x,y,z),(.046,.087,.044),fin,whale)

# Camera targets use screen height at the plane of Pip.
for t,x,z,w in [(0,-.36,1.4,5.75),(3,.22,1.42,5.9),(4.8,.3,1.48,6.4),(6,.4,2.26,7),(8,0,4.3,8),
        (10,0,6,8),(14,0,10.7,9),(18,-1,10.8,6),(22,0,10,13),
        (26,1,10,15),(30,-1.55,10.4,6),(33,-1.6,10.3,5.6),
        (36,0,11,10),(39,1,12,14),(43,1,13,16),(47,0,11,13),
        (50,0,9,10),(52,0,6.4,9),(54,0,3.6,8),(56,0,1.5,7),(60,-.3,1.4,5.8)]:
    pose(cam,t,location=(x,-12,z+1.85))
    pose(cam.data,t,ortho_scale=w)

for t,x,z,angle in [(0,15,9,0),(15,14,9,0),(20,6,9.3,-.08),
        (24,1.7,10,.04),(27,2,9.6,-.14),(30,1.62,10,0),(32,1.62,10,0),
        (34,2,9.4,-.12),(36,1.6,10,.05),(38,1.6,9.6,0),(39,1.6,10,0),
        (43,1.6,10,0),(45,.6,9.6,-.15),(48,-5,10,.25),(52,-16,13,.2)]:
    pose(whale,t,location=(x,.4,z),rotation_euler=(0,angle,0))
for i in range(121):
    t = i/2
    pose(tail,t,rotation_euler=(0,.33*sin(t*2.1)-.1,0))
    pose(flipper,t,rotation_euler=(0,.45+.4*cos(t*2.1),0))

def blink(obj,t):
    for df,h in [(-2,1),(0,.045),(1,.045),(3,1)]:
        pose(obj,t+df/s.render.fps,scale=(1,1,h))
for t in [23,28,31,34,38,44]:
    blink(eye,t)

for t,x,z,turn in [(0,-.46,0,.58),(4,-.46,0,.58),(5,-.46,0,1),
        (6,.35,1,1.1),(9,-1,3.8,.7),(12,1,7.7,.2),(15,-1.3,10,.8),
        (18,-1.6,9.4,1.1),(21,-2.5,9,1.3),(24,-4,8.6,1.1),
        (27,-3.8,9.5,1.1),(30,-2.8,9,1.3),(32,-2.8,9,1.3),
        (34,-3.3,8.6,.9),(36,-2,10,1.1),(39,-1.6,11,.75),
        (42,-2.7,13,.3),(45,.3,11.6,-.85),(48,1.7,9.1,-1.2),
        (51,-1.3,6.7,-.6),(53,.7,4,.7),(55,-.46,.9,.45),
        (55.75,-.46,0,.58),(60,-.46,0,.58)]:
    pose(pip,t,location=(x,0,z),rotation_euler=(0,0,turn))
for i in range(s.frame_end + 1):
    t = i/s.render.fps
    flying = max(0,min(1,(t-4.8)*2,(56-t)*2))
    flap = .85+.78*sin(t*tau*2)
    for side,wing in wings:
        pose(wing,t,rotation_euler=(.38*flying,-side*flying*flap,-side*.55*flying))
    pose(ribbon,t,rotation_euler=(.22*sin(t*7)+.32*flying,0,.15*cos(t*5)))
    squash = sum(a*max(0,1-abs(t-at)/.28) for at,a in [(4.8,-.22),(5.2,.12),(55.83,-.23),(56.17,.09)])
    h = 1+squash+.022*sin(t*4)+flying*.047*sin(t*tau*2-.6)
    pose(body,t,scale=(h**-.5,h**-.5,h))
for t,p,r,y in [(0,0,0,-.55),(1,-.45,.2,-.4),(3,-.12,-.2,.5),(5,-.5,0,.1),
        (10,-.4,.2,0),(15,-.12,0,.1),(18,.15,-.3,.32),(23,-.25,0,.16),
        (27,.1,.12,0),(30,0,0,0),(31,.18,.18,-.15),(32,0,0,0),
        (35,-.47,0,0),(40,-.55,-.2,.4),(43,.12,0,-.6),(48,.22,0,-.2),
        (53,.36,0,-.3),(56,.2,0,0),(57,-.5,0,.1),(59,0,0,-.55),(60,0,0,-.55)]:
    pose(head,t,rotation_euler=(p,r,y))
for t in [1.5,4.75,9,14,19,21,26,31.4,34,39,44,49,54,55.83,58]:
    for e in eyes:
        blink(e,t)
blink(eyes[0],59.5)

for t,x,z,spin in [(0,-.38,2.515,0),(1,-.38,2.7,.3),(2,1.45,1.6,2),
        (3,1.26,2,3),(4,.66,1.75,4),(6,1.5,3.4,6),(9,-.3,6.2,9),
        (12,1.4,10.3,12),(15,.25,11.8,15),(18,.4,10.6,18),
        (22,-1,10.8,21),(25,-2,9.7,23),(28,-1.6,10.8,25),
        (30,-1.7,10.5,26),(32,-1.6,10.48,27),(34,-.56,11.6,29),
        (36,1.3,12,32),(37,1.3,11.52,33),(38,1.3,11.15,33),
        (39,1.3,11.7,34),(41,1.3,16,38),(43,-.5,15,40),
        (46,1.7,12,43),(49,-.2,9,47),(52,1.4,5,50),(55,.65,2,54),
        (56,1.3,1.5,56),(57,.7,2.5,58),(58,-.38,2.55,60),
        (58.25,-.38,2.86,60.2),(58.6,-.38,2.53,60.32),(60,-.38,2.53,60.32)]:
    pose(star,t,location=(x,-.55 if 18<t<34 else -.18,z),rotation_euler=(0,spin,0))

def little_star():
    obj = gem.copy()
    obj.parent = None
    s.collection.objects.link(obj)
    return obj

# Ballistic jets break into a shower of little stars.
for i in range(84):
    obj = little_star()
    start = 39+i*.067
    v = rng.uniform(3,6)
    dx = rng.uniform(-3.4,3.4)
    depth = rng.uniform(-1,2)
    size = rng.uniform(.24,.77)
    for j in range(25):
        dt = j/6
        h = size*min(1,j/2,(24-j)/5)
        pose(obj,start+dt,location=(1.3+dx*dt,depth,11.53+v*dt-1.48*dt**2),
             rotation_euler=(pi/2,i+dt*3,0),scale=(h,)*3)

# Echo the fountain over the roofs, behind the bird.
for i in range(16):
    mote = little_star()
    x = rng.choice([-1,1])*rng.uniform(1.2,3.4)
    start = 53+i*.34
    for j,h in enumerate((0,.29,.21,0)):
        pose(mote,start+j*.68,location=(x-.22*j,2,3.6-.67*j-.16*j*j),
             scale=(h,)*3,rotation_euler=(pi/2,i+j,0))

s.frame_set(1)
bpy.ops.wm.save_as_mainfile(filepath=str(root/'Star Tide.blend'),compress=True)
