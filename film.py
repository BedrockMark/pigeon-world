"""Little Dipper • run with Blender 5.3 in background mode."""
import bpy
import math
import random
from math import sin, cos, pi
from pathlib import Path
from mathutils import Vector

root = Path(__file__).resolve().parent
random.seed(7)
bpy.ops.wm.read_factory_settings(use_empty=True)
s = bpy.context.scene
s.render.engine = 'CYCLES'
prefs = bpy.context.preferences.addons['cycles'].preferences
for backend in ('OPTIX', 'CUDA'):
    try:
        prefs.compute_device_type = backend
        prefs.refresh_devices()
        if any(d.type == backend for d in prefs.devices):
            for d in prefs.devices:
                d.use = d.type == backend
            s.cycles.device = 'GPU'
            if backend == 'OPTIX':
                s.cycles.denoiser = 'OPTIX'
            break
    except TypeError:
        continue
s.cycles.samples = 12
s.cycles.max_bounces = 2
s.cycles.use_denoising = True
s.render.use_persistent_data = True
s.render.resolution_x, s.render.resolution_y = 960, 540
s.render.resolution_percentage = 100
s.render.fps = 20
s.frame_end = 120
s.render.filepath = '//frames/'
s.view_settings.view_transform = 'AgX'
s.view_settings.look = 'AgX - Medium High Contrast'
s.world = bpy.data.worlds.new('Blue hour')
s.world.color = (.32, .39, .63)

def rgb(code):
    return tuple((v/255)**2.2 for v in bytes.fromhex(code)) + (1,)

def paint(code, glow=0, gloss=.55):
    m = bpy.data.materials.new(code)
    m.diffuse_color = rgb(code)
    m.use_nodes = True
    p = m.node_tree.nodes['Principled BSDF']
    p.inputs['Base Color'].default_value = rgb(code)
    p.inputs['Roughness'].default_value = gloss
    p.inputs['Emission Color'].default_value = rgb(code)
    p.inputs['Emission Strength'].default_value = glow
    return m

def group(name, xyz, parent=None):
    o = bpy.data.objects.new(name, None)
    s.collection.objects.link(o)
    o.parent, o.location = parent, xyz
    return o

def shape(name, xyz, size, mat, parent=None, rot=(0,0,0), bevel=None):
    if bevel is None:
        bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=20)
        bpy.ops.object.shade_smooth()
    else:
        bpy.ops.mesh.primitive_cube_add()
    o = bpy.context.object
    o.name, o.scale = name, size
    if bevel:
        bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
        b = o.modifiers.new('Round edges', 'BEVEL')
        b.width, b.segments = bevel, 4
        o.modifiers.new('Weighted normals','WEIGHTED_NORMAL')
    o.parent, o.location, o.rotation_euler = parent, xyz, rot
    o.data.materials.append(mat)
    return o

def light(kind, xyz, energy, color, size, parent=None):
    bpy.ops.object.light_add(type=kind)
    o = bpy.context.object
    o.parent, o.location = parent, xyz
    o.data.energy, o.data.color = energy, rgb(color)[:3]
    if kind == 'AREA':
        o.data.size = size
        o.rotation_euler = (Vector((0,0,1))-o.location).to_track_quat('-Z','Y').to_euler()
    else:
        o.data.shadow_soft_size = size
    return o

light('AREA', (-4,-4,6), 670,'ffe6cc',5)
light('AREA', (2,3,4), 850,'ffab76',3)
bpy.ops.object.camera_add(location=(0,-12,3.25))
cam = s.camera = bpy.context.object
cam.rotation_euler = Vector((0,12,-1.85)).to_track_quat('-Z','Y').to_euler()
cam.data.type = 'ORTHO'
cam.data.ortho_scale = 6.6

# Layered skyline. The backdrop fades from apricot to indigo.
sky = paint('000000', 1)
tree = sky.node_tree
coord = tree.nodes.new('ShaderNodeTexCoord')
axis = tree.nodes.new('ShaderNodeSeparateXYZ')
ramp = tree.nodes.new('ShaderNodeValToRGB')
ramp.color_ramp.elements[0].color = rgb('ff9966')
ramp.color_ramp.elements[1].color = rgb('252053')
for pos, code in [(.35,'ffaaa1'),(.68,'8258ad')]:
    ramp.color_ramp.elements.new(pos).color = rgb(code)
tree.links.new(coord.outputs['Generated'],axis.inputs[0])
tree.links.new(axis.outputs['Z'],ramp.inputs[0])
tree.links.new(ramp.outputs[0],tree.nodes['Principled BSDF'].inputs['Emission Color'])
shape('Sky',(0,12,-.25),(8,.1,2.65),sky,bevel=0)
cream = paint('ffda91',2)
shape('Moon',(-2.25,10,.65),(.59,.05,.59),cream)
for i in range(47):
    r = random.uniform(.006,.019)
    shape('Starlight',(random.uniform(-4,4),9,random.uniform(.05,2)),(r,r,r),cream)
windows = paint('ffb45b',1.4)
for depth, code in [(7,'9565a1'),(4,'453766')]:
    wall = paint(code,.35)
    for i in range(-7,8):
        x = i*.63
        top = random.uniform(-.85,.16) + abs(x)*.17
        shape('Tower',(x,depth,top-2),(.32,.35,2),wall,bevel=.025)
        shape('Vent',(x+.08,depth,top),(.12,.16,.13),wall,bevel=.02)
        for j in range(12):
            if random.random()<.42:
                shape('Window',(x-.18+j%3*.18,depth-.355,top-.16-j//3*.23),
                      (.038,.01,.06),windows,bevel=0)
stone = paint('686483')
for i in range(-3,4):
    shape('Parapet',(1.45*i,0,-.18),(.723,.94,.18),stone,bevel=.045)
shape('Brickwork',(0,0,-.9),(5,.86,.56),paint('403559'),bevel=.01)

# Pip's joints use local pivots. Feet stay planted during the wind-up.
slate, ink, teal, silver, lilac, coral, gold, red = map(paint,
    ['42537a','243153','168484','c7d4ed','8396c0','ff7447','ffb436','ed243e'])
black, white = paint('090823',0,.18), paint('ffffff',.7)
pip = group('Pip',(-.46,0,0))
pip.rotation_euler.z = .58
body = group('Breast',(0,0,.18),pip)
shape('Belly',(0,.05,.68),(.7,.75,.74),lilac,body)
shape('Bib',(0,-.21,.69),(.595,.585,.65),silver,body)
shape('Throat',(0,-.13,1.17),(.5,.49,.54),teal,body)
head = group('Look',(0,-.16,1.53),body)
shape('Crown',(0,0,0),(.57,.55,.56),slate,head)
shape('Upper bill',(0,-.56,-.09),(.16,.255,.103),gold,head)
shape('Lower bill',(0,-.55,-.16),(.135,.2,.068),coral,head)
shape('Cere',(0,-.535,-.016),(.09,.085,.048),silver,head)
eyes, wings = [], []
for side in (-1,1):
    x = side
    eye = group('Blink',(.336*x,-.414,.066),head)
    eyes.append(eye)
    shape('Iris',(0,0,0),(.159,)*3,gold,eye)
    shape('Pupil',(.026*x,-.045,0),(.135,)*3,black,eye)
    shape('Catchlight',(.023*x,-.164,.052),(.039,)*3,white,eye)
    shape('Toe joint',(.24*x,0,.14),(.056,.056,.14),coral,pip)
    for n in (-1,0,1):
        shape('Toe',(.24*x+n*.063,-.105,.057),(.053,.185,.051),coral,pip,(0,0,.32*n))
    wing = group('Wing',(.53*x,-.11,.95),body)
    wings.append((side,wing))
    shape('Coverts',(.075*x,.21,-.21),(.22,.65,.43),slate,wing,(-.39,0,0))
    for n in range(3):
        shape('Flight feather',(.12*x,.59,-.22-.115*n),(.15,.55-.085*n,.13),ink,wing,(-.26,0,0))
        shape('Scallop',(.254*x,.16+n*.15,-.26+.032*n),(.05,.093,.144),lilac,wing,(.45,0,0))
    shape('Tail',(.11*x,.91,.55),(.21,.68,.105),ink,body,(.24,0,0))
shape('Scarf',(0,-.133,1.143),(.565,.541,.186),red,body)
shape('Knot',(-.52,-.06,1.16),(.18,)*3,red,body)
ribbon = group('Breeze',(-.53,0,1.16),body)
for n in range(2):
    shape('Ribbon',(-.22,.36,-.08*n),(.14,.51,.065),red,ribbon,(-.32*n,0,.54+n*.21))

# A bevelled five-point star.
star = group('Dipper',(0,0,0))
curve = bpy.data.curves.new('Star outline','CURVE')
curve.dimensions, curve.fill_mode = '2D','BOTH'
curve.extrude, curve.bevel_depth, curve.bevel_resolution = .042,.028,4
line = curve.splines.new('POLY')
line.points.add(9)
line.use_cyclic_u = True
for i,p in enumerate(line.points):
    radius = .255 if i%2==0 else .135
    p.co = (radius*sin(i*pi/5),radius*cos(i*pi/5),0,1)
gem = bpy.data.objects.new('Lucky star',curve)
s.collection.objects.link(gem)
gem.parent, gem.rotation_euler.x = star, pi/2
curve.materials.append(paint('ffbb21',1.15))
light('POINT',(0,-.15,.04),13,'ffb126',.4,star)
sparks = [shape('Spark',(0,0,0),(.01,)*3,cream) for _ in range(12)]

def key(obj, frame, **props):
    for name, value in props.items():
        setattr(obj,name,value)
        obj.keyframe_insert(data_path=name,frame=frame)

for f, x, z, tilt in [(1,3.95,3.45,3),(28,1.78,1.6,1.3),(43,1.45,1.85,.4),
                      (57,.65,2.86,-1),(68,-.38,2.36,-2.5),(77,-.42,2.93,-1.2),
                      (86,-.38,2.47,0),(88,-.38,2.36,0),(95,-.38,2.515,0),(100,-.38,2.515,0)]:
    key(star,f,location=(x,-.18,z),rotation_euler=(0,tilt,0))
for f, pitch, roll, turn in [(1,.16,0,-.3),(14,.04,0,.05),(28,0,.23,.45),
                             (42,-.13,-.17,.37),(60,-.55,0,.16),(68,.04,0,0),
                             (77,-.28,0,0),(86,.04,0,-.1),(100,0,0,-.55),(120,0,0,-.55)]:
    key(head,f,rotation_euler=(pitch,roll,turn))
for f, stretch, flap in [(1,1,0),(22,.96,.1),(32,1,.02),(57,1.055,.25),
                         (66,1,0),(70,.84,1.3),(76,1.02,.34),(85,1,.04),
                         (88,.925,.6),(95,1,.1),(104,1,0)]:
    key(body,f,scale=(stretch**-.5,stretch**-.5,stretch))
    for side,wing in wings:
        key(wing,f,rotation_euler=(0,-side*flap,0))
for eye, times in zip(eyes,[[9,69,87,109],[9,69,87]]):
    for t in times:
        for df,h in [(-2,1),(0,.05),(1,.05),(3,1)]:
            key(eye,t+df,scale=(1,1,h))
for f in range(1,125,5):
    key(ribbon,f,rotation_euler=(.2*sin(f*.3),0,.12*cos(f*.2)))
for i,o in enumerate(sparks):
    a = i*pi/6
    for df,r,h in [(0,.18,0),(4,.46,.044),(15,.88,0)]:
        key(o,86+df,location=(-.38+r*cos(a),-.7,2.51+r*sin(a)-.001*df**2),scale=(h,h,h))
for f,x,width in [(1,.1,6.6),(44,.24,6.55),(72,-.12,6.75),(97,-.29,6.08),(120,-.36,5.75)]:
    key(cam,f,location=(x,-12,3.42 if 44 <= f <= 72 else 3.25))
    key(cam.data,f,ortho_scale=width)

s.frame_set(1)
if __name__ == "__main__":
    bpy.ops.wm.save_as_mainfile(filepath=str(root/'Little Dipper.blend'),compress=True)
