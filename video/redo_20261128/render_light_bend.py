#!/usr/bin/env python3
"""Light bend from node congestion — Space-Ledger explainer.

Storyboard / still mode (default):
  python3 render_light_bend.py --stills

Full video (NOT run unless Edmond says yes to the board):
  python3 render_light_bend.py --video

Style: dark 2D, square sharp-corner nodes with 8-neighbour cyan links
(same look as /workspace/sl3/render_squares.py). Grid NEVER deforms.
Corner label: "Illustration of a proposed model."
Text >= 28 pt. No function names. No graphs except tally bars.
Values from weak-bend retest v2 (/workspace/gpu/weakbend2/) and the white paper.
v2 storyboard: ~2x nodes per axis (smaller squares); 50% mass circle on busy frames.
"""
from __future__ import annotations
import argparse, os, subprocess, textwrap
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import Rectangle
from matplotlib.backends.backend_pdf import PdfPages

OUT = "/workspace/ledger_redo/drafts/E8/out_v2"
BG = "#0b1020"
C1 = "#4cc9f0"   # cyan links / quiet nodes
C2 = "#f72585"   # accent
C3 = "#ffd166"   # gold / ray
W  = "#e8ecf5"
MUTED = "#aab"

# Heat map: cool quiet -> hot busy (Edmond asked for colours on the congested area)
HEAT = LinearSegmentedColormap.from_list(
    "busy",
    ["#1b3a4b", "#4cc9f0", "#ffd166", "#f77f00", "#d62828"],
)

# --- Real values (do not invent) ---
# Weak-bend retest v2 (Sparky GPU), SUMMARY.md / res2.json:
# L=160, non-periodic 1/r load with cos² taper (RC=48), peak 0.05 (~5% slowdown).
# Probe: massive MP=0.5. Momentum bend angles (rad), all toward the source:
WB2_B = [8, 12, 16, 24, 32]
WB2_ANG = [0.0240, 0.0275, 0.0264, 0.0193, 0.0117]  # |ang_k|; signs were all negative = attractive
WB2_FIT = "b^-0.86 for b>=12"  # from SUMMARY; expected ~1/b
# Paper (space-ledger-v2.md Sec. 6.12): deflection 4GM/(c²b) falls as 1/b;
# solar limb 1.751 arcsec. Rigid BCC grid; busier nodes = slower ticks, not bent geometry.

FPS = 30
# Target total ~80 s (within 60–90 s)
SCENES = [
    # (id, title, caption, duration_s)
    (1, "Light bend from node congestion",
     "Busy nodes slow the ticks. The grid stays rigid.",
     8),
    (2, "Quiet grid",
     "Cool colours. A light ray travels straight.",
     12),
    (3, "Tapered load",
     "A busy lump: cool quiet → hot busy. Nodes stay fixed on the grid.",
     12),
    (4, "Ray near the jam",
     "Ticks slow near the jam. The path leans toward the hot region.",  # added line drawn separately in chrome
     14),
    (5, "Geometry unchanged",
     "Straight geometry stays put. Only the delay map looks curved.",
     12),
    (6, "Bend vs impact parameter b",
     "Tally bars from the weak-bend retest. Closer in → larger bend (~1/b).",
     12),
    (7, "Closing",
     "Curvature is how the delay pattern reads from inside.",
     10),
]
assert abs(sum(s[3] for s in SCENES) - 80) < 1


def ky_fix(xlim=(0, 10), ylim=(0, 6), ax_w=0.9, ax_h=0.66):
    """Match render_squares.py: make data squares appear square on 1920x1080."""
    return (ax_w * 1920 / (xlim[1] - xlim[0])) / (ax_h * 1080 / (ylim[1] - ylim[0]))


def draw_chrome(fig, title, caption, show_title=True, extra=None, schematic_grid=True):
    # Watermark on its own top row (smaller) so it no longer sits under the title.
    fig.text(0.015, 0.988, "Illustration of a proposed model.",
             color=MUTED, fontsize=16, va="top")
    if show_title and title:
        fig.text(0.5, 0.888, title, ha="center", color=W, fontsize=36, weight="bold")
    if caption:
        # With extra (the half-bend note), caption sits lower and a little smaller
        # so the two boxes stay 11 px apart and the note stays just under the grid.
        cap_y = 0.110 if extra else 0.115
        cap_fs = 22 if extra else 24
        cap_pad = 5 if extra else 6
        fig.text(0.5, cap_y, textwrap.fill(caption, 52), ha="center", va="center",
                 color=W, fontsize=cap_fs,
                 bbox=dict(fc="#000000", alpha=0.55, ec="none", pad=cap_pad))
    if extra:
        fig.text(0.5, 0.210, textwrap.fill(extra, 100), ha="center", va="center",
                 color=C3, fontsize=14,
                 bbox=dict(fc="#000000", alpha=0.55, ec="none", pad=3))
    # va=bottom pins the footer to the bottom edge so it cannot climb into the caption.
    if schematic_grid:
        fig.text(0.015, 0.008, "Schematic: body-centred cubic grid, 8 links per node (Sec. 1.2).",
                 ha="left", va="bottom", color="#889", fontsize=11)
    fig.text(0.985, 0.008, "The Quantized Space-Ledger · speculative proposal",
             ha="right", va="bottom", color="#667", fontsize=11)


def load_field(x, y, cx, cy, peak=1.0, sigma=2.2, taper_r=5.5):
    """Schematic tapered busy lump (visual only). Peak ~5% slowdown is the retest number;
    colour scale here is relative for the heat map, not a new claim."""
    r2 = (x - cx) ** 2 + (y - cy) ** 2
    r = np.sqrt(r2)
    base = np.exp(-r2 / (2 * sigma ** 2))
    taper = np.cos(0.5 * np.pi * np.clip(r / taper_r, 0, 1)) ** 2
    taper = np.where(r <= taper_r, taper, 0.0)
    return peak * base * taper


def _bcc_xy(x, y, XA, YA, Q, KY, layer=0):
    """layer: 0 = corner (z=0), +1 / -1 = body-centre planes with a slight isometric offset."""
    ox = (0.09 if layer else 0.0) * Q * layer
    oy = (0.07 if layer else 0.0) * Q * KY * layer
    return XA + x * Q + ox, YA + y * Q * KY + oy

def draw_square_grid(ax, NX, NY, XA, YA, Q, S2, KY, load_fn=None, gold=None,
                     link_alpha_base=0.18, node_alpha_base=0.35, heat=False):
    """BCC re-skin: corner + body-centre nodes, 8 corner links per node, no axis links."""
    C_BODY = "#e07ab5"
    S_BODY = S2 * 0.78
    def node_col(L, is_gold, body=False):
        if is_gold:
            return C3, 1.0
        if heat and load_fn is not None:
            return HEAT(np.clip(L, 0, 1)), 0.45 + 0.55 * L
        return (C_BODY if body else C1), node_alpha_base + 0.55 * L
    # 8 links: each corner to the 4 body-centres on the + layer and 4 on the - layer
    diags = ((-0.5, -0.5), (-0.5, 0.5), (0.5, -0.5), (0.5, 0.5))
    for x in range(NX):
        for y in range(NY):
            for dx, dy in diags:
                bx, by = x + dx, y + dy
                if not (0.5 - 1e-9 <= bx <= (NX - 1.5) + 1e-9 and 0.5 - 1e-9 <= by <= (NY - 1.5) + 1e-9):
                    continue
                L = 0.0
                if load_fn is not None:
                    L = 0.5 * (load_fn(x, y) + load_fn(bx, by))
                is_gold = gold is not None and ((x, y) == gold or (bx, by) == gold)
                col = C3 if is_gold else C1
                x0, y0 = _bcc_xy(x, y, XA, YA, Q, KY, 0)
                for layer in (1, -1):
                    x1, y1 = _bcc_xy(bx, by, XA, YA, Q, KY, layer)
                    ax.plot([x0, x1], [y0, y1], color=col, lw=1.05,
                            alpha=min(1.0, link_alpha_base + 0.7 * L),
                            solid_capstyle="butt", zorder=2)
    # corner nodes
    for x in range(NX):
        for y in range(NY):
            L = 0.0 if load_fn is None else float(load_fn(x, y))
            is_gold = gold is not None and (x, y) == gold
            fc, alpha = node_col(L, is_gold, body=False)
            px, py = _bcc_xy(x, y, XA, YA, Q, KY, 0)
            ax.add_patch(Rectangle((px - S2 / 2, py - S2 * KY / 2),
                                   S2, S2 * KY, fc=fc, ec="none", alpha=alpha, zorder=3))
    # body-centre nodes (two planes, slightly offset)
    for i in range(NX - 1):
        for j in range(NY - 1):
            bx, by = i + 0.5, j + 0.5
            L = 0.0 if load_fn is None else float(load_fn(bx, by))
            is_gold = gold is not None and (bx, by) == gold
            fc, alpha = node_col(L, is_gold, body=True)
            for layer in (1, -1):
                px, py = _bcc_xy(bx, by, XA, YA, Q, KY, layer)
                ax.add_patch(Rectangle((px - S_BODY / 2, py - S_BODY * KY / 2),
                                       S_BODY, S_BODY * KY, fc=fc, ec="none",
                                       alpha=alpha * 0.95, zorder=3.2 if layer > 0 else 2.8))


def draw_mass_circle(ax, cx, cy, radius, label=True):
    """25% transparent circular mass overlay centred on the load (Edmond).
    Label sits just inside the bottom edge of the circle, clear of captions.
    Heat colours remain readable underneath."""
    circ = plt.Circle((cx, cy), radius, facecolor="#c9a227", edgecolor="#ffe08a",
                      linewidth=2.0, alpha=0.25, zorder=4)
    ax.add_patch(circ)
    if label:
        # just inside the bottom edge of the eclipse / mass circle
        ax.text(cx, cy - radius + 0.28, "mass", color="#ffe08a", fontsize=28,
                ha="center", va="bottom", zorder=8,
                bbox=dict(fc=BG, ec="none", alpha=0.45, pad=2))


def ray_path(ax, xs, ys, color=C3, lw=3.5, alpha=0.95, ticks=True, tick_scale=1.0):
    ax.plot(xs, ys, color=color, lw=lw, alpha=alpha, zorder=5, solid_capstyle="round")
    if ticks:
        # tick marks along the path (spacing grows when slowed)
        n = len(xs)
        step = max(1, int(8 * tick_scale))
        for i in range(0, n - 1, step):
            dx = xs[min(i + 1, n - 1)] - xs[i]
            dy = ys[min(i + 1, n - 1)] - ys[i]
            L = np.hypot(dx, dy) + 1e-9
            px, py = -dy / L * 0.12, dx / L * 0.12
            ax.plot([xs[i] - px, xs[i] + px], [ys[i] - py, ys[i] + py],
                    color=color, lw=2.0, alpha=0.85, zorder=6)



# Axes layout used for 1280x720 video frames (must match render_video)
AX_BOX = (0.05, 0.20, 0.90, 0.66)  # left, bottom, width, height
DATA_XLIM = (0.0, 10.0)
DATA_YLIM = (0.0, 6.0)


def ray_geom_quiet():
    """Straight mid-row ray (scene 2). slow weights = 1 (uniform)."""
    KY = ky_fix()
    NX, NY, Q, S2 = 30, 14, 0.275, 0.12
    XA, YA = 0.55, 0.40
    y0 = YA + 6.5 * Q * KY
    xs = np.linspace(XA - 0.2, XA + (NX - 1) * Q + 0.2, 240)
    ys = np.full_like(xs, y0)
    return xs, ys, np.ones_like(xs)


def ray_geom_bend():
    """Bent ray leaning toward the jam (scenes 4/5).
    slow weights rise near the load so travel-time parameterization packs ticks
    and the pulse visibly slows (peak ~5% slowdown exaggerated ~3x for readability)."""
    KY = ky_fix()
    NX, NY, Q, S2 = 30, 14, 0.275, 0.12
    XA, YA = 0.55, 0.40
    cx_n, cy_n = 14.0, 6.0
    xs = np.linspace(XA - 0.2, XA + (NX - 1) * Q + 0.3, 320)
    y_impact = YA + 10 * Q * KY
    x_load = XA + cx_n * Q
    dy = -0.55 * np.exp(-((xs - x_load) / 2.2) ** 2)
    lean = np.cumsum(dy) * 0.045
    ys = y_impact + lean - lean[0]
    # sample schematic load along the path (node-index space)
    # map data x,y back toward node coords for load_field
    xn = (xs - XA) / Q
    yn = (ys - YA) / (Q * KY)
    load = load_field(xn, yn, cx_n, cy_n, peak=1.0, sigma=3.6, taper_r=9.0)
    # travel cost: 1 at quiet, up to ~3.2 at jam core (readable slowdown)
    slow = 1.0 + 2.2 * np.clip(load, 0, 1)
    return xs, ys, slow


def travel_param(xs, ys, slow):
    """Cumulative travel-time parameter in [0, 1]."""
    dx = np.diff(xs)
    dy = np.diff(ys)
    ds = np.hypot(dx, dy)
    smid = 0.5 * (slow[:-1] + slow[1:])
    dt = ds * smid
    cum = np.concatenate([[0.0], np.cumsum(dt)])
    total = cum[-1] if cum[-1] > 0 else 1.0
    return cum / total


def data_to_px(x, y, W=1280, H=720):
    left, bottom, width, height = AX_BOX
    px = left * W + (x - DATA_XLIM[0]) / (DATA_XLIM[1] - DATA_XLIM[0]) * width * W
    py = H - (bottom * H + (y - DATA_YLIM[0]) / (DATA_YLIM[1] - DATA_YLIM[0]) * height * H)
    return float(px), float(py)


def pass_progress(t_local, scene_dur, target_pass=5.5):
    """Map scene-local time to path progress u in [0,1], repeating passes.
    Holds briefly at the end of each pass before restarting."""
    n_pass = max(1, int(round(scene_dur / target_pass)))
    pass_dur = scene_dur / n_pass
    phase = (t_local % pass_dur) / pass_dur
    hold = 0.10  # last 10% of pass: hold at end
    if phase >= 1.0 - hold:
        return 1.0, n_pass, pass_dur
    return phase / (1.0 - hold), n_pass, pass_dur


def composite_ray_frame(bg_img, xs, ys, slow, u, jam_ticks=False):
    """Draw progressive path + fading trail + bright pulse onto a copy of bg (PIL)."""
    from PIL import Image, ImageDraw
    import copy
    W, H = bg_img.size
    frame = bg_img.copy().convert("RGBA")
    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)

    cum = travel_param(xs, ys, slow)
    # index up to current u
    n = len(xs)
    if u <= 0:
        return bg_img.copy().convert("RGB")
    i_end = int(np.searchsorted(cum, min(u, 1.0), side="right") - 1)
    i_end = int(np.clip(i_end, 0, n - 1))

    def pts(i0, i1):
        out = []
        for i in range(i0, i1 + 1):
            out.append(data_to_px(xs[i], ys[i], W, H))
        return out

    # drawn path behind the pulse (gold)
    if i_end >= 1:
        poly = pts(0, i_end)
        draw.line(poly, fill=(255, 209, 102, 230), width=5)

    # short fading trail just behind the tip
    trail_t = 0.08
    u0 = max(0.0, u - trail_t)
    i0 = int(np.searchsorted(cum, u0, side="right") - 1)
    i0 = int(np.clip(i0, 0, i_end))
    if i_end > i0:
        for k in range(i0, i_end):
            frac = (cum[k] - u0) / (trail_t + 1e-9)
            alpha = int(40 + 180 * np.clip(frac, 0, 1))
            p0 = data_to_px(xs[k], ys[k], W, H)
            p1 = data_to_px(xs[k + 1], ys[k + 1], W, H)
            draw.line([p0, p1], fill=(255, 240, 200, alpha), width=8)

    # tick marks at equal travel-time intervals up to u (denser near jam in space)
    tick_du = 0.045
    tick_us = np.arange(tick_du, u + 1e-9, tick_du)
    for tu in tick_us:
        j = int(np.clip(np.searchsorted(cum, tu) - 1, 0, n - 2))
        # local tangent
        dx = xs[j + 1] - xs[j]
        dy = ys[j + 1] - ys[j]
        L = np.hypot(dx, dy) + 1e-9
        # perpendicular in data space, then to pixels (approx isotropic in px via both ends)
        # tick half-length in data units
        half = 0.12
        px_n, py_n = -dy / L * half, dx / L * half
        p_a = data_to_px(xs[j] - px_n, ys[j] - py_n, W, H)
        p_b = data_to_px(xs[j] + px_n, ys[j] + py_n, W, H)
        near_jam = jam_ticks and slow[j] > 1.6
        col = (247, 37, 133, 230) if near_jam else (255, 209, 102, 210)
        draw.line([p_a, p_b], fill=col, width=3)

    # bright pulse at tip
    cx, cy = data_to_px(xs[i_end], ys[i_end], W, H)
    for r, a in ((18, 50), (11, 110), (6, 200)):
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255, a))
    draw.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=(255, 250, 220, 255))

    out = Image.alpha_composite(frame, overlay).convert("RGB")
    return out


def tick_times_for_scene(t0, scene_dur, xs, ys, slow, target_pass=5.5):
    """Absolute times (s) of soft tick syncs as the pulse lays ticks."""
    times = []
    u_dummy, n_pass, pass_dur = pass_progress(0.0, scene_dur, target_pass)
    cum = travel_param(xs, ys, slow)
    tick_du = 0.045
    hold = 0.10
    active = pass_dur * (1.0 - hold)
    for p in range(n_pass):
        base = t0 + p * pass_dur
        for tu in np.arange(tick_du, 1.0 + 1e-9, tick_du):
            # map travel u -> time within active window
            tt = base + tu * active
            if tt < t0 + scene_dur - 0.05:
                times.append(float(tt))
    return times


def frame_title(ax, fig):
    ax.set_xlim(0, 10); ax.set_ylim(0, 6); ax.axis("off"); ax.set_facecolor(BG)
    KY = ky_fix()
    # v2: 2x nodes per axis vs v1 (13x5 -> 26x10); smaller sharp squares
    NX, NY, Q, S2 = 26, 10, 0.31, 0.14
    XA, YA = 5 - 12.5 * Q, 3 - 4.5 * Q * KY
    draw_square_grid(ax, NX, NY, XA, YA, Q, S2, KY, load_fn=None,
                     link_alpha_base=0.14, node_alpha_base=0.28)


def frame_quiet(ax, fig, draw_ray=True):
    ax.set_xlim(0, 10); ax.set_ylim(0, 6); ax.axis("off"); ax.set_facecolor(BG)
    KY = ky_fix()
    # v2: 2x nodes per axis vs v1 (15x7 -> 30x14); smaller sharp squares
    NX, NY, Q, S2 = 30, 14, 0.275, 0.12
    XA, YA = 0.55, 0.40
    draw_square_grid(ax, NX, NY, XA, YA, Q, S2, KY, load_fn=None,
                     link_alpha_base=0.12, node_alpha_base=0.30)
    if draw_ray:
        xs, ys, _slow = ray_geom_quiet()
        ray_path(ax, xs, ys, tick_scale=1.0)
    ax.text(0.4, 5.4, "quiet", color=C1, fontsize=28, ha="left")


def frame_taper(ax, fig):
    ax.set_xlim(0, 10); ax.set_ylim(0, 6); ax.axis("off"); ax.set_facecolor(BG)
    KY = ky_fix()
    NX, NY, Q, S2 = 30, 14, 0.275, 0.12
    XA, YA = 0.55, 0.40
    # mass / load centred slightly below mid of denser grid (2x node indices)
    cx_n, cy_n = 14.0, 6.0
    ld = lambda x, y: load_field(x, y, cx_n, cy_n, peak=1.0, sigma=3.6, taper_r=9.0)
    draw_square_grid(ax, NX, NY, XA, YA, Q, S2, KY, load_fn=ld, heat=True,
                     link_alpha_base=0.10, node_alpha_base=0.25)
    # 50% transparent circular mass overlay (cause of congestion)
    mx, my = XA + cx_n * Q, YA + cy_n * Q * KY
    draw_mass_circle(ax, mx, my, radius=2.2)
    # colour bar key (not a graph — legend for the heat colours Edmond asked for)
    for i, (lab, c) in enumerate([("quiet", "#4cc9f0"), ("busy", "#ffd166"), ("jam", "#d62828")]):
        ax.add_patch(Rectangle((8.6, 5.2 - i * 0.55), 0.35, 0.35, fc=c, ec="none", zorder=8))
        ax.text(9.1, 5.35 - i * 0.55, lab, color=W, fontsize=28, va="center")
    ax.text(0.4, 5.4, "tapered load  ·  peak ~5% slowdown (retest)", color=W, fontsize=28, ha="left")


def frame_bend(ax, fig, draw_ray=True):
    ax.set_xlim(0, 10); ax.set_ylim(0, 6); ax.axis("off"); ax.set_facecolor(BG)
    KY = ky_fix()
    NX, NY, Q, S2 = 30, 14, 0.275, 0.12
    XA, YA = 0.55, 0.40
    cx_n, cy_n = 14.0, 6.0
    ld = lambda x, y: load_field(x, y, cx_n, cy_n, peak=1.0, sigma=3.6, taper_r=9.0)
    draw_square_grid(ax, NX, NY, XA, YA, Q, S2, KY, load_fn=ld, heat=True,
                     link_alpha_base=0.10, node_alpha_base=0.25)
    mx, my = XA + cx_n * Q, YA + cy_n * Q * KY
    draw_mass_circle(ax, mx, my, radius=2.2)
    if draw_ray:
        xs, ys, _slow = ray_geom_bend()
        ray_path(ax, xs, ys, tick_scale=1.0)
        x_load = XA + cx_n * Q
        near = np.abs(xs - x_load) < 1.8
        for i in np.where(near)[0][::3]:
            if i >= len(xs) - 1: continue
            dx = xs[i + 1] - xs[i]; dyv = ys[i + 1] - ys[i]
            L = np.hypot(dx, dyv) + 1e-9
            px, py = -dyv / L * 0.10, dx / L * 0.10
            ax.plot([xs[i] - px, xs[i] + px], [ys[i] - py, ys[i] + py],
                    color=C2, lw=2.2, alpha=0.9, zorder=7)
    ax.text(0.4, 5.4, "ticks slow near jam  ·  path leans in", color=C3, fontsize=28, ha="left")


def frame_overlay(ax, fig, draw_ray=True):
    ax.set_xlim(0, 10); ax.set_ylim(0, 6); ax.axis("off"); ax.set_facecolor(BG)
    KY = ky_fix()
    NX, NY, Q, S2 = 30, 14, 0.275, 0.12
    XA, YA = 0.55, 0.40
    cx_n, cy_n = 14.0, 6.0
    ld = lambda x, y: load_field(x, y, cx_n, cy_n, peak=1.0, sigma=3.6, taper_r=9.0)
    draw_square_grid(ax, NX, NY, XA, YA, Q, S2, KY, load_fn=ld, heat=True,
                     link_alpha_base=0.08, node_alpha_base=0.22)
    mx, my = XA + cx_n * Q, YA + cy_n * Q * KY
    draw_mass_circle(ax, mx, my, radius=2.2)
    xs, ys, _slow = ray_geom_bend()
    y_impact = ys[0]  # start height = straight reference
    # straight geometry reference always shown (unchanged lattice path)
    ax.plot(xs, np.full_like(xs, y_impact), color=W, lw=2.0, ls="--", alpha=0.7, zorder=5,
            label="straight geometry")
    if draw_ray:
        ax.plot(xs, ys, color=C3, lw=3.5, alpha=0.95, zorder=6)
    # delay-map arcs (visual only — concentric delay contours, not a graph)
    for r, a in [(1.2, 0.25), (2.2, 0.18), (3.2, 0.12)]:
        circ = plt.Circle((mx, my), r,
                          fill=False, color=C2, lw=2, alpha=a, ls=":", zorder=4.5)
        ax.add_patch(circ)
    ax.text(0.4, 5.4, "dashed = straight geometry  ·  gold = delay path", color=W, fontsize=28, ha="left")


def frame_bars(ax, fig):
    """Tally bars stand in for the weak-bend plot (no line graphs)."""
    ax.set_xlim(0, 10); ax.set_ylim(0, 6); ax.axis("off"); ax.set_facecolor(BG)
    # Use b>=12 only (SUMMARY: b=8 width exceeds b, samples the core)
    bs = WB2_B[1:]
    angs = WB2_ANG[1:]
    # Header and fit sit in a clear band above the bars so the fit line
    # no longer runs through the first two value labels.
    ax.text(5, 5.55, "momentum bend angle (rad)  ·  weak-bend retest v2 (schematic)", color=W, fontsize=22, ha="center")
    ax.text(5, 5.18, f"fit {WB2_FIT}  ·  paper: deflection falls as 1/b", color=MUTED, fontsize=20, ha="center")
    x0, bar_w, gap = 1.2, 1.1, 0.55
    max_a = max(angs)
    bar_base = 1.15
    max_h = 2.85
    for i, (b, a) in enumerate(zip(bs, angs)):
        h = max_h * (a / max_a)
        x = x0 + i * (bar_w + gap)
        ax.add_patch(Rectangle((x, bar_base), bar_w, h, fc=C1, ec="none", alpha=0.85, zorder=3))
        ax.text(x + bar_w / 2, 0.72, f"b={b}", color=W, fontsize=28, ha="center")
        ax.text(x + bar_w / 2, bar_base + h + 0.18, f"{a:.4f}", color=C3, fontsize=28, ha="center")
    ax.text(5, 0.38, "schematic: square-grid toy, not re-run on BCC  ·  tally bars stand in for a plot", color=C3, fontsize=16, ha="center")


def frame_close(ax, fig):
    ax.set_xlim(0, 10); ax.set_ylim(0, 6); ax.axis("off"); ax.set_facecolor(BG)
    KY = ky_fix()
    # v2: 2x nodes per axis vs v1 (11x5 -> 22x10); smaller sharp squares
    NX, NY, Q, S2 = 22, 10, 0.29, 0.13
    XA, YA = 5 - 10.5 * Q, 3.1 - 4.5 * Q * KY
    cx_n, cy_n = 10.0, 4.0
    ld = lambda x, y: load_field(x, y, cx_n, cy_n, peak=0.85, sigma=3.2, taper_r=7.6)
    draw_square_grid(ax, NX, NY, XA, YA, Q, S2, KY, load_fn=ld, heat=True,
                     link_alpha_base=0.12, node_alpha_base=0.28)
    mx, my = XA + cx_n * Q, YA + cy_n * Q * KY
    draw_mass_circle(ax, mx, my, radius=1.7)
    ax.text(5, 5.4, "nodes stay fixed: workload = congestion", color=C3, fontsize=28, ha="center")


DRAW = {
    1: frame_title,
    2: frame_quiet,
    3: frame_taper,
    4: frame_bend,
    5: frame_overlay,
    6: frame_bars,
    7: frame_close,
}


def render_still(scene_id, out_path, u=0.55):
    title, caption = None, None
    for sid, t, c, _d in SCENES:
        if sid == scene_id:
            title, caption = t, c
            break
    fig = plt.figure(figsize=(19.2, 10.8), dpi=100, facecolor=BG)
    ax = fig.add_axes([0.05, 0.20, 0.90, 0.66])
    ax.set_facecolor(BG)
    DRAW[scene_id](ax, fig)
    # Frame 7 uses the closing line as the big on-screen text; keep chrome caption too
    show_title = scene_id != 7
    extra = None
    if scene_id == 4:
        extra = 'Slower ticks alone give about half the bend. An equal extra routing cost per link gives the full value (toy model; open problem 7).'
    if scene_id == 7:
        fig.text(0.5, 0.888, "Curvature is how the delay pattern reads from inside.",
                 ha="center", color=W, fontsize=30, weight="bold")
        caption = "Rigid grid. Congestion, not bent geometry."
    draw_chrome(fig, title if show_title else "", caption, show_title=show_title,
                extra=extra, schematic_grid=(scene_id != 6))
    fig.savefig(out_path, facecolor=BG)
    plt.close(fig)
    return out_path


def make_storyboard_pdf(still_paths):
    pdf_path = os.path.join(OUT, "storyboard.pdf")
    with PdfPages(pdf_path) as pdf:
        # cover index
        fig = plt.figure(figsize=(11, 8.5), facecolor=BG)
        fig.text(0.05, 0.92, "Illustration of a proposed model.", color=MUTED, fontsize=14)
        fig.text(0.5, 0.84, "Storyboard: Light bend from node congestion", ha="center",
                 color=W, fontsize=22, weight="bold")
        fig.text(0.5, 0.78, "The Quantized Space-Ledger  ·  ~80 s  ·  captions only  ·  v2 denser grid",
                 ha="center", color=MUTED, fontsize=12)
        y = 0.70
        for sid, title, cap, dur in SCENES:
            fig.text(0.08, y, f"F{sid}  {dur:>2d}s", color=C3, fontsize=11, family="monospace")
            fig.text(0.22, y, title, color=W, fontsize=11, weight="bold")
            fig.text(0.22, y - 0.035, cap, color=MUTED, fontsize=10)
            y -= 0.085
        fig.text(0.05, 0.08, "Sources: weak-bend retest v2 (gpu/weakbend2); space-ledger-v2.md Sec. 6.12.",
                 color="#667", fontsize=9)
        fig.text(0.05, 0.04, "Flag: F6 uses tally bars (no line graph). Grid never deforms.",
                 color="#667", fontsize=9)
        pdf.savefig(fig, facecolor=BG)
        plt.close(fig)
        # one page per still (scaled)
        for sid, path in still_paths:
            fig = plt.figure(figsize=(11, 8.5), facecolor=BG)
            fig.text(0.05, 0.96, f"Frame {sid}", color=C3, fontsize=12)
            title = next(t for s, t, c, d in SCENES if s == sid)
            dur = next(d for s, t, c, d in SCENES if s == sid)
            fig.text(0.15, 0.96, f"{title}  ·  {dur}s", color=W, fontsize=12)
            img = plt.imread(path)
            ax = fig.add_axes([0.05, 0.08, 0.90, 0.82])
            ax.imshow(img)
            ax.axis("off")
            pdf.savefig(fig, facecolor=BG)
            plt.close(fig)
    return pdf_path


def make_computer_hum(path, duration_s, sr=48000, target_db=-25.0, sync_ticks=None):
    """Subtle synthesized computer ambient: low fan, 60/120 Hz hum, faint clicks.
    Average level about target_db dBFS, 1 s fade in/out. Match LBAA-clip style.
    sync_ticks: optional list of times (s) for soft tick accents synced to the ray."""
    n = int(duration_s * sr)
    t = np.arange(n) / sr
    rng = np.random.default_rng(42)
    white = rng.standard_normal(n)
    fan = np.cumsum(white)
    fan = fan - np.mean(fan)
    fan = fan / (np.max(np.abs(fan)) + 1e-12)
    kernel = int(sr * 0.004)
    if kernel % 2 == 0:
        kernel += 1
    box = np.ones(kernel) / kernel
    fan_smooth = np.convolve(fan, box, mode="same")
    fan = 0.55 * fan_smooth + 0.25 * fan
    hum = (0.55 * np.sin(2 * np.pi * 60 * t)
           + 0.30 * np.sin(2 * np.pi * 120 * t)
           + 0.08 * np.sin(2 * np.pi * 180 * t + 0.3))
    clicks = np.zeros(n)
    n_clicks = int(duration_s * 8)
    click_times = rng.uniform(0.4, duration_s - 0.4, size=n_clicks)
    for ct in click_times:
        i0 = int(ct * sr)
        length = int(0.008 * sr)
        if i0 + length >= n:
            continue
        env = np.exp(-np.arange(length) / (0.002 * sr))
        tone = rng.choice([1800.0, 2400.0, 3200.0, 4100.0])
        burst = env * np.sin(2 * np.pi * tone * np.arange(length) / sr)
        amp = float(rng.uniform(0.15, 0.45))
        clicks[i0:i0 + length] += amp * burst
    # soft tick sync (quieter, lower than random clicks)
    if sync_ticks:
        for ct in sync_ticks:
            i0 = int(ct * sr)
            length = int(0.012 * sr)
            if i0 < 0 or i0 + length >= n:
                continue
            env = np.exp(-np.arange(length) / (0.003 * sr))
            burst = env * np.sin(2 * np.pi * 1650.0 * np.arange(length) / sr)
            clicks[i0:i0 + length] += 0.22 * burst
    mix = 0.55 * fan + 0.35 * hum + 0.12 * clicks
    hiss = rng.standard_normal(n)
    mix = mix + 0.03 * (hiss - np.convolve(hiss, np.ones(32) / 32, mode="same"))
    rms = np.sqrt(np.mean(mix ** 2)) + 1e-12
    target_rms = 10 ** (target_db / 20.0)
    mix = mix * (target_rms / rms)
    fade = int(1.0 * sr)
    if fade * 2 < n:
        mix[:fade] *= np.linspace(0, 1, fade)
        mix[-fade:] *= np.linspace(1, 0, fade)
    mix = np.clip(mix, -0.95, 0.95)
    import wave
    pcm = (mix * 32767.0).astype(np.int16)
    with wave.open(path, "w") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes(pcm.tobytes())
    return path


def _render_scene_bg(sid, title, cap, Wpx, Hpx, draw_ray=False):
    """Render one scene background (optionally without its light ray)."""
    fig = plt.figure(figsize=(Wpx / 100, Hpx / 100), dpi=100, facecolor=BG)
    ax = fig.add_axes([0.05, 0.20, 0.90, 0.66])
    ax.set_facecolor(BG)
    fn = DRAW[sid]
    # ray scenes accept draw_ray=; others ignore via try
    try:
        fn(ax, fig, draw_ray=draw_ray)
    except TypeError:
        fn(ax, fig)
    show_title = sid != 7
    caption = cap
    extra = None
    if sid == 4:
        extra = 'Slower ticks alone give about half the bend. An equal extra routing cost per link gives the full value (toy model; open problem 7).'
    if sid == 7:
        fig.text(0.5, 0.888, "Curvature is how the delay pattern reads from inside.",
                 ha="center", color=W, fontsize=28, weight="bold")
        caption = "Rigid grid. Congestion, not bent geometry."
    draw_chrome(fig, title if show_title else "", caption, show_title=show_title,
                extra=extra, schematic_grid=(sid != 6))
    fig.canvas.draw()
    from PIL import Image
    buf = np.asarray(fig.canvas.buffer_rgba())
    im = Image.fromarray(buf).convert("RGB")
    plt.close(fig)
    if im.size != (Wpx, Hpx):
        im = im.resize((Wpx, Hpx), Image.Resampling.LANCZOS)
    return im


def render_video(outfile=None, animate_rays=False):
    """Render light_bend video at 1280x720 / 30 fps with hum.
    If animate_rays: pulse travels along each light-ray path (v2).
    Default outfile: light_bend.mp4 (static holds) or light_bend_v2.mp4 (animated)."""
    from PIL import Image
    os.makedirs(os.path.join(OUT, "frames"), exist_ok=True)
    Wpx, Hpx = 1280, 720
    if outfile is None:
        outfile = os.path.join(OUT, "light_bend_v2.mp4" if animate_rays else "light_bend.mp4")  # v2 draft muxes this with v1 audio

    # Scenes that carry a light ray to animate
    RAY_SCENES = {
        2: ("quiet", 5.5, False),   # geom, target pass dur, jam_ticks
        4: ("bend", 6.5, True),
        5: ("bend", 5.5, True),     # same bent delay path; dashed geometry on bg
    }

    frame_dir = os.path.join(OUT, "frames_v2" if animate_rays else "frames")
    os.makedirs(frame_dir, exist_ok=True)
    # clean prior numbered frames for this mode
    for fn in os.listdir(frame_dir):
        if fn.startswith("f_") and fn.endswith(".png"):
            os.remove(os.path.join(frame_dir, fn))

    sync_ticks = []
    t_cursor = 0.0
    frame_paths = []
    global_fi = 0

    for sid, title, cap, dur in SCENES:
        n_frames = int(round(dur * FPS))
        if animate_rays and sid in RAY_SCENES:
            kind, target_pass, jam_ticks = RAY_SCENES[sid]
            bg = _render_scene_bg(sid, title, cap, Wpx, Hpx, draw_ray=False)
            if kind == "quiet":
                xs, ys, slow = ray_geom_quiet()
            else:
                xs, ys, slow = ray_geom_bend()
            sync_ticks.extend(tick_times_for_scene(t_cursor, dur, xs, ys, slow, target_pass))
            print(f"anim scene {sid}: {n_frames} frames, pass~{target_pass}s", flush=True)
            for fi in range(n_frames):
                t_local = fi / FPS
                u, _np, _pd = pass_progress(t_local, dur, target_pass)
                img = composite_ray_frame(bg, xs, ys, slow, u, jam_ticks=jam_ticks)
                fp = os.path.join(frame_dir, f"f_{global_fi:05d}.png")
                img.save(fp, optimize=False)
                frame_paths.append(fp)
                global_fi += 1
                if fi % 60 == 0:
                    print(f"  scene {sid} frame {fi}/{n_frames}", flush=True)
        else:
            # static hold
            bg = _render_scene_bg(sid, title, cap, Wpx, Hpx, draw_ray=True)
            print(f"hold scene {sid}: {n_frames} frames", flush=True)
            # write once, duplicate via ffmpeg later — save one PNG and note hold
            fp0 = os.path.join(frame_dir, f"scene_hold_{sid:02d}.png")
            bg.save(fp0)
            for fi in range(n_frames):
                fp = os.path.join(frame_dir, f"f_{global_fi:05d}.png")
                if os.path.islink(fp) or os.path.exists(fp):
                    os.remove(fp)
                try:
                    os.symlink(fp0, fp)
                except OSError:
                    bg.save(fp)
                frame_paths.append(fp)
                global_fi += 1
        t_cursor += dur

    total = sum(s[3] for s in SCENES)
    # encode from frame sequence
    silent = os.path.join(OUT, "light_bend_v2_silent.mp4" if animate_rays else "light_bend_silent.mp4")
    # use ffmpeg image2 with glob/pattern
    pattern = os.path.join(frame_dir, "f_%05d.png")
    subprocess.check_call([
        "ffmpeg", "-y", "-v", "error",
        "-framerate", str(FPS),
        "-i", pattern,
        "-t", str(total),
        "-s", f"{Wpx}x{Hpx}",
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18",
        "-movflags", "+faststart",
        silent,
    ])
    wav = os.path.join(OUT, "hum_v2.wav" if animate_rays else "hum.wav")
    make_computer_hum(wav, total, sr=48000, target_db=-25.0,
                      sync_ticks=sync_ticks if animate_rays else None)
    subprocess.check_call([
        "ffmpeg", "-y", "-v", "error",
        "-i", silent, "-i", wav,
        "-t", str(total),
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18",
        "-movflags", "+faststart",
        "-c:a", "aac", "-b:a", "128k", "-ar", "48000", "-ac", "1",
        outfile,
    ])
    print("wrote", outfile, "duration_s", total, "frames", global_fi)
    return outfile



def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--stills", action="store_true", help="Write storyboard stills + PDF")
    ap.add_argument("--video", action="store_true", help="Render v1 static-hold video")
    ap.add_argument("--video-v2", action="store_true",
                    help="Render v2 with animated light-ray pulses")
    args = ap.parse_args()
    os.makedirs(OUT, exist_ok=True)
    if args.video_v2:
        render_video(outfile=os.path.join(OUT, "light_bend_v2.mp4"), animate_rays=True)
        return
    if args.video:
        render_video(outfile=os.path.join(OUT, "light_bend.mp4"), animate_rays=False)
        return
    if not args.stills:
        # default to stills if neither flag (legacy)
        args.stills = True
    still_paths = []
    for sid, title, cap, dur in SCENES:
        path = os.path.join(OUT, f"f{sid}_still.png")
        render_still(sid, path)
        still_paths.append((sid, path))
        print("still", path)
    pdf = make_storyboard_pdf(still_paths)
    # also write a timing sheet
    with open(os.path.join(OUT, "TIMING.md"), "w") as fh:
        fh.write("# Light bend from node congestion — storyboard\n\n")
        fh.write("Total ~80 s (captions only). No final video until Edmond OKs the board.\n\n")
        fh.write("| Frame | Sec | Title | Caption |\n|---|---|---|---|\n")
        t0 = 0
        for sid, title, cap, dur in SCENES:
            fh.write(f"| F{sid} | {t0}–{t0+dur}s ({dur}s) | {title} | {cap} |\n")
            t0 += dur
        fh.write("\n## Values from sources (not invented)\n")
        fh.write("- Weak-bend retest v2 (`/workspace/gpu/weakbend2/SUMMARY.md`): "
                 "tapered 1/r load, cos² taper RC=48, peak 0.05 (~5% slowdown); "
                 "massive probe MP=0.5; angles toward source; "
                 f"momentum |angle| at b={WB2_B}: {WB2_ANG}; fit {WB2_FIT}.\n")
        fh.write("- White paper `space-ledger-v2.md` Sec. 6.12: deflection "
                 "4GM/(c²b) falls as 1/b; solar limb 1.751 arcsec; "
                 "rigid BCC grid — gravitating region = busier nodes / slower ticks, "
                 "not bent geometry.\n")
        fh.write("- Closing line (Edmond/Intuition brief): "
                 "\"Curvature is how the delay pattern reads from inside.\"\n")
        fh.write("\n## Flags\n")
        fh.write("- F6: tally bars stand in for the weak-bend plot (style: no graphs except tally bars).\n")
        fh.write("- Heat colours on node fills are a relative schematic; the retest peak (~5% slowdown) is labelled on F3.\n")
        fh.write("- Ray path in F4/F5 is schematic for the storyboard; final video can sample the retest trajectories if Edmond wants.\n")
    print("pdf", pdf)


if __name__ == "__main__":
    main()
