"""Pip's glass eyes and the shared mark that directs them between subjects."""
from math import cos, pi, sin, tau

import bpy
from mathutils import Vector

from film import s, cam, eyes, group, ink, white, black, paint
from tide_art import enamel, loft, oval, pigment, pose, shape


def half_lid(eye, clay):
    """A replacement pair of lids for the exposures either side of a blink."""
    lids = group('Half blink', (0, 0, 0), eye)
    lids.scale = (0,)*3
    radius = .193  # Clear the raised catchlights when the pupil looks up.
    for side, stop in [(1, .13), (-1, -.62)]:
        pole = side*(pi/2-.002)
        rings = []
        for j in range(13):
            a = stop+(pole-stop)*j/12
            r, z = radius*cos(a), radius*sin(a)
            rings.append([(r*cos(i*tau/40), r*sin(i*tau/40), z) for i in range(40)])
        loft('Clay lid', rings[::side], clay, lids)
        r = radius*cos(stop)
        oval('Lid edge', (0, 0, radius*sin(stop)), (r, 0, 0), (0, r, 0), .008, ink, lids)
    return lids


def glass_eyes():
    """A curved amber iris fits flush against each ivory bead, even in profile."""
    aim = group('Eye aim', (0, -6, 2))
    aim.empty_display_type = 'SPHERE'
    aim.empty_display_size = .12
    ivory = paint('fff3dd', .11, .36)
    rim, amber = paint('472533', 0, .28), enamel('ec9234', .12)
    sky = paint('a4eaff', .37)
    clay = pigment('45577e', grain=31, depth=.003)
    lids = {}
    for side, eye in zip((-1, 1), eyes):
        for part in list(eye.children):
            bpy.data.objects.remove(part, do_unlink=True)
        eye.location = (.296*side, -.452, .065)
        shape('Eye socket', (0, .043, 0), (.187, .119, .19), ink, eye)
        shape('Ivory', (0, 0, 0), (.17,)*3, ivory, eye)
        lids[eye] = half_lid(eye, clay)
        pivot = group('Gaze', (0, 0, 0), eye)
        track = pivot.constraints.new('DAMPED_TRACK')
        track.target, track.track_axis = aim, 'TRACK_NEGATIVE_Y'

        # One continuous cap keeps the pupil and iris together at the edge.
        rings = []
        for angle in (.794, .755, .725, .675, .622, .57, .49, .4, .3, .2, .1, .001):
            r = .173*sin(angle)
            y = -.173*cos(angle) - .009*max(0, 1-(angle/.57)**2)
            rings.append([(r*cos(j*tau/48), y, r*sin(j*tau/48)) for j in range(48)])
        iris = loft('Iris', rings, rim, pivot)
        iris.data.materials.append(amber)
        iris.data.materials.append(black)
        for face in iris.data.polygons:
            row = face.index//48
            if face.loop_total == 4:
                face.material_index = 0 if row < 2 else 1 if row < 5 else 2
        shape('Catchlight', (-.03, -.172, .036), (.021, .01, .021), white, pivot)
        shape('Sky reflection', (.032, -.175, -.022), (.009, .006, .009), sky, pivot)
    return aim, lids


def direct_gaze(aim, star, marina):
    """Block the eye darts separately from the slower head and shoulder turns."""
    roof = Vector((-.46, 0, 0))
    cues = [(0, cam), (.33, star), (18.08, marina), (19.25, star),
            (20.83, marina), (24.25, star), (25, marina), (32.83, star),
            (43.86, marina), (47.42, star), (53.42, roof), (56.16, star), (58.83, cam)]
    cue = 0
    for frame in range(1, s.frame_end+1):
        s.frame_set(frame)
        t = (frame-1)/s.render.fps
        while cue+1 < len(cues) and t >= cues[cue+1][0]:
            cue += 1
        start, subject = cues[cue]
        center = (eyes[0].matrix_world.translation + eyes[1].matrix_world.translation)*.5
        view = (cam.matrix_world.translation-center).normalized()

        def sight(target):
            point = target if isinstance(target, Vector) else target.matrix_world.translation
            delta = point-center
            # Keep the same direction on screen. Limit the roll of the beads so
            # both pupils stay readable when the lamp is just above the bill.
            offset = delta-view*delta.dot(view)
            return offset/max(.42, offset.length)

        glance = sight(subject)
        if cue and t-start < 2/s.render.fps:
            glance = sight(cues[cue-1][1]).lerp(glance, (t-start)*s.render.fps/2)
        # One distant mark gives the eyes a little convergence without crossing.
        pose(aim, t, location=center+9*view+4.85*glance)
