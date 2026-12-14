"""Create a native sketch + extrusion and a STEP. Run in a new project folder."""
import sys
sys.dont_write_bytecode = True
if sys.platform == "darwin":
    sys.path.append("/Applications/FreeCAD.app/Contents/Resources/lib")
import FreeCAD as App, Part, Sketcher
from math import sin, cos, radians
from pathlib import Path
from handle_profile import key, points, bends, reach, depth, verify

native = Path(key + ".FCStd").resolve()
step = Path(key + ".step").resolve()
if native.exists() or step.exists():
    raise FileExistsError("Build each revision in a new directory")

doc = App.newDocument("Grip")
sk = doc.addObject("Sketcher::SketchObject", "Profile")
sk.addProperty("App::PropertyLength", "Reach", "Dimensions", "安装面至外缘").Reach = reach
V = App.Vector
pts = [V(x, z, 0) for x, z in points]
starts = [2 if i in bends and bends[i][3] > bends[i][4] else 1 for i in range(len(pts))]
constraints, driven = [], []
for i, a in enumerate(pts):
    b = pts[(i + 1) % len(pts)]
    start = starts[i]
    if i in bends:
        x, z, r, u, v = bends[i]
        angle = radians((u + v) / 2)
        mid = V(x + r * cos(angle), z + r * sin(angle), 0)
        sk.addGeometry(Part.Arc(a, mid, b) if start == 1 else Part.Arc(b, mid, a))
        constraints.append(Sketcher.Constraint("Radius", i, r))
    else:
        sk.addGeometry(Part.LineSegment(a, b))
    if a.x:
        driven.append((len(constraints), a.x - reach))
    constraints.extend([Sketcher.Constraint("DistanceX", i, start, a.x),
                        Sketcher.Constraint("DistanceY", i, start, a.y),
                        Sketcher.Constraint("Coincident", i, start, (i-1) % len(pts), 3-starts[i-1])])
sk.addConstraint(constraints)
for index, offset in driven:
    sk.setExpression(f"Constraints[{index}]", f"Reach + ({offset:.10f} mm)")
sk.Placement = App.Placement(V(0, -depth/2, 0), App.Rotation(V(1, 0, 0), 90))
sk.Visibility = False
part = doc.addObject("Part::Extrusion", key)
part.Base = sk
part.DirMode = "Custom"
part.Dir = V(0, 1, 0)
part.LengthFwd = depth
part.Solid = True
doc.recompute()
if not sk.FullyConstrained or len(part.Shape.Solids) != 1:
    raise ValueError((sk.State, part.State))
part.Shape.check(True)
doc.saveAs(str(native))
App.closeDocument(doc.Name)
doc = App.openDocument(str(native))
doc.recompute()
part = doc.getObject(key)
part.Shape.exportStep(str(step))
for label, shape in [("FreeCAD", part.Shape), ("STEP", Part.read(str(step)))]:
    shape.check(True)
    box = shape.optimalBoundingBox()
    verify(label, (box.XLength, box.YLength, box.ZLength))
App.closeDocument(doc.Name)
