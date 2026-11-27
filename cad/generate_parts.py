#!/usr/bin/env python3
"""Parametric printable parts for the SG tropical ERV retrofit.

Generates STL + 3MF for every printable part in the design, tuned for a
Bambu Lab P2S (256 x 256 x 256 mm build volume) in PETG or ASA.

Requires: pip install trimesh manifold3d networkx numpy
Usage:    python3 generate_parts.py [--out DIR]

All dimensions in millimetres. Edit the PARAMS block to adapt.
"""
import argparse
import math
import os

import numpy as np
import trimesh
from trimesh.creation import box, cylinder

# ---------------- PARAMS ----------------
P = dict(
    wall=2.4,                # general wall thickness (2 perimeters @0.4+)
    duct_big_id=150.0,       # nominal duct size, big end (6 in class)
    duct_small_id=100.0,     # nominal duct size, small end (4 in class)
    duct_clearance=5.0,      # spigot OD = nominal ID - clearance (duct slips over)
    reducer_len=100.0,       # total reducer length
    taper_len=40.0,          # length of the tapered section
    rib_h=2.0,               # grip-rib height on spigots
    rib_w=4.0,               # grip-rib width
    door_size=200.0,         # door vent outer square
    door_border=12.0,        # door vent frame border width
    door_thk=20.0,           # door vent frame thickness (per half; 2x20 ~= 40 mm door)
    louvre_angle=45.0,       # louvre tilt, degrees
    louvre_chord=25.0,       # louvre slat chord (depth)
    louvre_t=2.5,            # louvre slat thickness
    louvre_gap=28.0,         # louvre spacing pitch
    damper_id=150.0,         # backdraft damper bore
    damper_len=30.0,         # damper ring length
    damper_wall=6.0,         # damper ring wall
    flap_t=3.0,              # damper disc thickness
    axle_d=3.0,              # damper axle hole (M3 / 3 mm pin)
    filter_pad=200.0,        # filter media square (cut-to-size MERV-13 pad)
    filter_border=15.0,      # cassette border width
    filter_frame_t=5.0,      # cassette frame thickness (per half)
    filter_rib=5.0,          # support grid rib width/height
    mesh_ring_wall=10.0,     # insect-mesh clamp ring radial width
    mesh_ring_t=4.0,         # clamp ring thickness
    bolt_d=4.5,              # M4 clearance hole
    seam_allowance=0.15,     # assembly clearance
)


def lofted_tube(stations, wall, n=96):
    """Watertight tube lofted through (z, r_outer) stations, axis Z."""
    verts, faces = [], []
    S = len(stations)
    for z, r in stations:
        for rr in (r, r - wall):
            for i in range(n):
                a = 2 * np.pi * i / n
                verts.append((rr * np.cos(a), rr * np.sin(a), z))

    def idx(s, k, i):
        return (s * 2 + k) * n + (i % n)

    for s in range(S - 1):
        for i in range(n):
            faces.append([idx(s, 0, i), idx(s, 0, i + 1), idx(s + 1, 0, i + 1)])
            faces.append([idx(s, 0, i), idx(s + 1, 0, i + 1), idx(s + 1, 0, i)])
            faces.append([idx(s, 1, i), idx(s + 1, 1, i + 1), idx(s, 1, i + 1)])
            faces.append([idx(s, 1, i), idx(s + 1, 1, i + 1), idx(s + 1, 1, i)])
    for s, flip in ((0, True), (S - 1, False)):
        for i in range(n):
            if flip:
                faces.append([idx(s, 0, i), idx(s, 1, i + 1), idx(s, 1, i)])
                faces.append([idx(s, 0, i), idx(s, 0, i + 1), idx(s, 1, i + 1)])
            else:
                faces.append([idx(s, 0, i), idx(s, 1, i), idx(s, 1, i + 1)])
                faces.append([idx(s, 0, i), idx(s, 1, i + 1), idx(s, 0, i + 1)])
    m = trimesh.Trimesh(np.array(verts), np.array(faces), process=True)
    trimesh.repair.fix_inversion(m)
    trimesh.repair.fix_winding(m)
    return m


def ring(r_out, r_in, h, sections=128):
    """Hollow cylinder along Z, centered at origin."""
    outer = cylinder(radius=r_out, height=h, sections=sections)
    inner = cylinder(radius=r_in, height=h + 2, sections=sections)
    return outer.difference(inner, engine="manifold")


def spigot(r_out, length, wall, ribs=3):
    """Plain duct spigot (hollow tube) with grip ribs, axis Z, base at z=0."""
    tube = ring(r_out, r_out - wall, length)
    tube.apply_translation([0, 0, length / 2])
    parts = [tube]
    for i in range(ribs):
        z = (i + 1) * length / (ribs + 1)
        rib = ring(r_out + P["rib_h"], r_out - 0.2, P["rib_w"])
        rib.apply_translation([0, 0, z])
        parts.append(rib)
    out = parts[0]
    for p in parts[1:]:
        out = out.union(p, engine="manifold")
    return out


def make_duct_reducer():
    """150 -> 100 mm tapered duct reducer (duct tape / clamp fit)."""
    r_big = (P["duct_big_id"] - P["duct_clearance"]) / 2
    r_small = (P["duct_small_id"] - P["duct_clearance"]) / 2
    straight = (P["reducer_len"] - P["taper_len"]) / 2

    body = lofted_tube(
        [(0, r_big), (straight, r_big),
         (straight + P["taper_len"], r_small), (P["reducer_len"], r_small)],
        P["wall"],
    )

    # grip ribs
    for z in (straight * 0.5, P["reducer_len"] - straight * 0.5):
        r = r_big if z < straight else r_small
        rib = ring(r + P["rib_h"], r - 0.2, P["rib_w"])
        rib.apply_translation([0, 0, z])
        body = body.union(rib, engine="manifold")
    return body


def _louvre_frame(with_slats=True):
    """One half of the 200 mm door louvre vent."""
    s = P["door_size"]
    b = P["door_border"]
    t = P["door_thk"]
    outer = box([s, s, t])
    inner = box([s - 2 * b, s - 2 * b, t + 2])
    frame = outer.difference(inner, engine="manifold")
    if with_slats:
        opening = s - 2 * b
        n = int((opening - P["louvre_chord"] * math.cos(math.radians(P["louvre_angle"])))
                // P["louvre_gap"]) + 1
        y0 = -((n - 1) * P["louvre_gap"]) / 2
        for i in range(n):
            slat = box([opening, P["louvre_chord"], P["louvre_t"]])
            rot = trimesh.transformations.rotation_matrix(
                math.radians(P["louvre_angle"]), [1, 0, 0])
            slat.apply_transform(rot)
            slat.apply_translation([0, y0 + i * P["louvre_gap"], 0])
            frame = frame.union(slat, engine="manifold")
    # M4 bolt holes at the four corners (through both halves + door)
    for dx in (-1, 1):
        for dy in (-1, 1):
            hole = cylinder(radius=P["bolt_d"] / 2, height=3 * t)
            hole.apply_translation([dx * (s / 2 - b / 2), dy * (s / 2 - b / 2), 0])
            frame = frame.difference(hole, engine="manifold")
    return frame


def make_door_vent_front():
    return _louvre_frame(with_slats=True)


def make_door_vent_back():
    # mirrored louvres so sight lines are blocked both ways
    back = _louvre_frame(with_slats=True)
    flip = trimesh.transformations.rotation_matrix(math.pi, [0, 1, 0])
    back.apply_transform(flip)
    return back


def make_backdraft_ring():
    """150 mm butterfly backdraft damper body: ring + axle holes + stop ribs."""
    r_in = P["damper_id"] / 2
    r_out = r_in + P["damper_wall"]
    body = ring(r_out, r_in, P["damper_len"])
    # axle holes through both walls, at mid-length, on X axis
    for side in (-1, 1):
        h = cylinder(radius=P["axle_d"] / 2 + 0.1, height=P["damper_wall"] + 2)
        rot = trimesh.transformations.rotation_matrix(math.pi / 2, [0, 1, 0])
        h.apply_transform(rot)
        h.apply_translation([side * (r_in + P["damper_wall"] / 2), 0, 0])
        body = body.difference(h, engine="manifold")
    # stop ribs: two small blocks on one side of the bore, one-way opening
    for side in (-1, 1):
        rib = box([P["damper_wall"] + 4, 8, 6])
        rib.apply_translation([side * (r_in - 1), 0, -P["damper_len"] / 2 + 5])
        body = body.union(rib, engine="manifold")
    return body


def make_backdraft_flap():
    """Butterfly disc with axle bore; pin with 3 mm wire or M3 screw."""
    r = P["damper_id"] / 2 - 1.5
    disc = cylinder(radius=r, height=P["flap_t"], sections=128)
    # axle bosses along X
    for side in (-1, 1):
        boss = cylinder(radius=5, height=P["flap_t"], sections=48)
        boss.apply_translation([side * (r - 6), 0, 0])
        disc = disc.union(boss, engine="manifold")
    # axle bore through the whole disc on X
    bore = cylinder(radius=P["axle_d"] / 2, height=2 * P["damper_id"])
    rot = trimesh.transformations.rotation_matrix(math.pi / 2, [0, 1, 0])
    bore.apply_transform(rot)
    disc = disc.difference(bore, engine="manifold")
    # weight bead on the closing half so it self-seals at zero flow
    bead = box([r, 4, 4])
    bead.apply_translation([0, -r / 2, -P["flap_t"] / 2 - 1])
    disc = disc.union(bead, engine="manifold")
    return disc


def _filter_frame(with_grid):
    pad = P["filter_pad"]
    b = P["filter_border"]
    t = P["filter_frame_t"]
    outer = box([pad + 2 * b, pad + 2 * b, t])
    inner = box([pad, pad, t + 2])
    frame = outer.difference(inner, engine="manifold")
    if with_grid:
        n = 4
        for i in range(1, n):
            x = -pad / 2 + i * pad / n
            r1 = box([P["filter_rib"], pad, P["filter_rib"]])
            r1.apply_translation([x, 0, -t / 2 + P["filter_rib"] / 2])
            r2 = box([pad, P["filter_rib"], P["filter_rib"]])
            r2.apply_translation([0, x, -t / 2 + P["filter_rib"] / 2])
            frame = frame.union(r1, engine="manifold")
            frame = frame.union(r2, engine="manifold")
    # 8x M4 holes (corners + mid-edges)
    offs = [-(pad / 2 + b / 2), 0, (pad / 2 + b / 2)]
    for dx in offs:
        for dy in offs:
            if dx == 0 and dy == 0:
                continue
            if abs(dx) > 0 and abs(dy) > 0 or (dx == 0) != (dy == 0):
                h = cylinder(radius=P["bolt_d"] / 2, height=3 * t)
                h.apply_translation([dx, dy, 0])
                frame = frame.difference(h, engine="manifold")
    return frame


def make_filter_base():
    return _filter_frame(with_grid=True)


def make_filter_clamp():
    return _filter_frame(with_grid=False)


def make_mesh_ring(recessed):
    """Insect-mesh clamp ring pair for a 150 mm duct end (dengue control)."""
    r_in = P["duct_big_id"] / 2 - 1
    r_out = r_in + P["mesh_ring_wall"]
    body = ring(r_out, r_in, P["mesh_ring_t"])
    if recessed:
        pocket = cylinder(radius=r_out - 3, height=2, sections=128)
        pocket.apply_translation([0, 0, P["mesh_ring_t"] / 2 - 1])
        body = body.difference(pocket, engine="manifold")
    for i in range(6):
        a = i * math.pi / 3
        h = cylinder(radius=1.75, height=3 * P["mesh_ring_t"])
        h.apply_translation([(r_out - 5) * math.cos(a), (r_out - 5) * math.sin(a), 0])
        body = body.difference(h, engine="manifold")
    return body


PARTS = {
    "duct-reducer-150-100": make_duct_reducer,
    "door-louvre-vent-front": make_door_vent_front,
    "door-louvre-vent-back": make_door_vent_back,
    "backdraft-damper-ring-150": make_backdraft_ring,
    "backdraft-damper-flap-150": make_backdraft_flap,
    "filter-cassette-base-200": make_filter_base,
    "filter-cassette-clamp-200": make_filter_clamp,
    "mesh-ring-150-recessed": lambda: make_mesh_ring(True),
    "mesh-ring-150-flat": lambda: make_mesh_ring(False),
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=os.path.dirname(os.path.abspath(__file__)))
    ap.add_argument("--only", default=None, help="comma-separated part names")
    args = ap.parse_args()
    stl_dir = os.path.join(args.out, "stl")
    mf_dir = os.path.join(args.out, "3mf")
    os.makedirs(stl_dir, exist_ok=True)
    os.makedirs(mf_dir, exist_ok=True)
    only = set(args.only.split(",")) if args.only else None
    for name, fn in PARTS.items():
        if only and name not in only:
            continue
        mesh = fn()
        assert mesh.is_watertight, f"{name}: not watertight"
        ext = mesh.extents
        assert max(ext) <= 256, f"{name}: exceeds P2S bed ({ext})"
        stl_path = os.path.join(stl_dir, name + ".stl")
        mf_path = os.path.join(mf_dir, name + ".3mf")
        mesh.export(stl_path)
        mesh.export(mf_path)
        print(f"{name}: {len(mesh.faces)} faces, "
              f"extents {ext.round(1)}, vol {mesh.volume / 1000:.1f} cm3")


if __name__ == "__main__":
    main()
