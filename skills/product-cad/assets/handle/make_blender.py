"""Build the same contour as a Blender mesh, then reopen and check the saved file."""
import bpy
import sys
from math import cos, sin, radians
from mathutils import Vector
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from handle_profile import key, points, bends, depth, height, reach, verify

out = Path(key + ".blend").resolve()
if out.exists():
    raise FileExistsError("Build each revision in a new directory")
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.unit_settings.system = 'METRIC'
scene.unit_settings.scale_length = .001
scene.unit_settings.length_unit = 'MILLIMETERS'

ring = []
for i, pt in enumerate(points):
    ring.append(pt)
    if i in bends:
        x, z, r, u, v = bends[i]
        for j in range(1, 24):
            angle = radians(u + (v-u)*j/24)
            ring.append((x + r*cos(angle), z + r*sin(angle)))
n = len(ring)
vertices = [(x, y, z) for y in (-depth/2, depth/2) for x, z in ring]
faces = [(i, (i+1) % n, n + (i+1) % n, n+i) for i in range(n)]
faces.extend([tuple(reversed(range(n))), tuple(range(n, 2*n))])
mesh = bpy.data.meshes.new(key)
mesh.from_pydata(vertices, [], faces)
mesh.update()
if mesh.validate(verbose=True):
    raise ValueError("Mesh required repair")
obj = bpy.data.objects.new(key, mesh)
scene.collection.objects.link(obj)
for face in mesh.polygons:
    face.use_smooth = True
mesh.set_sharp_from_angle(angle=radians(30))
for screen in bpy.data.screens:
    for area in screen.areas:
        if area.type == 'VIEW_3D':
            view = area.spaces.active.region_3d
            view.view_location = (reach/2, 0, height/2)
            view.view_distance = 2 * max(height, reach, depth)
            area.spaces.active.overlay.show_overlays = False
bpy.ops.wm.save_as_mainfile(filepath=str(out), compress=True)
bpy.ops.wm.open_mainfile(filepath=str(out))
part = bpy.data.objects[key]
world = [part.matrix_world @ Vector(p) for p in part.bound_box]
verify("Blender", [max(axis) - min(axis) for axis in zip(*world)])
