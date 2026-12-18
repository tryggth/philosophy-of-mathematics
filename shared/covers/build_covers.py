#!/usr/bin/env python3
"""
Deterministic Mathematical SVG Cover Generator for the Philosophy of Mathematics Tetralogy.

Generates publication-grade full-bleed Royal Octavo PDF front covers (442.08pt x 663.12pt)
and 1400x1400 px square audiobook PNG covers from pure Python stdlib deterministic SVG geometry,
using TeX Gyre Pagella (the OpenType Palatino companion to the monograph interior).

Zero text labels, numerals, or axis ticks appear inside the mathematical engravings.
All floating-point coordinates are deterministically rounded to 3 decimal places.

Usage:
  PYTHONHASHSEED=0 python3 shared/covers/build_covers.py --out-dir /tmp/pom-covers --volume all
"""

from __future__ import annotations

import argparse
import math
import os
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Dict, List, Sequence, Tuple

# Exact Royal Octavo page dimensions (6.14in x 9.21in at 72 pt/in)
OCTAVO_W = 442.08
OCTAVO_H = 663.12
SQUARE_S = 1400.0

FONT_FAMILY = "TeX Gyre Pagella"

VOLUMES: Dict[str, dict] = {
    "vol1": {
        "slug": "vol1",
        "roman": "VOLUME I",
        "title": "CONJECTURE",
        "subtitle_lines": ["How Unsolved Problems", "Begin, Endure, and End"],
        "author": "JAMES F. WALTERS",
        "bg": "#0E1117",
        "bg_center": "#181E2A",
        "ivory": "#F4EFE6",
        "primary": "#D4A853",
        "secondary": "#7C6539",
        "tertiary": "#3B4659",
        "octavo_title_size": 34.0,
        "octavo_title_ls": 3.6,
        "square_title_size": 108.0,
        "square_title_ls": 11.0,
    },
    "vol2": {
        "slug": "vol2",
        "roman": "VOLUME II",
        "title": "THEORY BUILDING",
        "subtitle_lines": ["Architecture, Sight, and", "the Craft of Mathematics"],
        "author": "JAMES F. WALTERS",
        "bg": "#101823",
        "bg_center": "#192638",
        "ivory": "#F4EFE6",
        "primary": "#C97A53",
        "secondary": "#568896",
        "tertiary": "#2B4354",
        "octavo_title_size": 27.5,
        "octavo_title_ls": 2.4,
        "square_title_size": 88.0,
        "square_title_ls": 7.5,
    },
    "vol3": {
        "slug": "vol3",
        "roman": "VOLUME III",
        "title": "INTUITION",
        "subtitle_lines": ["One Word, Five Offices"],
        "author": "JAMES F. WALTERS",
        "bg": "#0D1B2A",
        "bg_center": "#162B42",
        "ivory": "#F4EFE6",
        "primary": "#DF9A43",
        "secondary": "#6BA3BE",
        "tertiary": "#2A4763",
        "octavo_title_size": 36.0,
        "octavo_title_ls": 4.8,
        "square_title_size": 116.0,
        "square_title_ls": 14.0,
    },
}


def f(v: float) -> str:
    """Deterministic 3-decimal coordinate formatting without -0.000."""
    if abs(v) < 0.0005:
        v = 0.0
    return f"{v:.3f}"


def xml_esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def _is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n < 4:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    k = 5
    while k * k <= n:
        if n % k == 0 or n % (k + 2) == 0:
            return False
        k += 6
    return True


# ---------------------------------------------------------------------------
# Engraving 1 (Vol I: Conjecture) -- The Unfinished Vault & Centering Arcs
# ---------------------------------------------------------------------------

def render_vol1_engraving(cx: float, cy: float, r: float, pal: dict) -> List[str]:
    """
    Pointed two-centered masonry arch with dressed lower voussoir courses,
    timber centering truss chords, Euclidean compass arcs, an illuminated open
    keystone void at the apex, and a subtle Re(s)=1/2 harmonic axis + prime spiral.
    """
    gold = pal["primary"]
    bronze = pal["secondary"]
    slate = pal["tertiary"]
    ivory = pal["ivory"]
    sw = r / 140.0  # normalized stroke unit

    out: List[str] = ['  <g id="engraving-vol1-vault" fill="none" stroke-linecap="round" stroke-linejoin="round">']

    # 1. Background golden-angle prime lattice & Re(s)=1/2 critical axis
    golden_angle = math.pi * (3.0 - math.sqrt(5.0))
    out.append(f'    <line x1="{f(cx)}" y1="{f(cy - r * 0.97)}" x2="{f(cx)}" y2="{f(cy + r * 0.94)}" '
               f'stroke="{gold}" stroke-width="{f(0.55 * sw)}" stroke-dasharray="{f(3.0 * sw)},{f(4.0 * sw)}" opacity="0.34"/>')

    # Harmonic zeta-zero conjugate wave envelopes around Re(s) = 1/2
    gammas = (14.135, 21.022, 25.011, 30.425)
    for gi, gamma in enumerate(gammas):
        pts_l: List[str] = []
        pts_r: List[str] = []
        amp = r * (0.13 + 0.050 * gi)
        n_steps = 80
        for s in range(n_steps + 1):
            t = -1.0 + 2.0 * s / n_steps
            y = cy + t * r * 0.86
            env = math.exp(-1.7 * t * t)
            dx = amp * env * (0.55 + 0.45 * math.cos(gamma * 0.24 * t))
            pts_l.append(f"{f(cx - dx)},{f(y)}")
            pts_r.append(f"{f(cx + dx)},{f(y)}")
        op = 0.24 - 0.035 * gi
        out.append(f'    <polyline points="{" ".join(pts_l)}" stroke="{slate}" stroke-width="{f(0.7 * sw)}" opacity="{f(op)}"/>')
        out.append(f'    <polyline points="{" ".join(pts_r)}" stroke="{slate}" stroke-width="{f(0.7 * sw)}" opacity="{f(op)}"/>')

    # Subtle golden-angle spiral lattice (primes highlighted in gold)
    for n in range(2, 160):
        rad = r * 0.80 * math.sqrt(n / 160.0)
        ang = n * golden_angle - math.pi / 2.0
        px = cx + rad * math.cos(ang)
        py = cy + 0.08 * r + rad * math.sin(ang) * 0.88
        if _is_prime(n):
            out.append(f'    <circle cx="{f(px)}" cy="{f(py)}" r="{f(1.50 * sw)}" fill="{gold}" opacity="0.52"/>')
        else:
            out.append(f'    <circle cx="{f(px)}" cy="{f(py)}" r="{f(0.65 * sw)}" fill="{slate}" opacity="0.30"/>')

    # 2. Geometric parameters for the pointed two-centered arch (proportioned cleanly inside [-0.95r, +0.92r])
    y_spring = cy + r * 0.34
    y_base = cy + r * 0.86
    half_w = r * 0.54
    pier_w = r * 0.155
    r_in = 2.0 * half_w           # equilateral pointed arch intrados radius (1.08*r)
    r_out = r_in + pier_w         # extrados radius (1.235*r)

    # Intrados apex: cos(theta_apex_in) = 0.5 -> theta = pi/3 (60 deg)
    # Extrados apex: cos(theta_apex_out) = half_w / r_out
    theta_in_max = math.acos(half_w / r_in)        # pi / 3
    theta_out_max = math.acos(half_w / r_out)
    apex_in_y = y_spring - r_in * math.sin(theta_in_max)
    apex_out_y = y_spring - r_out * math.sin(theta_out_max)

    # Bounded Euclidean compass construction arcs (sweeping cleanly between plinth and crown)
    def _compass_arc(center_x: float, center_y: float, rad: float, side_sgn: float, deg0: float, deg1: float, steps: int = 48) -> str:
        pts_a: List[str] = []
        for s in range(steps + 1):
            a = math.radians(deg0 + (deg1 - deg0) * s / steps)
            pts_a.append(f"{f(center_x + side_sgn * rad * math.cos(a))},{f(center_y - rad * math.sin(a))}")
        return " ".join(pts_a)

    for side in (-1.0, 1.0):
        fcx = cx - side * half_w
        out.append(f'    <polyline points="{_compass_arc(fcx, y_spring, r_in, side, -22.0, 92.0)}" '
                   f'stroke="{bronze}" stroke-width="{f(0.55 * sw)}" stroke-dasharray="{f(2.5 * sw)},{f(4.5 * sw)}" opacity="0.32"/>')
        out.append(f'    <polyline points="{_compass_arc(fcx, y_spring, r_out, side, -16.0, 86.0)}" '
                   f'stroke="{slate}" stroke-width="{f(0.50 * sw)}" opacity="0.28"/>')
        out.append(f'    <circle cx="{f(cx + side * half_w)}" cy="{f(y_spring)}" r="{f(2.2 * sw)}" fill="{gold}" opacity="0.78"/>')

    # Baseline plinth & springing impost horizon
    out.append(f'    <line x1="{f(cx - half_w - pier_w - r * 0.16)}" y1="{f(y_base)}" '
               f'x2="{f(cx + half_w + pier_w + r * 0.16)}" y2="{f(y_base)}" '
               f'stroke="{gold}" stroke-width="{f(1.1 * sw)}" opacity="0.72"/>')
    out.append(f'    <line x1="{f(cx - half_w - pier_w - r * 0.08)}" y1="{f(y_base + r * 0.055)}" '
               f'x2="{f(cx + half_w + pier_w + r * 0.08)}" y2="{f(y_base + r * 0.055)}" '
               f'stroke="{bronze}" stroke-width="{f(0.65 * sw)}" opacity="0.50"/>')
    out.append(f'    <line x1="{f(cx - half_w - pier_w - r * 0.12)}" y1="{f(y_spring)}" '
               f'x2="{f(cx + half_w + pier_w + r * 0.12)}" y2="{f(y_spring)}" '
               f'stroke="{bronze}" stroke-width="{f(0.65 * sw)}" stroke-dasharray="{f(4.0 * sw)},{f(3.0 * sw)}" opacity="0.48"/>')

    # 3. Twin Dressed Masonry Piers (below springing line)
    n_pier_courses = 5
    course_h = (y_base - y_spring) / n_pier_courses
    for side in (-1.0, 1.0):
        x_in = cx + side * half_w
        x_out = cx + side * (half_w + pier_w)
        x_lo, x_hi = min(x_in, x_out), max(x_in, x_out)
        # Subtle filled stone piers
        out.append(f'    <rect x="{f(x_lo)}" y="{f(y_spring)}" width="{f(x_hi - x_lo)}" height="{f(y_base - y_spring)}" '
                   f'fill="{pal["bg_center"]}" fill-opacity="0.78" stroke="{gold}" stroke-width="{f(1.25 * sw)}" opacity="0.90"/>')
        # Impost capital moulding
        cap_pad = r * 0.028
        out.append(f'    <rect x="{f(x_lo - cap_pad)}" y="{f(y_spring - r * 0.025)}" '
                   f'width="{f((x_hi - x_lo) + 2 * cap_pad)}" height="{f(r * 0.035)}" '
                   f'fill="{pal["bg"]}" stroke="{gold}" stroke-width="{f(1.0 * sw)}" opacity="0.90"/>')
        # Horizontal ashlar joints
        for c in range(1, n_pier_courses):
            yc = y_spring + c * course_h
            out.append(f'    <line x1="{f(x_lo)}" y1="{f(yc)}" x2="{f(x_hi)}" y2="{f(yc)}" '
                       f'stroke="{bronze}" stroke-width="{f(0.75 * sw)}" opacity="0.75"/>')

    # 4. Arch Voussoir Blocks (lower 58%) + Timber Centering Truss (upper 42% up to keystone void)
    keystone_half_ang = 0.095  # open angular void around apex
    n_segments = 11
    solid_segments = 6  # lower courses are dressed masonry voussoirs

    def arch_pt(side: float, rad: float, ang: float) -> Tuple[float, float]:
        # side=-1: left arch, center at cx + half_w, point goes left by -rad*cos(ang)
        # side=+1: right arch, center at cx - half_w, point goes right by +rad*cos(ang)
        fcx = cx - side * half_w
        return (fcx + side * rad * math.cos(ang), y_spring - rad * math.sin(ang))

    ang_end = theta_in_max - keystone_half_ang
    for side in (-1.0, 1.0):
        # Timber centering rib & diagonal scaffolding chords supporting the open upper arch
        truss_r = r_in - r * 0.085
        # Inner wooden centering rib polyline
        rib_pts: List[str] = []
        for s in range(33):
            a = ang_end * s / 32.0
            rx, ry = arch_pt(side, truss_r, a)
            rib_pts.append(f"{f(rx)},{f(ry)}")
        out.append(f'    <polyline points="{" ".join(rib_pts)}" stroke="{bronze}" stroke-width="{f(0.95 * sw)}" opacity="0.65"/>')

        # Radial struts + diagonal bracing along centering frame
        king_post_y = y_spring - r * 0.62
        prev_in = None
        prev_tr = None
        for k in range(n_segments + 1):
            a0 = ang_end * k / n_segments
            p_in = arch_pt(side, r_in, a0)
            p_out = arch_pt(side, r_out, a0)
            p_tr = arch_pt(side, truss_r, a0)

            if k > 0:
                if k <= solid_segments:
                    # Dressed masonry voussoir block polygon
                    poly = f"{f(prev_in[0])},{f(prev_in[1])} {f(prev_out[0])},{f(prev_out[1])} {f(p_out[0])},{f(p_out[1])} {f(p_in[0])},{f(p_in[1])}"
                    fill_op = 0.72 if (k % 2 == 0) else 0.45
                    out.append(f'    <polygon points="{poly}" fill="{pal["bg_center"]}" fill-opacity="{f(fill_op)}" '
                               f'stroke="{gold}" stroke-width="{f(1.25 * sw)}" opacity="0.92"/>')
                else:
                    # Open wireframe / timber centering segments transitioning toward the missing keystone
                    op_fade = 0.85 - 0.08 * (k - solid_segments)
                    out.append(f'    <line x1="{f(prev_in[0])}" y1="{f(prev_in[1])}" x2="{f(p_in[0])}" y2="{f(p_in[1])}" '
                               f'stroke="{gold}" stroke-width="{f(1.05 * sw)}" stroke-dasharray="{f(4.0 * sw)},{f(2.5 * sw)}" opacity="{f(op_fade)}"/>')
                    out.append(f'    <line x1="{f(prev_out[0])}" y1="{f(prev_out[1])}" x2="{f(p_out[0])}" y2="{f(p_out[1])}" '
                               f'stroke="{gold}" stroke-width="{f(0.95 * sw)}" stroke-dasharray="{f(4.0 * sw)},{f(2.5 * sw)}" opacity="{f(op_fade)}"/>')
                    out.append(f'    <line x1="{f(p_in[0])}" y1="{f(p_in[1])}" x2="{f(p_out[0])}" y2="{f(p_out[1])}" '
                               f'stroke="{bronze}" stroke-width="{f(0.75 * sw)}" opacity="0.65"/>')
                    # Diagonal timber truss X-bracing between intrados and centering rib
                    out.append(f'    <line x1="{f(prev_in[0])}" y1="{f(prev_in[1])}" x2="{f(p_tr[0])}" y2="{f(p_tr[1])}" '
                               f'stroke="{bronze}" stroke-width="{f(0.70 * sw)}" opacity="0.62"/>')
                    out.append(f'    <line x1="{f(prev_tr[0])}" y1="{f(prev_tr[1])}" x2="{f(p_in[0])}" y2="{f(p_in[1])}" '
                               f'stroke="{bronze}" stroke-width="{f(0.70 * sw)}" opacity="0.62"/>')
                # Strut from centering rib to central tie-beam / king post
                if k in (3, 6, 9, n_segments):
                    target_y = y_spring if k <= 6 else king_post_y
                    out.append(f'    <line x1="{f(p_tr[0])}" y1="{f(p_tr[1])}" x2="{f(cx)}" y2="{f(target_y)}" '
                               f'stroke="{slate}" stroke-width="{f(0.75 * sw)}" opacity="0.58"/>')
                    out.append(f'    <circle cx="{f(p_tr[0])}" cy="{f(p_tr[1])}" r="{f(1.8 * sw)}" fill="{gold}" opacity="0.80"/>')

            prev_in, prev_out, prev_tr = p_in, p_out, p_tr

    # Central horizontal tie-beam and vertical king-post supporting centering
    out.append(f'    <line x1="{f(cx - half_w + r * 0.08)}" y1="{f(y_spring)}" x2="{f(cx + half_w - r * 0.08)}" y2="{f(y_spring)}" '
               f'stroke="{bronze}" stroke-width="{f(1.0 * sw)}" opacity="0.68"/>')
    out.append(f'    <line x1="{f(cx)}" y1="{f(y_spring)}" x2="{f(cx)}" y2="{f(apex_in_y + r * 0.05)}" '
               f'stroke="{bronze}" stroke-width="{f(0.95 * sw)}" opacity="0.72"/>')
    out.append(f'    <circle cx="{f(cx)}" cy="{f(y_spring)}" r="{f(2.6 * sw)}" fill="{pal["bg"]}" stroke="{gold}" stroke-width="{f(1.0 * sw)}"/>')

    # 5. Illuminated Open Keystone Void & Suspended Unlowered Keystone at Apex
    p_l_in = arch_pt(-1.0, r_in, ang_end)
    p_l_out = arch_pt(-1.0, r_out, ang_end)
    p_r_in = arch_pt(1.0, r_in, ang_end)
    p_r_out = arch_pt(1.0, r_out, ang_end)

    # Subtle glowing halo around the open apex void
    apex_mid_y = 0.5 * (apex_in_y + apex_out_y)
    for hr, hop in ((r * 0.24, 0.14), (r * 0.16, 0.24), (r * 0.09, 0.36)):
        out.append(f'    <circle cx="{f(cx)}" cy="{f(apex_mid_y)}" r="{f(hr)}" '
                   f'stroke="{gold}" stroke-width="{f(0.65 * sw)}" opacity="{f(hop)}"/>')

    # Dashed keystone void contour in place
    void_poly = (f"{f(p_l_in[0])},{f(p_l_in[1])} {f(p_l_out[0])},{f(p_l_out[1])} "
                 f"{f(cx)},{f(apex_out_y)} {f(p_r_out[0])},{f(p_r_out[1])} "
                 f"{f(p_r_in[0])},{f(p_r_in[1])} {f(cx)},{f(apex_in_y)}")
    out.append(f'    <polygon points="{void_poly}" stroke="{gold}" stroke-width="{f(1.0 * sw)}" '
               f'stroke-dasharray="{f(2.5 * sw)},{f(2.5 * sw)}" opacity="0.75"/>')

    # Floating unlowered keystone polygon hovering cleanly above the void
    lift = r * 0.175
    float_poly = (f"{f(p_l_in[0])},{f(p_l_in[1] - lift)} {f(p_l_out[0])},{f(p_l_out[1] - lift)} "
                  f"{f(cx)},{f(apex_out_y - lift)} {f(p_r_out[0])},{f(p_r_out[1] - lift)} "
                  f"{f(p_r_in[0])},{f(p_r_in[1] - lift)} {f(cx)},{f(apex_in_y - lift)}")
    out.append(f'    <polygon points="{float_poly}" fill="{gold}" fill-opacity="0.16" '
               f'stroke="{ivory}" stroke-width="{f(1.45 * sw)}" opacity="0.96"/>')
    # Delicate vertical drop plumb-lines from floating keystone into void
    for lx, ly in (p_l_in, p_r_in):
        out.append(f'    <line x1="{f(lx)}" y1="{f(ly - lift)}" x2="{f(lx)}" y2="{f(ly)}" '
                   f'stroke="{gold}" stroke-width="{f(0.65 * sw)}" stroke-dasharray="{f(2.0 * sw)},{f(3.0 * sw)}" opacity="0.58"/>')
    out.append(f'    <circle cx="{f(cx)}" cy="{f(apex_mid_y - lift)}" r="{f(2.4 * sw)}" fill="{ivory}" opacity="0.95"/>')

    out.append("  </g>")
    return out


# ---------------------------------------------------------------------------
# Engraving 2 (Vol II: Theory Building) -- Twelve-Door Rotunda & Matroid Polytope
# ---------------------------------------------------------------------------

def _rot3(v: Tuple[float, float, float], yaw: float, pitch: float) -> Tuple[float, float, float]:
    x, y, z = v
    cy, sy = math.cos(yaw), math.sin(yaw)
    x1 = x * cy + z * sy
    z1 = -x * sy + z * cy
    cp, sp = math.cos(pitch), math.sin(pitch)
    y2 = y * cp - z1 * sp
    z2 = y * sp + z1 * cp
    return (x1, y2, z2)


def render_vol2_engraving(cx: float, cy: float, r: float, pal: dict) -> List[str]:
    """
    Exact 3D axonometric projection of the hypersimplex Delta_{2,4} (matroid base
    polytope octahedron) nested inside its dual A_3 root cuboctahedron, surrounded
    by a twelve-door architectural rotunda plan and concentric rising-sea contours.
    """
    copper = pal["primary"]
    teal = pal["secondary"]
    slate = pal["tertiary"]
    ivory = pal["ivory"]
    sw = r / 140.0

    out: List[str] = ['  <g id="engraving-vol2-rotunda" fill="none" stroke-linecap="round" stroke-linejoin="round">']

    # 1. Concentric Rising-Sea harmonic contour rings around the outer rotunda
    for ci, (base_rad, amp, freq, phase, op) in enumerate((
        (r * 1.03, r * 0.022, 6, 0.25, 0.22),
        (r * 0.96, r * 0.018, 12, 0.0, 0.28),
        (r * 0.89, r * 0.012, 6, 0.78, 0.34),
    )):
        pts: List[str] = []
        steps = 180
        for s in range(steps):
            th = 2.0 * math.pi * s / steps
            rad = base_rad + amp * math.sin(freq * th + phase)
            pts.append(f"{f(cx + rad * math.cos(th))},{f(cy + rad * math.sin(th))}")
        out.append(f'    <polygon points="{" ".join(pts)}" stroke="{teal}" stroke-width="{f(0.65 * sw)}" opacity="{f(op)}"/>')

    # 2. Twelve-Sided Architectural Rotunda Plan broken by 12 Radial Portal Thresholds
    r_wall_out = r * 0.82
    r_wall_in = r * 0.735
    r_plinth = r * 0.655
    portal_half_ang = 0.075  # crisp doorway opening on each of the 12 azimuths

    out.append(f'    <circle cx="{f(cx)}" cy="{f(cy)}" r="{f(r_plinth)}" stroke="{slate}" stroke-width="{f(0.75 * sw)}" opacity="0.55"/>')

    for k in range(12):
        # Portal sits centered at azimuth a_door = k * pi/6; wall pier spans between portals
        a_door = k * math.pi / 6.0 - math.pi / 2.0
        a_next = (k + 1) * math.pi / 6.0 - math.pi / 2.0
        a1 = a_door + portal_half_ang
        a2 = a_next - portal_half_ang
        # Wall pier trapezoid between a1 and a2
        p1 = (cx + r_wall_in * math.cos(a1), cy + r_wall_in * math.sin(a1))
        p2 = (cx + r_wall_out * math.cos(a1), cy + r_wall_out * math.sin(a1))
        p3 = (cx + r_wall_out * math.cos(a2), cy + r_wall_out * math.sin(a2))
        p4 = (cx + r_wall_in * math.cos(a2), cy + r_wall_in * math.sin(a2))
        poly = f"{f(p1[0])},{f(p1[1])} {f(p2[0])},{f(p2[1])} {f(p3[0])},{f(p3[1])} {f(p4[0])},{f(p4[1])}"
        out.append(f'    <polygon points="{poly}" fill="{pal["bg_center"]}" fill-opacity="0.80" '
                   f'stroke="{teal}" stroke-width="{f(1.05 * sw)}" opacity="0.82"/>')

        # Portal threshold markers & inward cryptomorphic sightline
        dx, dy = math.cos(a_door), math.sin(a_door)
        out.append(f'    <line x1="{f(cx + r_wall_out * 1.04 * dx)}" y1="{f(cy + r_wall_out * 1.04 * dy)}" '
                   f'x2="{f(cx + r * 0.44 * dx)}" y2="{f(cy + r * 0.44 * dy)}" '
                   f'stroke="{copper}" stroke-width="{f(0.55 * sw)}" stroke-dasharray="{f(2.5 * sw)},{f(3.5 * sw)}" opacity="0.40"/>')
        # Small glowing doorway threshold diamond
        tx, ty = cx + 0.5 * (r_wall_in + r_wall_out) * dx, cy + 0.5 * (r_wall_in + r_wall_out) * dy
        out.append(f'    <circle cx="{f(tx)}" cy="{f(ty)}" r="{f(2.1 * sw)}" fill="{copper}" opacity="0.86"/>')

    # 3. Exact 3D Axonometric Polytopes: Cuboctahedron (A_3 root / e_i - e_j) + Nested Delta_{2,4} Octahedron
    yaw = math.radians(28.0)
    pitch = math.radians(23.0)

    # Cuboctahedron vertices: all permutations of (+/-1, +/-1, 0) -- 12 vertices, 24 edges of length sqrt(2)
    cubo_verts: List[Tuple[float, float, float]] = []
    for i in range(3):
        for s1 in (-1.0, 1.0):
            for s2 in (-1.0, 1.0):
                v = [0.0, 0.0, 0.0]
                idx = [j for j in range(3) if j != i]
                v[idx[0]] = s1
                v[idx[1]] = s2
                cubo_verts.append((v[0], v[1], v[2]))

    cubo_edges: List[Tuple[int, int]] = []
    for i in range(len(cubo_verts)):
        for j in range(i + 1, len(cubo_verts)):
            d2 = sum((cubo_verts[i][k] - cubo_verts[j][k]) ** 2 for k in range(3))
            if abs(d2 - 2.0) < 1e-6:
                cubo_edges.append((i, j))

    # Nested Hypersimplex Delta_{2,4} = regular octahedron vertices (+/-1,0,0), (0,+/-1,0), (0,0,+/-1)
    # Scaled by 0.62 inside cuboctahedron (whose radius is sqrt(2) ~ 1.414)
    oct_scale = 0.78
    oct_verts: List[Tuple[float, float, float]] = [
        (oct_scale, 0.0, 0.0), (-oct_scale, 0.0, 0.0),
        (0.0, oct_scale, 0.0), (0.0, -oct_scale, 0.0),
        (0.0, 0.0, oct_scale), (0.0, 0.0, -oct_scale),
    ]
    oct_edges: List[Tuple[int, int]] = []
    for i in range(len(oct_verts)):
        for j in range(i + 1, len(oct_verts)):
            # Connect all non-antipodal pairs
            if i // 2 != j // 2:
                oct_edges.append((i, j))

    proj_scale = r * 0.435

    def project3(v: Tuple[float, float, float]) -> Tuple[float, float, float]:
        rx, ry, rz = _rot3(v, yaw, pitch)
        # Mild perspective depth factor
        persp = 4.8 / (4.8 - rz * 0.65)
        return (cx + rx * proj_scale * persp, cy - ry * proj_scale * persp, rz)

    cubo_p = [project3(v) for v in cubo_verts]
    oct_p = [project3(v) for v in oct_verts]

    # Collect all edges with depth for painter's-algorithm rendering
    draw_edges: List[Tuple[float, str, Tuple[float, float, float], Tuple[float, float, float]]] = []
    for i, j in cubo_edges:
        zm = 0.5 * (cubo_p[i][2] + cubo_p[j][2])
        draw_edges.append((zm, "cubo", cubo_p[i], cubo_p[j]))
    for i, j in oct_edges:
        zm = 0.5 * (oct_p[i][2] + oct_p[j][2])
        draw_edges.append((zm, "oct", oct_p[i], oct_p[j]))
    # Subtle dual spokes linking each octahedron vertex to its 4 nearest cuboctahedron neighbors
    for oi, ov in enumerate(oct_verts):
        for ci, cv in enumerate(cubo_verts):
            # dot product > 0 along the octahedron axis
            dot = sum((ov[k] / oct_scale) * cv[k] for k in range(3))
            if dot > 0.9:
                zm = 0.5 * (oct_p[oi][2] + cubo_p[ci][2]) - 0.5
                draw_edges.append((zm, "spoke", oct_p[oi], cubo_p[ci]))

    draw_edges.sort(key=lambda item: item[0])

    for zm, kind, p1, p2 in draw_edges:
        if kind == "spoke":
            out.append(f'    <line x1="{f(p1[0])}" y1="{f(p1[1])}" x2="{f(p2[0])}" y2="{f(p2[1])}" '
                       f'stroke="{teal}" stroke-width="{f(0.55 * sw)}" stroke-dasharray="{f(2.0 * sw)},{f(3.0 * sw)}" opacity="0.34"/>')
        elif kind == "cubo":
            if zm < 0.0:
                out.append(f'    <line x1="{f(p1[0])}" y1="{f(p1[1])}" x2="{f(p2[0])}" y2="{f(p2[1])}" '
                           f'stroke="{teal}" stroke-width="{f(1.0 * sw)}" opacity="0.46"/>')
            else:
                out.append(f'    <line x1="{f(p1[0])}" y1="{f(p1[1])}" x2="{f(p2[0])}" y2="{f(p2[1])}" '
                           f'stroke="{copper}" stroke-width="{f(1.75 * sw)}" opacity="0.92"/>')
        else:  # inner Delta_{2,4} octahedron
            if zm < 0.0:
                out.append(f'    <line x1="{f(p1[0])}" y1="{f(p1[1])}" x2="{f(p2[0])}" y2="{f(p2[1])}" '
                           f'stroke="{copper}" stroke-width="{f(1.1 * sw)}" opacity="0.52"/>')
            else:
                out.append(f'    <line x1="{f(p1[0])}" y1="{f(p1[1])}" x2="{f(p2[0])}" y2="{f(p2[1])}" '
                           f'stroke="{ivory}" stroke-width="{f(1.85 * sw)}" opacity="0.95"/>')

    # Depth-sorted vertex nodes
    all_nodes: List[Tuple[float, str, Tuple[float, float, float]]] = []
    for p in cubo_p:
        all_nodes.append((p[2], "cubo", p))
    for p in oct_p:
        all_nodes.append((p[2], "oct", p))
    all_nodes.sort(key=lambda item: item[0])

    for z, kind, (px, py, _) in all_nodes:
        if kind == "cubo":
            col = copper if z >= 0.0 else teal
            op = 0.94 if z >= 0.0 else 0.55
            rad = (3.0 if z >= 0.0 else 2.2) * sw
            out.append(f'    <circle cx="{f(px)}" cy="{f(py)}" r="{f(rad)}" fill="{pal["bg"]}" stroke="{col}" stroke-width="{f(1.1 * sw)}" opacity="{f(op)}"/>')
        else:
            rad = (3.4 if z >= 0.0 else 2.4) * sw
            op = 0.98 if z >= 0.0 else 0.62
            out.append(f'    <circle cx="{f(px)}" cy="{f(py)}" r="{f(rad)}" fill="{ivory}" stroke="{copper}" stroke-width="{f(1.1 * sw)}" opacity="{f(op)}"/>')

    out.append("  </g>")
    return out


# ---------------------------------------------------------------------------
# Engraving 3 (Vol III: Intuition) -- 4D Polyhedron, 4 Projections, 5 Office Rings
# ---------------------------------------------------------------------------

def _rot4(v: Tuple[float, float, float, float]) -> Tuple[float, float, float, float]:
    x, y, z, w = v
    # Deterministic 4D rotation across (x,w), (y,z), and (x,z) planes
    a1, a2, a3 = math.radians(31.0), math.radians(24.0), math.radians(19.0)
    c1, s1 = math.cos(a1), math.sin(a1)
    x, w = x * c1 - w * s1, x * s1 + w * c1
    c2, s2 = math.cos(a2), math.sin(a2)
    y, z = y * c2 - z * s2, y * s2 + z * c2
    c3, s3 = math.cos(a3), math.sin(a3)
    x, z = x * c3 - z * s3, x * s3 + z * c3
    return (x, y, z, w)


def render_vol3_engraving(cx: float, cy: float, r: float, pal: dict) -> List[str]:
    """
    Exact 4D-to-3D perspective Schlegel projection of a tesseract + inscribed 16-cell
    core surrounded by five calibrated concentric astrolabe rings (Five Offices) and
    four distinct quadrant shadow-projections (Four Specialist Drafting Tables).
    """
    amber = pal["primary"]
    cyan = pal["secondary"]
    slate = pal["tertiary"]
    ivory = pal["ivory"]
    sw = r / 140.0

    out: List[str] = ['  <g id="engraving-vol3-astrolabe" fill="none" stroke-linecap="round" stroke-linejoin="round">']

    # 1. Five Concentric Calibrated Astrolabe / Compass Rings (The Five Offices)
    ring_specs = (
        (r * 1.00, cyan, 0.85, 0.45, 72),
        (r * 0.89, amber, 0.95, 0.58, 36),
        (r * 0.73, cyan, 0.75, 0.42, 24),
        (r * 0.56, amber, 0.80, 0.50, 16),
        (r * 0.45, ivory, 0.85, 0.45, 12),
    )
    for r_ring, col, width_mul, op, ticks in ring_specs:
        out.append(f'    <circle cx="{f(cx)}" cy="{f(cy)}" r="{f(r_ring)}" '
                   f'stroke="{col}" stroke-width="{f(width_mul * sw)}" opacity="{f(op)}"/>')
        tick_len = 3.2 * sw
        for ti in range(ticks):
            ang = 2.0 * math.pi * ti / ticks
            ca, sa = math.cos(ang), math.sin(ang)
            tl = tick_len * (1.7 if ti % 4 == 0 else 1.0)
            out.append(f'    <line x1="{f(cx + (r_ring - tl) * ca)}" y1="{f(cy + (r_ring - tl) * sa)}" '
                       f'x2="{f(cx + r_ring * ca)}" y2="{f(cy + r_ring * sa)}" '
                       f'stroke="{col}" stroke-width="{f(0.55 * sw)}" opacity="{f(op * 0.9)}"/>')

    # Cardinal crosshair dividers separating the 4 projection quadrants
    for ang_deg in (0, 90, 180, 270):
        ang = math.radians(ang_deg)
        ca, sa = math.cos(ang), math.sin(ang)
        out.append(f'    <line x1="{f(cx + r * 0.45 * ca)}" y1="{f(cy + r * 0.45 * sa)}" '
                   f'x2="{f(cx + r * 1.04 * ca)}" y2="{f(cy + r * 1.04 * sa)}" '
                   f'stroke="{slate}" stroke-width="{f(0.8 * sw)}" opacity="0.65"/>')

    # Radial chalk-cyan projection rays into the 4 quadrants
    for ang_deg in (45, 135, 225, 315):
        for off in (-18, 0, 18):
            ang = math.radians(ang_deg + off)
            ca, sa = math.cos(ang), math.sin(ang)
            out.append(f'    <line x1="{f(cx + r * 0.25 * ca)}" y1="{f(cy + r * 0.25 * sa)}" '
                       f'x2="{f(cx + r * 0.89 * ca)}" y2="{f(cy + r * 0.89 * sa)}" '
                       f'stroke="{cyan}" stroke-width="{f(0.45 * sw)}" stroke-dasharray="{f(2.0 * sw)},{f(4.0 * sw)}" opacity="0.28"/>')

    # 2. Four Distinct Quadrant Shadow Signatures (nested strictly inside [0.578*r, 0.882*r] annulus)
    q_dist = r * 0.730
    q_rad = r * 0.152

    # Quadrant I (Top-Right, -45 deg): Smooth Hyperbolic Geodesic Streamlines (Projection I)
    q1x, q1y = cx + q_dist * math.cos(-math.pi / 4.0), cy + q_dist * math.sin(-math.pi / 4.0)
    out.append(f'    <circle cx="{f(q1x)}" cy="{f(q1y)}" r="{f(q_rad)}" fill="{pal["bg"]}" fill-opacity="0.78" '
               f'stroke="{cyan}" stroke-width="{f(1.0 * sw)}" opacity="0.85"/>')
    for k in range(5):
        t = -0.72 + 0.36 * k
        # Chord endpoints on disk boundary + curved geodesic bowing toward center
        a1 = -math.pi * 0.78 + k * 0.22
        a2 = math.pi * 0.28 - k * 0.16
        x1, y1 = q1x + q_rad * math.cos(a1), q1y + q_rad * math.sin(a1)
        x2, y2 = q1x + q_rad * math.cos(a2), q1y + q_rad * math.sin(a2)
        ctrl_x = q1x + q_rad * 0.32 * t
        ctrl_y = q1y - q_rad * 0.32 * t
        out.append(f'    <path d="M {f(x1)} {f(y1)} Q {f(ctrl_x)} {f(ctrl_y)} {f(x2)} {f(y2)}" '
                   f'stroke="{amber}" stroke-width="{f(0.95 * sw)}" opacity="0.85"/>')

    # Quadrant II (Top-Left, -135 deg): Ultrametric Dyadic Bruhat-Tits Prefix Tree (Projection II)
    q2x, q2y = cx + q_dist * math.cos(-3.0 * math.pi / 4.0), cy + q_dist * math.sin(-3.0 * math.pi / 4.0)
    out.append(f'    <circle cx="{f(q2x)}" cy="{f(q2y)}" r="{f(q_rad)}" fill="{pal["bg"]}" fill-opacity="0.78" '
               f'stroke="{cyan}" stroke-width="{f(1.0 * sw)}" opacity="0.85"/>')

    def draw_tree(x0: float, y0: float, length: float, angle: float, depth: int) -> None:
        if depth == 0:
            out.append(f'    <circle cx="{f(x0)}" cy="{f(y0)}" r="{f(1.25 * sw)}" fill="{ivory}" opacity="0.82"/>')
            return
        x1 = x0 + length * math.cos(angle)
        y1 = y0 + length * math.sin(angle)
        col = amber if depth >= 3 else cyan
        out.append(f'    <line x1="{f(x0)}" y1="{f(y0)}" x2="{f(x1)}" y2="{f(y1)}" '
                   f'stroke="{col}" stroke-width="{f((0.65 + 0.18 * depth) * sw)}" opacity="0.88"/>')
        out.append(f'    <circle cx="{f(x1)}" cy="{f(y1)}" r="{f(1.4 * sw)}" fill="{amber}" opacity="0.88"/>')
        spread = 0.56 - 0.06 * (4 - depth)
        draw_tree(x1, y1, length * 0.66, angle - spread, depth - 1)
        draw_tree(x1, y1, length * 0.66, angle + spread, depth - 1)

    draw_tree(q2x, q2y + q_rad * 0.66, q_rad * 0.50, -math.pi / 2.0, 4)

    # Quadrant III (Bottom-Left, +135 deg): Planar Monoidal String Wires & Commutative Nodes (Projection III)
    q3x, q3y = cx + q_dist * math.cos(3.0 * math.pi / 4.0), cy + q_dist * math.sin(3.0 * math.pi / 4.0)
    out.append(f'    <circle cx="{f(q3x)}" cy="{f(q3y)}" r="{f(q_rad)}" fill="{pal["bg"]}" fill-opacity="0.78" '
               f'stroke="{cyan}" stroke-width="{f(1.0 * sw)}" opacity="0.85"/>')
    # Parallel horizontal string wires + vertical morphism boxes (Joyal-Street interchange symmetry)
    for wy_mul in (-0.42, 0.0, 0.42):
        wy = q3y + q_rad * wy_mul
        half_c = math.sqrt(max(0.0, q_rad * q_rad - (q_rad * wy_mul) ** 2)) * 0.88
        out.append(f'    <line x1="{f(q3x - half_c)}" y1="{f(wy)}" x2="{f(q3x + half_c)}" y2="{f(wy)}" '
                   f'stroke="{cyan}" stroke-width="{f(0.9 * sw)}" opacity="0.86"/>')
    # Braided cubic crossing wire
    out.append(f'    <path d="M {f(q3x - q_rad * 0.55)} {f(q3y - q_rad * 0.42)} '
               f'C {f(q3x - q_rad * 0.15)} {f(q3y - q_rad * 0.42)}, {f(q3x + q_rad * 0.15)} {f(q3y + q_rad * 0.42)}, '
               f'{f(q3x + q_rad * 0.55)} {f(q3y + q_rad * 0.42)}" stroke="{amber}" stroke-width="{f(1.05 * sw)}" opacity="0.90"/>')
    # Two clean rectangular string-diagram morphism capsules
    for bx, by in ((-0.36, -0.42), (0.28, 0.0), (-0.28, 0.42), (0.36, -0.42)):
        rx, ry = q3x + q_rad * bx, q3y + q_rad * by
        bw, bh = q_rad * 0.24, q_rad * 0.18
        out.append(f'    <rect x="{f(rx - bw / 2)}" y="{f(ry - bh / 2)}" width="{f(bw)}" height="{f(bh)}" '
                   f'rx="{f(2.0 * sw)}" fill="{pal["bg_center"]}" stroke="{amber}" stroke-width="{f(1.05 * sw)}" opacity="0.94"/>')

    # Quadrant IV (Bottom-Right, +45 deg): Adversarial Spiky High-D Starfish & Gersgorin Disks (Projection IV)
    q4x, q4y = cx + q_dist * math.cos(math.pi / 4.0), cy + q_dist * math.sin(math.pi / 4.0)
    out.append(f'    <circle cx="{f(q4x)}" cy="{f(q4y)}" r="{f(q_rad)}" fill="{pal["bg"]}" fill-opacity="0.78" '
               f'stroke="{cyan}" stroke-width="{f(1.0 * sw)}" opacity="0.85"/>')
    # Three nested eccentric Gersgorin radar disks
    for dx, dy, dr in ((-0.26, -0.18, 0.34), (0.24, -0.22, 0.26), (0.14, 0.28, 0.32)):
        out.append(f'    <circle cx="{f(q4x + q_rad * dx)}" cy="{f(q4y + q_rad * dy)}" r="{f(q_rad * dr)}" '
                   f'stroke="{cyan}" stroke-width="{f(0.8 * sw)}" stroke-dasharray="{f(2.0 * sw)},{f(2.0 * sw)}" opacity="0.72"/>')
    # Concave 8-tentacle high-dimensional spiky starfish polygon
    star_pts: List[str] = []
    n_spikes = 8
    for i in range(2 * n_spikes):
        ang = math.pi * i / n_spikes - math.pi / 8.0
        rad_s = q_rad * (0.82 if i % 2 == 0 else 0.26)
        star_pts.append(f"{f(q4x + rad_s * math.cos(ang))},{f(q4y + rad_s * math.sin(ang))}")
    out.append(f'    <polygon points="{" ".join(star_pts)}" fill="{amber}" fill-opacity="0.14" '
               f'stroke="{amber}" stroke-width="{f(1.15 * sw)}" opacity="0.95"/>')

    # 3. Central 4D-to-3D Perspective Schlegel Projection of Tesseract + Dual 16-Cell Core
    # 16 tesseract vertices (+/-1, +/-1, +/-1, +/-1)
    tess_verts: List[Tuple[float, float, float, float]] = [
        (sx, sy, sz, sw4)
        for sx in (-1.0, 1.0)
        for sy in (-1.0, 1.0)
        for sz in (-1.0, 1.0)
        for sw4 in (-1.0, 1.0)
    ]
    tess_edges: List[Tuple[int, int]] = []
    for i in range(16):
        for j in range(i + 1, 16):
            diffs = sum(1 for k in range(4) if tess_verts[i][k] != tess_verts[j][k])
            if diffs == 1:
                tess_edges.append((i, j))

    # 8 dual 16-cell core vertices along the 4 coordinate axes (radius 1.15)
    core_r = 1.12
    core_verts: List[Tuple[float, float, float, float]] = []
    for axis in range(4):
        for sgn in (-core_r, core_r):
            v = [0.0, 0.0, 0.0, 0.0]
            v[axis] = sgn
            core_verts.append((v[0], v[1], v[2], v[3]))
    core_edges: List[Tuple[int, int]] = [
        (i, j) for i in range(8) for j in range(i + 1, 8) if i // 2 != j // 2
    ]

    def _raw_project4(v4: Tuple[float, float, float, float]) -> Tuple[float, float, float]:
        rx, ry, rz, rw = _rot4(v4)
        # 4D -> 3D stereographic perspective
        p4 = 3.25 / (3.25 - rw)
        x3, y3, z3 = rx * p4, ry * p4, rz * p4
        # 3D -> 2D mild perspective
        p3 = 5.0 / (5.0 - z3 * 0.55)
        return (x3 * p3, -y3 * p3, z3 + 0.6 * rw)

    raw_tess = [_raw_project4(v) for v in tess_verts]
    raw_core = [_raw_project4(v) for v in core_verts]
    # Uniformly normalize so the outermost 4D vertex sits strictly at 0.415*r (inside ring 5 at 0.45*r)
    max_raw_rad = max(math.hypot(x, y) for x, y, _ in (raw_tess + raw_core))
    hub_scale = (r * 0.415) / max_raw_rad

    tess_p = [(cx + x * hub_scale, cy + y * hub_scale, d) for x, y, d in raw_tess]
    core_p = [(cx + x * hub_scale, cy + y * hub_scale, d) for x, y, d in raw_core]

    # Subtle dark medallion behind central 4D invariant for sharp figure-ground separation
    out.append(f'    <circle cx="{f(cx)}" cy="{f(cy)}" r="{f(r * 0.44)}" fill="{pal["bg"]}" fill-opacity="0.76"/>')

    edges4: List[Tuple[float, str, Tuple[float, float, float], Tuple[float, float, float]]] = []
    for i, j in tess_edges:
        edges4.append((0.5 * (tess_p[i][2] + tess_p[j][2]), "tess", tess_p[i], tess_p[j]))
    for i, j in core_edges:
        edges4.append((0.5 * (core_p[i][2] + core_p[j][2]) + 0.35, "core", core_p[i], core_p[j]))
    edges4.sort(key=lambda item: item[0])

    for depth, kind, p1, p2 in edges4:
        if kind == "tess":
            if depth < 0.0:
                out.append(f'    <line x1="{f(p1[0])}" y1="{f(p1[1])}" x2="{f(p2[0])}" y2="{f(p2[1])}" '
                           f'stroke="{cyan}" stroke-width="{f(0.95 * sw)}" opacity="0.50"/>')
            else:
                out.append(f'    <line x1="{f(p1[0])}" y1="{f(p1[1])}" x2="{f(p2[0])}" y2="{f(p2[1])}" '
                           f'stroke="{amber}" stroke-width="{f(1.55 * sw)}" opacity="0.92"/>')
        else:
            if depth < 0.35:
                out.append(f'    <line x1="{f(p1[0])}" y1="{f(p1[1])}" x2="{f(p2[0])}" y2="{f(p2[1])}" '
                           f'stroke="{cyan}" stroke-width="{f(0.75 * sw)}" opacity="0.45"/>')
            else:
                out.append(f'    <line x1="{f(p1[0])}" y1="{f(p1[1])}" x2="{f(p2[0])}" y2="{f(p2[1])}" '
                           f'stroke="{ivory}" stroke-width="{f(1.25 * sw)}" opacity="0.88"/>')

    # Hub vertex nodes
    for px, py, depth in sorted(tess_p, key=lambda p: p[2]):
        col = amber if depth >= 0.0 else cyan
        rad = (2.4 if depth >= 0.0 else 1.7) * sw
        op = 0.96 if depth >= 0.0 else 0.58
        out.append(f'    <circle cx="{f(px)}" cy="{f(py)}" r="{f(rad)}" fill="{pal["bg"]}" stroke="{col}" stroke-width="{f(1.0 * sw)}" opacity="{f(op)}"/>')
    for px, py, depth in sorted(core_p, key=lambda p: p[2]):
        rad = (2.6 if depth >= 0.0 else 1.8) * sw
        out.append(f'    <circle cx="{f(px)}" cy="{f(py)}" r="{f(rad)}" fill="{ivory}" opacity="{f(0.95 if depth >= 0.0 else 0.58)}"/>')

    out.append("  </g>")
    return out


ENGRAVERS = {
    "vol1": render_vol1_engraving,
    "vol2": render_vol2_engraving,
    "vol3": render_vol3_engraving,
}


# ---------------------------------------------------------------------------
# SVG Page Builders (Royal Octavo + 1400x1400 Square)
# ---------------------------------------------------------------------------

def _corner_marks(x0: float, y0: float, x1: float, y1: float, d: float, col: str, sw: float) -> List[str]:
    out: List[str] = []
    for cx, sx in ((x0, 1.0), (x1, -1.0)):
        for cy, sy in ((y0, 1.0), (y1, -1.0)):
            # Crisp architectural corner diamond + tick
            mx, my = cx + sx * d * 0.55, cy + sy * d * 0.55
            r = d * 0.28
            poly = f"{f(mx)},{f(my - r)} {f(mx + r)},{f(my)} {f(mx)},{f(my + r)} {f(mx - r)},{f(my)}"
            out.append(f'    <polygon points="{poly}" fill="{col}" opacity="0.72"/>')
    return out


def build_octavo_svg(vol_key: str) -> str:
    v = VOLUMES[vol_key]
    W, H = OCTAVO_W, OCTAVO_H
    cx = W / 2.0
    eng_cy = 382.0
    eng_r = 142.0

    overline = xml_esc("PHILOSOPHY OF MATHEMATICS  \u00b7  " + v["roman"])
    lines: List[str] = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{f(W)}pt" height="{f(H)}pt" viewBox="0 0 {f(W)} {f(H)}">',
        "  <defs>",
        f'    <radialGradient id="bg-glow-{vol_key}" cx="50%" cy="57%" r="58%">',
        f'      <stop offset="0%" stop-color="{v["bg_center"]}"/>',
        f'      <stop offset="100%" stop-color="{v["bg"]}"/>',
        "    </radialGradient>",
        "  </defs>",
        # Full-bleed background extending 4pt past trim on all four sides
        f'  <rect x="-4.000" y="-4.000" width="{f(W + 8.0)}" height="{f(H + 8.0)}" fill="url(#bg-glow-{vol_key})"/>',
        # Refined double architectural border
        '  <g id="architectural-frame" fill="none">',
        f'    <rect x="20.000" y="20.000" width="{f(W - 40.0)}" height="{f(H - 40.0)}" '
        f'stroke="{v["primary"]}" stroke-width="0.650" opacity="0.35"/>',
        f'    <rect x="25.000" y="25.000" width="{f(W - 50.0)}" height="{f(H - 50.0)}" '
        f'stroke="{v["primary"]}" stroke-width="0.950" opacity="0.65"/>',
        *_corner_marks(25.0, 25.0, W - 25.0, H - 25.0, 8.5, v["primary"], 0.8),
        "  </g>",
        # Series overline
        '  <g id="typography" text-anchor="middle">',
        f'    <text x="{f(cx)}" y="62.000" font-family="{FONT_FAMILY}" font-size="8.600" '
        f'letter-spacing="2.400" fill="{v["primary"]}">{overline}</text>',
        f'    <line x1="{f(cx - 58.0)}" y1="73.500" x2="{f(cx + 58.0)}" y2="73.500" '
        f'stroke="{v["primary"]}" stroke-width="0.650" opacity="0.55"/>',
        # Main display title
        f'    <text x="{f(cx)}" y="124.000" font-family="{FONT_FAMILY}" font-weight="bold" '
        f'font-size="{f(v["octavo_title_size"])}" letter-spacing="{f(v["octavo_title_ls"])}" '
        f'fill="{v["ivory"]}">{xml_esc(v["title"])}</text>',
    ]

    # Subtitle (1 or 2 balanced italic lines)
    sub_lines = v["subtitle_lines"]
    if len(sub_lines) == 1:
        lines.append(
            f'    <text x="{f(cx)}" y="160.000" font-family="{FONT_FAMILY}" font-style="italic" '
            f'font-size="15.000" letter-spacing="0.400" fill="{v["ivory"]}" opacity="0.90">{xml_esc(sub_lines[0])}</text>'
        )
    else:
        lines.append(
            f'    <text x="{f(cx)}" y="154.000" font-family="{FONT_FAMILY}" font-style="italic" '
            f'font-size="14.200" letter-spacing="0.300" fill="{v["ivory"]}" opacity="0.90">{xml_esc(sub_lines[0])}</text>'
        )
        lines.append(
            f'    <text x="{f(cx)}" y="174.500" font-family="{FONT_FAMILY}" font-style="italic" '
            f'font-size="14.200" letter-spacing="0.300" fill="{v["ivory"]}" opacity="0.90">{xml_esc(sub_lines[1])}</text>'
        )

    # Subtle top ornament above engraving zone
    lines.extend([
        f'    <line x1="{f(cx - 44.0)}" y1="196.000" x2="{f(cx - 7.0)}" y2="196.000" stroke="{v["primary"]}" stroke-width="0.600" opacity="0.45"/>',
        f'    <polygon points="{f(cx)},193.200 {f(cx + 2.8)},196.000 {f(cx)},198.800 {f(cx - 2.8)},196.000" fill="{v["primary"]}" opacity="0.65"/>',
        f'    <line x1="{f(cx + 7.0)}" y1="196.000" x2="{f(cx + 44.0)}" y2="196.000" stroke="{v["primary"]}" stroke-width="0.600" opacity="0.45"/>',
        "  </g>",
    ])

    # Central mathematical engraving
    lines.extend(ENGRAVERS[vol_key](cx, eng_cy, eng_r, v))

    # Author footer
    lines.extend([
        '  <g id="author-footer" text-anchor="middle">',
        f'    <line x1="{f(cx - 34.0)}" y1="578.000" x2="{f(cx + 34.0)}" y2="578.000" stroke="{v["primary"]}" stroke-width="0.600" opacity="0.45"/>',
        f'    <text x="{f(cx)}" y="605.000" font-family="{FONT_FAMILY}" font-size="11.200" '
        f'letter-spacing="3.200" fill="{v["ivory"]}">{xml_esc(v["author"])}</text>',
        "  </g>",
        "</svg>",
    ])
    return "\n".join(lines) + "\n"


def build_square_svg(vol_key: str) -> str:
    v = VOLUMES[vol_key]
    S = SQUARE_S
    cx = S / 2.0
    eng_cy = 830.0
    eng_r = 318.0

    overline = xml_esc("PHILOSOPHY OF MATHEMATICS  \u00b7  " + v["roman"])
    lines: List[str] = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{f(S)}px" height="{f(S)}px" viewBox="0 0 {f(S)} {f(S)}">',
        "  <defs>",
        f'    <radialGradient id="bg-glow-sq-{vol_key}" cx="50%" cy="60%" r="58%">',
        f'      <stop offset="0%" stop-color="{v["bg_center"]}"/>',
        f'      <stop offset="100%" stop-color="{v["bg"]}"/>',
        "    </radialGradient>",
        "  </defs>",
        f'  <rect x="-8.000" y="-8.000" width="{f(S + 16.0)}" height="{f(S + 16.0)}" fill="url(#bg-glow-sq-{vol_key})"/>',
        '  <g id="architectural-frame" fill="none">',
        f'    <rect x="44.000" y="44.000" width="{f(S - 88.0)}" height="{f(S - 88.0)}" '
        f'stroke="{v["primary"]}" stroke-width="2.000" opacity="0.35"/>',
        f'    <rect x="58.000" y="58.000" width="{f(S - 116.0)}" height="{f(S - 116.0)}" '
        f'stroke="{v["primary"]}" stroke-width="2.800" opacity="0.65"/>',
        *_corner_marks(58.0, 58.0, S - 58.0, S - 58.0, 24.0, v["primary"], 2.2),
        "  </g>",
        '  <g id="typography" text-anchor="middle">',
        f'    <text x="{f(cx)}" y="150.000" font-family="{FONT_FAMILY}" font-size="27.000" '
        f'letter-spacing="6.500" fill="{v["primary"]}">{overline}</text>',
        f'    <line x1="{f(cx - 175.0)}" y1="180.000" x2="{f(cx + 175.0)}" y2="180.000" '
        f'stroke="{v["primary"]}" stroke-width="2.000" opacity="0.55"/>',
        f'    <text x="{f(cx)}" y="294.000" font-family="{FONT_FAMILY}" font-weight="bold" '
        f'font-size="{f(v["square_title_size"])}" letter-spacing="{f(v["square_title_ls"])}" '
        f'fill="{v["ivory"]}">{xml_esc(v["title"])}</text>',
    ]

    sub_lines = v["subtitle_lines"]
    if len(sub_lines) == 1:
        lines.append(
            f'    <text x="{f(cx)}" y="380.000" font-family="{FONT_FAMILY}" font-style="italic" '
            f'font-size="48.000" letter-spacing="1.200" fill="{v["ivory"]}" opacity="0.92">{xml_esc(sub_lines[0])}</text>'
        )
    else:
        lines.append(
            f'    <text x="{f(cx)}" y="366.000" font-family="{FONT_FAMILY}" font-style="italic" '
            f'font-size="42.000" letter-spacing="0.800" fill="{v["ivory"]}" opacity="0.92">{xml_esc(sub_lines[0])}</text>'
        )
        lines.append(
            f'    <text x="{f(cx)}" y="422.000" font-family="{FONT_FAMILY}" font-style="italic" '
            f'font-size="42.000" letter-spacing="0.800" fill="{v["ivory"]}" opacity="0.92">{xml_esc(sub_lines[1])}</text>'
        )

    lines.extend([
        f'    <line x1="{f(cx - 125.0)}" y1="466.000" x2="{f(cx - 20.0)}" y2="466.000" stroke="{v["primary"]}" stroke-width="1.800" opacity="0.45"/>',
        f'    <polygon points="{f(cx)},458.000 {f(cx + 8.0)},466.000 {f(cx)},474.000 {f(cx - 8.0)},466.000" fill="{v["primary"]}" opacity="0.65"/>',
        f'    <line x1="{f(cx + 20.0)}" y1="466.000" x2="{f(cx + 125.0)}" y2="466.000" stroke="{v["primary"]}" stroke-width="1.800" opacity="0.45"/>',
        "  </g>",
    ])

    lines.extend(ENGRAVERS[vol_key](cx, eng_cy, eng_r, v))

    lines.extend([
        '  <g id="author-footer" text-anchor="middle">',
        f'    <line x1="{f(cx - 110.0)}" y1="1206.000" x2="{f(cx + 110.0)}" y2="1206.000" stroke="{v["primary"]}" stroke-width="1.800" opacity="0.45"/>',
        f'    <text x="{f(cx)}" y="1282.000" font-family="{FONT_FAMILY}" font-size="38.000" '
        f'letter-spacing="10.000" fill="{v["ivory"]}">{xml_esc(v["author"])}</text>',
        "  </g>",
        "</svg>",
    ])
    return "\n".join(lines) + "\n"


# ---------------------------------------------------------------------------
# Renderer Dispatch (rsvg-convert or inkscape)
# ---------------------------------------------------------------------------

def _inkscape_env() -> dict:
    env = os.environ.copy()
    home = env.get("HOME", "")
    if not home or not os.access(home, os.W_OK):
        fallback = "/tmp/pom-inkscape-home"
        os.makedirs(fallback, exist_ok=True)
        env["HOME"] = fallback
        env["XDG_CONFIG_HOME"] = os.path.join(fallback, ".config")
        env["XDG_CACHE_HOME"] = os.path.join(fallback, ".cache")
    return env


def render_svg_to_pdf(svg_path: Path, pdf_path: Path) -> None:
    rsvg = shutil.which("rsvg-convert")
    inkscape = shutil.which("inkscape")
    if rsvg:
        subprocess.run(
            [rsvg, "-f", "pdf", "-o", str(pdf_path), str(svg_path)],
            check=True,
        )
    elif inkscape:
        subprocess.run(
            [inkscape, str(svg_path), "--export-type=pdf", f"--export-filename={pdf_path}"],
            check=True,
            env=_inkscape_env(),
            stdout=subprocess.DEVNULL,
            stderr=subprocess.PIPE,
        )
    else:
        raise RuntimeError("Neither rsvg-convert nor inkscape found on PATH.")


def render_svg_to_png(svg_path: Path, png_path: Path, width: int = 1400, height: int = 1400) -> None:
    rsvg = shutil.which("rsvg-convert")
    inkscape = shutil.which("inkscape")
    if rsvg:
        subprocess.run(
            [rsvg, "-w", str(width), "-h", str(height), "-o", str(png_path), str(svg_path)],
            check=True,
        )
    elif inkscape:
        subprocess.run(
            [
                inkscape,
                str(svg_path),
                "--export-type=png",
                "--export-png-color-mode=RGB_8",
                f"--export-width={width}",
                f"--export-height={height}",
                f"--export-filename={png_path}",
            ],
            check=True,
            env=_inkscape_env(),
            stdout=subprocess.DEVNULL,
            stderr=subprocess.PIPE,
        )
    else:
        raise RuntimeError("Neither rsvg-convert nor inkscape found on PATH.")


def build_emblem_svg(vol_key: str) -> str:
    """Return an inline responsive mathematical SVG emblem with zero text labels."""
    pal = VOLUMES[vol_key]
    body = "\n".join(ENGRAVERS[vol_key](160.0, 160.0, 142.0, pal))
    return (
        f'<svg class="emblem-svg emblem-{vol_key}" xmlns="http://www.w3.org/2000/svg" '
        f'viewBox="0 0 320 320" aria-hidden="true" focusable="false">\n'
        f"{body}\n"
        f"</svg>"
    )


def build_favicon_svg() -> str:
    """Return a deterministic 64x64 obsidian-and-gold compass/keystone diamond favicon."""
    return "\n".join([
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<svg xmlns="http://www.w3.org/2000/svg" width="64" height="64" viewBox="0 0 64 64">',
        '  <rect width="64" height="64" rx="10" fill="#0E1117"/>',
        '  <rect x="4.500" y="4.500" width="55.000" height="55.000" rx="7" fill="none" stroke="#D4A853" stroke-width="1.200" opacity="0.55"/>',
        '  <polygon points="32.000,11.000 50.000,32.000 32.000,53.000 14.000,32.000" fill="none" stroke="#D4A853" stroke-width="2.000"/>',
        '  <polygon points="32.000,19.000 42.000,32.000 32.000,45.000 22.000,32.000" fill="#D4A853" fill-opacity="0.18" stroke="#F4EFE6" stroke-width="1.400"/>',
        '  <circle cx="32.000" cy="32.000" r="3.200" fill="#F4EFE6"/>',
        "</svg>",
        "",
    ])


def _extract_svg_inner(svg_doc: str) -> str:
    """Extract inner children of an <svg ...>...</svg> string for safe nesting."""
    start = svg_doc.find(">", svg_doc.find("<svg"))
    end = svg_doc.rfind("</svg>")
    if start < 0 or end < 0 or end <= start:
        raise ValueError("Invalid SVG document structure.")
    return svg_doc[start + 1 : end].strip()


def build_og_card_svg() -> str:
    """Build deterministic 1200x630 OpenGraph gallery triptych card SVG."""
    W, H = 1200.0, 630.0
    overline = xml_esc("PHILOSOPHY OF MATHEMATICS  \u00b7  VOLUMES I\u2013III")
    footer = xml_esc("OPEN-ACCESS MONOGRAPHS & CHAPTERED AUDIOBOOKS  \u00b7  JAMES F. WALTERS")

    placements = (
        ("vol1", 152.0, 118.0, 256.0, 384.0, "#D4A853"),
        ("vol2", 472.0, 100.0, 256.0, 384.0, "#C97A53"),
        ("vol3", 792.0, 118.0, 256.0, 384.0, "#DF9A43"),
    )

    lines: List[str] = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{f(W)}px" height="{f(H)}px" viewBox="0 0 {f(W)} {f(H)}">',
        "  <defs>",
        '    <radialGradient id="og-glow-l" cx="23%" cy="52%" r="32%">',
        '      <stop offset="0%" stop-color="#D4A853" stop-opacity="0.16"/>',
        '      <stop offset="100%" stop-color="#090C11" stop-opacity="0"/>',
        "    </radialGradient>",
        '    <radialGradient id="og-glow-c" cx="50%" cy="48%" r="34%">',
        '      <stop offset="0%" stop-color="#568896" stop-opacity="0.22"/>',
        '      <stop offset="100%" stop-color="#090C11" stop-opacity="0"/>',
        "    </radialGradient>",
        '    <radialGradient id="og-glow-r" cx="77%" cy="52%" r="32%">',
        '      <stop offset="0%" stop-color="#6BA3BE" stop-opacity="0.19"/>',
        '      <stop offset="100%" stop-color="#090C11" stop-opacity="0"/>',
        "    </radialGradient>",
        '    <filter id="cover-shadow" x="-16%" y="-12%" width="132%" height="132%">',
        '      <feDropShadow dx="0" dy="14" stdDeviation="16" flood-color="#000000" flood-opacity="0.72"/>',
        "    </filter>",
        "  </defs>",
        # Obsidian gallery stone background + radial ambient fields
        f'  <rect x="-4.000" y="-4.000" width="{f(W + 8.0)}" height="{f(H + 8.0)}" fill="#090C11"/>',
        f'  <rect x="0.000" y="0.000" width="{f(W)}" height="{f(H)}" fill="url(#og-glow-l)"/>',
        f'  <rect x="0.000" y="0.000" width="{f(W)}" height="{f(H)}" fill="url(#og-glow-c)"/>',
        f'  <rect x="0.000" y="0.000" width="{f(W)}" height="{f(H)}" fill="url(#og-glow-r)"/>',
        # Double architectural gallery frame
        '  <g id="og-frame" fill="none">',
        f'    <rect x="16.000" y="16.000" width="{f(W - 32.0)}" height="{f(H - 32.0)}" stroke="#D4A853" stroke-width="0.800" opacity="0.28"/>',
        f'    <rect x="22.000" y="22.000" width="{f(W - 44.0)}" height="{f(H - 44.0)}" stroke="#D4A853" stroke-width="1.000" opacity="0.48"/>',
        *_corner_marks(22.0, 22.0, W - 22.0, H - 22.0, 10.0, "#D4A853", 0.9),
        "  </g>",
        # Top header
        '  <g id="og-header" text-anchor="middle">',
        f'    <text x="600.000" y="57.000" font-family="{FONT_FAMILY}" font-size="17.500" '
        f'letter-spacing="5.000" fill="#D4A853">{overline}</text>',
        '    <line x1="470.000" y1="71.000" x2="730.000" y2="71.000" stroke="#D4A853" stroke-width="0.800" opacity="0.40"/>',
        "  </g>",
    ]

    for vk, px, py, pw, ph, rim in placements:
        inner = _extract_svg_inner(build_octavo_svg(vk))
        lines.extend([
            f'  <g id="og-cover-{vk}">',
            f'    <rect x="{f(px)}" y="{f(py)}" width="{f(pw)}" height="{f(ph)}" rx="2.000" fill="#000000" filter="url(#cover-shadow)"/>',
            f'    <svg x="{f(px)}" y="{f(py)}" width="{f(pw)}" height="{f(ph)}" viewBox="0 0 {f(OCTAVO_W)} {f(OCTAVO_H)}" overflow="hidden">',
            inner,
            "    </svg>",
            f'    <rect x="{f(px)}" y="{f(py)}" width="{f(pw)}" height="{f(ph)}" fill="none" stroke="{rim}" stroke-width="1.100" opacity="0.52"/>',
            "  </g>",
        ])

    # Bottom footer whisper
    lines.extend([
        '  <g id="og-footer" text-anchor="middle">',
        '    <line x1="360.000" y1="544.000" x2="840.000" y2="544.000" stroke="#D4A853" stroke-width="0.750" opacity="0.34"/>',
        f'    <text x="600.000" y="576.000" font-family="{FONT_FAMILY}" font-size="14.500" '
        f'letter-spacing="3.400" fill="#F4EFE6" opacity="0.88">{footer}</text>',
        "  </g>",
        "</svg>",
        "",
    ])
    return "\n".join(lines)


def generate_og_card(out_dir: Path) -> Path:
    out_dir.mkdir(parents=True, exist_ok=True)
    svg_path = out_dir / "og_card.svg"
    png_path = out_dir / "og-card.png"
    svg_path.write_text(build_og_card_svg(), encoding="utf-8")
    render_svg_to_png(svg_path, png_path, width=1200, height=630)
    return png_path


def generate_volume_covers(vol_key: str, out_dir: Path) -> dict:
    out_dir.mkdir(parents=True, exist_ok=True)
    oct_svg = out_dir / f"{vol_key}_cover_octavo.svg"
    oct_pdf = out_dir / f"{vol_key}_cover_octavo.pdf"
    sq_svg = out_dir / f"{vol_key}_cover_square.svg"
    sq_png = out_dir / f"{vol_key}_cover_1400.png"

    oct_svg.write_text(build_octavo_svg(vol_key), encoding="utf-8")
    sq_svg.write_text(build_square_svg(vol_key), encoding="utf-8")

    render_svg_to_pdf(oct_svg, oct_pdf)
    render_svg_to_png(sq_svg, sq_png, 1400, 1400)

    return {
        "volume": vol_key,
        "octavo_svg": str(oct_svg),
        "octavo_pdf": str(oct_pdf),
        "square_svg": str(sq_svg),
        "square_png": str(sq_png),
    }


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Generate deterministic mathematical SVG/PDF/PNG covers for the Philosophy of Mathematics Tetralogy."
    )
    parser.add_argument(
        "--out-dir",
        default="/tmp/pom-covers",
        help="Output directory for SVG, Octavo PDF, and 1400x1400 PNG covers (default: /tmp/pom-covers)",
    )
    parser.add_argument(
        "--volume",
        choices=("all", "vol1", "vol2", "vol3", "og"),
        default="all",
        help="Volume to generate (default: all)",
    )
    parser.add_argument(
        "--og-card",
        action="store_true",
        help="Also generate the 1200x630 OpenGraph triptych card (og-card.png)",
    )
    args = parser.parse_args(argv)

    out_dir = Path(args.out_dir)
    if args.volume == "og":
        og = generate_og_card(out_dir)
        print(f"[og] generated {og} ({og.stat().st_size:,} B)", flush=True)
        return 0

    targets = ("vol1", "vol2", "vol3") if args.volume == "all" else (args.volume,)
    for vk in targets:
        res = generate_volume_covers(vk, out_dir)
        pdf_sz = Path(res["octavo_pdf"]).stat().st_size
        png_sz = Path(res["square_png"]).stat().st_size
        print(
            f"[{vk}] generated {res['octavo_pdf']} ({pdf_sz:,} B) + {res['square_png']} ({png_sz:,} B)",
            flush=True,
        )
    if args.og_card:
        og = generate_og_card(out_dir)
        print(f"[og] generated {og} ({og.stat().st_size:,} B)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
