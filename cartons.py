"""Estimate nominal panel counts using exact integer arithmetic."""

import argparse
import json
from typing import NamedTuple


class Estimate(NamedTuple):
    gross_mm2: int
    net_mm2: int
    pieces: int
    cartons: int
    extra_pieces: int


def positive(value):
    if type(value) is not int or value <= 0:
        raise ValueError("expected positive whole numbers")
    return value


def division_up(area, capacity):
    return (area + capacity - 1) // capacity


def estimate(width, height, unit, *, openings=(), face_mm=(140, 280), pack=5):
    """All wall and opening dimensions use unit. The panel face always uses mm."""
    if unit not in ("cm", "mm"):
        raise ValueError("unit must be cm or mm")
    scale = 10 if unit == "cm" else 1
    wall_w, wall_h = positive(width) * scale, positive(height) * scale
    face_w, face_h = face_mm
    face = positive(face_w) * positive(face_h)
    positive(pack)
    gross = net = wall_w * wall_h
    for w, h in openings:
        w, h = positive(w) * scale, positive(h) * scale
        if w > wall_w or h > wall_h:
            raise ValueError("an opening exceeds the wall dimensions")
        net -= w * h
    if net <= 0:
        raise ValueError("the remaining area must be positive")
    pieces = division_up(net, face)
    cartons = division_up(pieces, pack)
    return Estimate(gross, net, pieces, cartons, cartons * pack - pieces)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("width", type=int)
    parser.add_argument("height", type=int)
    parser.add_argument("--unit", choices=("cm", "mm"), required=True)
    parser.add_argument("--opening", type=int, nargs=2, action="append",
                        metavar=("W", "H"), default=[], help="repeat for separate openings")
    parser.add_argument("--face-mm", type=int, nargs=2, metavar=("W", "H"),
                        default=(140, 280), help="panel face in mm, default 140 280")
    parser.add_argument("--pack", type=int, default=5, help="pieces per carton, default 5")
    args = parser.parse_args()
    try:
        result = estimate(args.width, args.height, args.unit, openings=args.opening,
                          face_mm=args.face_mm, pack=args.pack)
    except ValueError as exc:
        parser.error(str(exc))
    print(json.dumps(result._asdict()))


if __name__ == "__main__":
    main()
