"""Shared XZ profile in mm. Origin on the mounting plane at the lower outer edge."""
import json
from math import isfinite
from pathlib import Path

spec = json.loads(Path("design.json").read_text(encoding="utf-8"))
key = spec["id"]
if not key.isalnum() or not key[0].isalpha():
    raise ValueError("Use an alphanumeric part ID beginning with a letter")
reach, depth, height, bar, radius = (
    spec[k + "_mm"] for k in ("reach", "depth", "height", "bar", "outer_radius")
)
size = (reach, depth, height)
if not (all(isfinite(v) for v in (*size, bar, radius)) and
        0 < bar < radius < min(reach, height / 2) and depth > 0):
    raise ValueError("Need 0 < bar < outside radius < min(reach, height/2), depth > 0")

x = reach - radius
z = height - radius
inner = radius - bar
points = [(0, height), (x, height), (reach, z), (reach, radius), (x, 0),
          (0, 0), (0, bar), (x, bar), (reach - bar, radius),
          (reach - bar, z), (x, height - bar), (0, height - bar)]
# Key = starting vertex index. Each bend spans a quarter circle.
bends = {1: (x, z, radius, 90, 0), 3: (x, radius, radius, 0, -90),
         7: (x, radius, inner, -90, 0), 9: (x, z, inner, 0, 90)}


def verify(label, actual):
    if any(abs(v - target) > .001 for v, target in zip(actual, size)):
        raise ValueError((label, actual, size))
    print(label, key, "XYZ mm", [round(v, 4) for v in actual], flush=True)
