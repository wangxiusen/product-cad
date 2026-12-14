"""Read-only STEP solid checks. Run with FreeCAD's Python. Solid IDs start at 1."""
import sys

sys.dont_write_bytecode = True
if sys.platform == "darwin":
    sys.path.append("/Applications/FreeCAD.app/Contents/Resources/lib")
try:
    import FreeCAD, Part
except ImportError:
    print('{"ok":false,"errors":["run with FreeCAD Python"]}')
    sys.exit(2)

import argparse
import json
import math
from itertools import combinations
from pathlib import Path

OVERLAP_MM3 = 1e-5


class Parser(argparse.ArgumentParser):
    def error(self, message):
        # argparse can include private filenames in its diagnostics.
        print(json.dumps({"ok": False, "errors": ["invalid arguments, see --help"]}))
        sys.exit(2)


def interference(solids, errors):
    boxes = [s.optimalBoundingBox() for s in solids]
    overlaps = []
    tested = 0
    for i, j in combinations(range(len(solids)), 2):
        if not boxes[i].intersect(boxes[j]):
            continue
        tested += 1
        common = solids[i].common(solids[j])
        volume = sum(abs(s.Volume) for s in common.Solids)
        if not common.isValid() or not math.isfinite(volume):
            errors.append(f"invalid intersection of solids {i+1}, {j+1}")
        elif volume > OVERLAP_MM3:
            overlaps.append({"solids": [i+1, j+1], "volume_mm3": volume})
    if overlaps:
        errors.append("interference")
    return {"threshold_mm3": OVERLAP_MM3, "tested_pairs": tested, "overlaps": overlaps}


def check(args):
    if args.file.suffix.lower() not in (".step", ".stp") or not args.file.is_file():
        return {"errors": ["expected an existing .step or .stp file"]}
    shape = Part.read(str(args.file))
    solids = shape.Solids
    errors = []
    result = {"solid_count": len(solids), "errors": errors, "interference": None}
    if not solids:
        errors.append("no solids")
        return result
    if not shape.isValid() or not shape.isClosed():
        errors.append("invalid or open shape")
    if len(shape.Faces) > sum(len(s.Faces) for s in solids):
        errors.append("faces outside solids")
    for i, solid in enumerate(solids, 1):
        if not solid.isValid() or not solid.isClosed() or not all(s.isClosed() for s in solid.Shells):
            errors.append(f"invalid or open solid {i}")
        elif not math.isfinite(solid.Volume) or solid.Volume <= 0:
            errors.append(f"invalid volume for solid {i}")
        else:
            try:
                solid.check(True)
            except Exception:
                errors.append(f"strict check failed for solid {i}")
    if args.interference and not errors:
        result["interference"] = interference(solids, errors)
    box = shape.optimalBoundingBox()
    size = [box.XLength, box.YLength, box.ZLength]
    result["size_mm"] = size
    if args.size:
        result.update(expected_mm=args.size, tolerance_mm=args.tolerance)
        for axis, actual, target in zip("XYZ", size, args.size):
            if abs(actual - target) > args.tolerance:
                errors.append(f"{axis} outside tolerance")
    if args.count is not None and len(solids) != args.count:
        errors.append(f"expected {args.count} solids")
    return result


if __name__ == "__main__":
    parser = Parser(description=__doc__)
    parser.add_argument("file", type=Path, metavar="FILE")
    parser.add_argument("--size", nargs=3, type=float, metavar=("X", "Y", "Z"), help="expected mm")
    parser.add_argument("--count", type=int, help="expected solid count")
    parser.add_argument("--tolerance", type=float, default=0.01, help="size tolerance in mm (default 0.01)")
    parser.add_argument("--interference", action="store_true", help="fail for overlaps above 1e-5 mm³")
    args = parser.parse_args()
    if not math.isfinite(args.tolerance) or args.tolerance < 0:
        parser.error("tolerance")
    if args.size and not all(math.isfinite(v) and v > 0 for v in args.size):
        parser.error("size")
    try:
        report = check(args)
        report["ok"] = not report["errors"]
        print(json.dumps(report, allow_nan=False))
        sys.exit(0 if report["ok"] else 1)
    except Exception as exc:
        print(json.dumps({"ok": False, "errors": [f"STEP check failed ({type(exc).__name__})"]}))
        sys.exit(2)
