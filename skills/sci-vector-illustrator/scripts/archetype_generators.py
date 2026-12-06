"""
archetype_generators.py — Parameterized Top-Tier Scientific Overview Figure Generators.

Implements 7 reusable publication archetypes built on SVGEngine (100% Strict SVG 1.1 & Windows Arial safe):
  1. build_taiji_bagua_loop()   — Yin-Yang / Taiji dual-swirl core + 4/6/8 Bagua concentric closed-loop sectors
  2. build_compass_wheel()      — X-diagonal 4-sector panoramic compass + 4 full-bleed pastel corner panels
  3. build_linear_s_pipeline()  — 1-row linear or 2-row S-curve mechanistic/causal pipeline + optional audit bar
  4. build_multiscale_tiers()   — Atomic (nm) -> Mesoscale (μm) -> Macro/System (mm-cm) 3-tier hierarchy
  5. build_quadrant_matrix()    — 2x2 comparative benchmark / audit matrix (e.g., PC vs. PT, Method A vs. B)
  6. build_hub_and_spoke()      — Central core + 4-8 radiating spokes/cards (ideal for TOC / Graphical Abstract)
  7. build_ai4science_loop()    — Active-learning closed-loop flywheel (Physics -> Descriptors -> ML -> BO -> Exp.)
"""

from __future__ import annotations

import math
from pathlib import Path
from typing import Any

from svg_engine import JOURNAL_PRESETS, JournalSpec, SVGEngine

# Standard academic 4-8 color harmonious palettes (JEC / Nature Reviews / Chem. Soc. Rev.)
PALETTES = {
    "emerald": ("#1B6B4A", "#2B8A61", "#E4F4EB", "#FAFEFC", "#CCEAD9", "#134E36"),
    "cobalt":  ("#1A4B87", "#2969B3", "#E4EEF9", "#FAFDFE", "#CBE0F7", "#143D6E"),
    "amber":   ("#BC5514", "#DE7B28", "#FBEAD9", "#FFFCF9", "#FAD9BD", "#9A410C"),
    "plum":    ("#4F2278", "#703C9E", "#EEE5F8", "#FCF9FF", "#DEC9F4", "#461D6E"),
    "teal":    ("#0E6E6A", "#15908A", "#E2F5F4", "#F9FEFE", "#C4EAE8", "#0A4F4C"),
    "crimson": ("#9E2420", "#C43833", "#FCE8E7", "#FFFAFA", "#F7CBC9", "#781815"),
}


def _corner_block(eng: SVGEngine, corner: str, title: str, bullets: list[str], accent: str, dark_title: str, line_col: str) -> str:
    """Render one of the 4 symmetrical editorial corner takeaway blocks at 5-hao print scale."""
    W, H = eng.W, eng.H
    is_left = "left" in corner
    is_top = "top" in corner
    y_bar = 34 if is_top else H - 236
    y_title = y_bar + 38
    y_line = y_title + 20
    out = []
    if is_left:
        out.append(f'<rect x="26" y="{y_bar}" width="9" height="48" rx="4.5" fill="{accent}"/>')
        out.append(eng.text(46, y_title, title, pt_size=eng.spec.title_pt, bold=True, color=dark_title, anchor="start"))
        out.append(f'<line x1="46" y1="{y_line}" x2="380" y2="{y_line}" stroke="{line_col}" stroke-width="2.2"/>')
        for i, b in enumerate(bullets[:3]):
            by = y_line + 38 + i * 44
            out.append(f'<circle cx="53" cy="{by - 8}" r="5.5" fill="{accent}"/>')
            out.append(eng.text(70, by, b, pt_size=7.4, bold=False, color="#1E293B", anchor="start"))
    else:
        out.append(f'<rect x="{W - 35}" y="{y_bar}" width="9" height="48" rx="4.5" fill="{accent}"/>')
        out.append(eng.text(W - 46, y_title, title, pt_size=eng.spec.title_pt, bold=True, color=dark_title, anchor="end"))
        out.append(f'<line x1="{W - 380}" y1="{y_line}" x2="{W - 46}" y2="{y_line}" stroke="{line_col}" stroke-width="2.2"/>')
        for i, b in enumerate(bullets[:3]):
            by = y_line + 38 + i * 44
            out.append(eng.text(W - 70, by, b, pt_size=7.4, bold=False, color="#1E293B", anchor="end"))
            out.append(f'<circle cx="{W - 53}" cy="{by - 8}" r="5.5" fill="{accent}"/>')
    return "\n    ".join(out)


# =====================================================================
# 1. TAIJI / BAGUA CLOSED-LOOP WHEEL (太极双鱼协同核 + 八卦多扇区顺时针闭环)
# =====================================================================
def build_taiji_bagua_loop(config: dict[str, Any], spec: JournalSpec | str = "jec_double", ppt_friendly: bool = False) -> SVGEngine:
    """
    Authentic Yin-Yang / Taiji dual-coupled core + N concentric Bagua sectors + clockwise outer flow ring + 4 corner highlights.
    config keys:
      - yang_title, yin_title: labels for the two coupled Taiji lobes (e.g. "Photocatalysis (hν)" / "Photothermal (ΔT)")
      - hub_ring_top, hub_ring_bot: outer silver bezel text around Taiji core
      - sectors: list of 4, 6, or 8 dicts: {"title": str, "palette": str, "items": [(slot_id, label), ...]}
      - corners: optional dict {"top_left": (title, [b1,b2,b3], palette), ...}
    """
    eng = SVGEngine(spec=spec, ppt_friendly=ppt_friendly)
    cx, cy = eng.W / 2.0, eng.H / 2.0
    r_taiji = min(eng.W, eng.H) * 0.118
    r_hub = r_taiji + 48
    r_band_out = min(eng.W, eng.H) * 0.478
    r_band_in = r_band_out - 68
    r_loop = r_band_out + 18

    sectors = config["sectors"]
    n_sec = len(sectors)
    step_deg = 360.0 / n_sec
    start_offset = -90.0 - step_deg / 2.0

    # Gradients
    for pname, (c_dark, c_mid, c_wash, c_in, c_out, _) in PALETTES.items():
        eng.add_linear_grad(f"band_{pname}", [("0%", c_dark, None), ("50%", c_mid, None), ("100%", c_dark, None)])
        eng.add_radial_grad(f"sec_{pname}", [("32%", c_in, None), ("72%", c_wash, None), ("100%", c_out, None)],
                            cx=str(int(cx)), cy=str(int(cy)), r=str(int(r_band_in)), user_space=True)
        eng.add_linear_grad(f"corner_{pname}", [("0%", c_wash, None), ("100%", "#FFFFFF", None)], x1="0%", y1="0%", x2="100%", y2="100%")

    eng.add_linear_grad("taiji_yang", [("0%", "#FFF3D6", None), ("55%", "#F5B942", None), ("100%", "#D97706", None)], "0%", "0%", "100%", "100%")
    eng.add_linear_grad("taiji_yin", [("0%", "#DCEEFB", None), ("55%", "#3B82F6", None), ("100%", "#1D4ED8", None)], "0%", "100%", "100%", "0%")
    eng.add_radial_grad("hub_pearl", [("68%", "#FFFFFF", None), ("100%", "#DCE4EF", None)])

    # 1. Backdrop & Corners
    bg = [f'  <g id="Backdrop">']
    corners_cfg = config.get("corners", {})
    quads = [
        ("top_left", 0, 0, "emerald"),
        ("top_right", cx, 0, "cobalt"),
        ("bottom_right", cx, cy, "amber"),
        ("bottom_left", 0, cy, "plum"),
    ]
    for ckey, qx, qy, def_pal in quads:
        pal = corners_cfg.get(ckey, (None, None, def_pal))[2] if ckey in corners_cfg else def_pal
        bg.append(f'    <rect x="{qx:.0f}" y="{qy:.0f}" width="{cx:.0f}" height="{cy:.0f}" fill="url(#corner_{pal})"/>')
    bg.append(f'    <line x1="0" y1="{cy:.0f}" x2="{eng.W}" y2="{cy:.0f}" stroke="#FFFFFF" stroke-width="6"/>')
    bg.append(f'    <line x1="{cx:.0f}" y1="0" x2="{cx:.0f}" y2="{eng.H}" stroke="#FFFFFF" stroke-width="6"/>')
    bg.append(f'    <circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r_loop + 12:.1f}" fill="#FFFFFF"/>')
    bg.append("  </g>")
    eng.add_layer("\n".join(bg))

    if corners_cfg:
        cb = ['  <g id="Corner_Highlights">']
        for ckey, _, _, def_pal in quads:
            if ckey in corners_cfg:
                ctitle, cbuls, cpal = corners_cfg[ckey]
                c_dark, c_mid, _, _, _, c_title = PALETTES[cpal]
                cb.append("    " + _corner_block(eng, ckey, ctitle, cbuls, c_mid, c_title, "#CBD5E1"))
        cb.append("  </g>")
        eng.add_layer("\n".join(cb))

    # 2. Wheel Sectors, Outer Clockwise Closed-Loop Streamline, and Dividers
    wheel = ['  <g id="Bagua_Wheel">']
    wheel.append(f'    <circle cx="{cx:.1f}" cy="{cy + 4:.1f}" r="{r_band_out + 4:.1f}" fill="#0F172A" fill-opacity="0.05"/>')
    wheel.append(f'    <circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r_band_out:.1f}" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.8"/>')

    gap = 1.15
    labels_xml = ['  <g id="Sector_Labels">']
    slots_xml = ['  <g id="Sector_Slots">']
    caps_xml = ['  <g id="Sector_Captions">']

    for idx, sec in enumerate(sectors):
        d1 = start_offset + idx * step_deg + gap
        d2 = start_offset + (idx + 1) * step_deg - gap
        mid_d = 0.5 * (d1 + d2)
        pal = sec.get("palette", list(PALETTES)[idx % len(PALETTES)])
        wheel.append(f'    <path d="{eng.annular_sector(cx, cy, r_hub, r_band_in, d1, d2)}" fill="url(#sec_{pal})"/>')
        wheel.append(f'    <path d="{eng.annular_sector(cx, cy, r_band_in, r_band_out, d1, d2)}" fill="url(#band_{pal})"/>')

        # Clockwise outer streamline arc + arrowhead
        wheel.append(f'    <path d="{eng.arc_path(cx, cy, r_loop, d1 + 3, d2 - 3, 1)}" fill="none" stroke="{PALETTES[pal][1]}" stroke-width="2.6" stroke-dasharray="7 5"/>')
        wheel.append(f'    {eng.tangent_arrow(cx, cy, r_loop, d2 - 2.5, cw=True, size=13.5, color=PALETTES[pal][0])}')

        # Sector title (upright along top or bottom half; flat badge if ppt_friendly)
        norm_mid = mid_d % 360.0
        is_bottom = 22.0 < norm_mid < 158.0
        if ppt_friendly:
            tx, ty = eng.polar(cx, cy, 0.5 * (r_band_in + r_band_out), mid_d)
            labels_xml.append("    " + eng.text(tx, ty + 8, sec["title"], pt_size=8.8, bold=True, color="#FFFFFF"))
        else:
            if is_bottom:
                p_arc = eng.arc_path(cx, cy, r_band_in + 46, d2 - 1.5, d1 + 1.5, sweep=0)
            else:
                p_arc = eng.arc_path(cx, cy, r_band_in + 26, d1 + 1.5, d2 - 1.5, sweep=1)
            labels_xml.append("    " + eng.curved_text(f"tp_sec_{idx}", p_arc, sec["title"], pt_size=9.5, bold=True))

        # Place items cleanly in the spacious outer gallery zone with adaptive arc-chord sizing (zero collision!)
        items = sec.get("items", [])
        m = len(items)
        r_item = r_hub + (r_band_in - r_hub) * (0.62 if m > 1 else 0.54)
        usable_deg = max(12.0, (d2 - d1) - 18.0)
        chord_per_item = (2.0 * r_item * math.sin(math.radians(usable_deg / max(1, m) / 2.0)))
        item_size = min(136.0, (r_band_in - r_hub) * 0.44, chord_per_item * 0.78)
        for j, (slot_id, cap) in enumerate(items):
            frac = (j + 0.5) / m if m > 1 else 0.5
            ang = (d1 + 9.0) + frac * usable_deg
            # Slight radial stagger if sector is narrow (n_sec >= 6 and m >= 2) for generous caption clearance
            r_j = r_item + ((-18.0 if j % 2 == 0 else 18.0) if (n_sec >= 6 and m >= 2 and abs(math.cos(math.radians(ang))) > 0.55) else 0.0)
            ix, iy = eng.polar(cx, cy, r_j, ang)
            slots_xml.append("    " + eng.slot(slot_id, ix, iy - 12, item_size, item_size))
            caps_xml.append("    " + eng.text(ix, iy + item_size * 0.50 + 16, cap, pt_size=7.0, bold=True))

    # Radial spoke dividers
    for idx in range(n_sec):
        diag = start_offset + idx * step_deg
        x1, y1 = eng.polar(cx, cy, r_hub, diag)
        x2, y2 = eng.polar(cx, cy, r_band_out + 4, diag)
        wheel.append(f'    <line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#FFFFFF" stroke-width="14"/>')

    wheel.append("  </g>")
    labels_xml.append("  </g>")
    slots_xml.append("  </g>")
    caps_xml.append("  </g>")
    eng.add_layer("\n".join(wheel))
    eng.add_layer("\n".join(labels_xml))
    eng.add_layer("\n".join(slots_xml))
    eng.add_layer("\n".join(caps_xml))

    # 3. Authentic Yin-Yang / Taiji Dual-Swirl Central Core
    lobe_a, lobe_b, eye_a, eye_b = eng.taiji_lobes(cx, cy, r_taiji, angle_deg=25.0)
    hub = ['  <g id="Taiji_Central_Core">']
    hub.append(f'    <circle cx="{cx:.1f}" cy="{cy + 4:.1f}" r="{r_hub + 3:.1f}" fill="#0F172A" fill-opacity="0.07"/>')
    hub.append(f'    <circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r_hub:.1f}" fill="url(#hub_pearl)" stroke="#94A3B8" stroke-width="2.2"/>')
    hub.append(f'    <path d="{lobe_a}" fill="url(#taiji_yang)" stroke="#FFFFFF" stroke-width="2.5"/>')
    hub.append(f'    <path d="{lobe_b}" fill="url(#taiji_yin)" stroke="#FFFFFF" stroke-width="2.5"/>')

    eye_d = r_taiji * 0.44
    hub.append("    " + eng.slot("yang_eye", eye_a[0], eye_a[1], eye_d, eye_d, shape="circle"))
    hub.append("    " + eng.slot("yin_eye", eye_b[0], eye_b[1], eye_d, eye_d, shape="circle"))
    hub.append(f'    <circle cx="{eye_a[0]:.1f}" cy="{eye_a[1]:.1f}" r="{eye_d / 2 + 2:.1f}" fill="none" stroke="#FFFFFF" stroke-width="3"/>')
    hub.append(f'    <circle cx="{eye_b[0]:.1f}" cy="{eye_b[1]:.1f}" r="{eye_d / 2 + 2:.1f}" fill="none" stroke="#FFFFFF" stroke-width="3"/>')
    hub.append(f'    <circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r_taiji + 2:.1f}" fill="none" stroke="#C99B3B" stroke-width="3.8"/>')

    top_txt = config.get("hub_ring_top", "COUPLED DUAL-ENGINE CATALYSIS")
    bot_txt = config.get("hub_ring_bot", "Synergistic Structure & Mechanism")
    if not ppt_friendly:
        hub.append("    " + eng.curved_text("tp_taiji_top", eng.arc_path(cx, cy, r_taiji + 22, 186, 354, 1), top_txt, pt_size=6.2, bold=True, color="#1E293B"))
        hub.append("    " + eng.curved_text("tp_taiji_bot", eng.arc_path(cx, cy, r_taiji + 31, 174, 6, 0), bot_txt, pt_size=5.8, bold=True, color="#334155"))
    hub.append("  </g>")
    eng.add_layer("\n".join(hub))
    return eng


# =====================================================================
# 2. LINEAR / S-CURVE CAUSAL PIPELINE (2x3 S-Curve or 1xN Cascade)
# =====================================================================
def build_linear_s_pipeline(config: dict[str, Any], spec: JournalSpec | str = "jec_double") -> SVGEngine:
    """
    2-row x 3-col unidirectional S-curve causal chain (1 -> 2 -> 3 -> [S-spine] -> 4 -> 5 -> 6)
    with optional bottom quantitative waffle strip (e.g., Evidence Tiers audit).
    """
    eng = SVGEngine(spec=spec)
    stages = config["stages"]  # list of 6 dicts: {"title", "subtitle", "takeaway", "slot", "palette"}
    has_waffle = "waffle" in config

    margin_x = 34.0
    gap_x = 54.0
    card_w = (eng.W - 2 * margin_x - 2 * gap_x) / 3.0
    card_h = 460.0 if has_waffle else 540.0
    row1_y = 46.0
    row2_y = row1_y + card_h + 110.0

    eng.add_layer(f'  <rect width="{eng.W}" height="{eng.H}" fill="#FFFFFF"/>')
    cards_xml = ['  <g id="Pipeline_Cards">']

    coords = []
    for i, st in enumerate(stages[:6]):
        r_i, c_i = divmod(i, 3)
        x = margin_x + c_i * (card_w + gap_x)
        y = row1_y if r_i == 0 else row2_y
        coords.append((x, y))
        pal = st.get("palette", list(PALETTES)[i % len(PALETTES)])
        c_dark, c_mid, c_wash, _, _, _ = PALETTES[pal]

        cards_xml.append("    " + eng.soft_shadow_rect(x, y, card_w, card_h, rx=18, fill="#FFFFFF", stroke=c_mid, sw=2.4))
        # Top colored banner
        cards_xml.append(
            f'    <path d="M {x + 18:.1f} {y:.1f} H {x + card_w - 18:.1f} A 18 18 0 0 1 {x + card_w:.1f} {y + 18:.1f} '
            f'V {y + 68:.1f} H {x:.1f} V {y + 18:.1f} A 18 18 0 0 1 {x + 18:.1f} {y:.1f} Z" fill="{c_dark}"/>'
        )
        # Number circle + title
        cards_xml.append(f'    <circle cx="{x + 36:.1f}" cy="{y + 34:.1f}" r="20" fill="#FFFFFF"/>')
        cards_xml.append("    " + eng.text(x + 36, y + 42, str(i + 1), pt_size=8.2, bold=True, color=c_dark))
        cards_xml.append("    " + eng.text(x + 68, y + 43, st["title"], pt_size=8.8, bold=True, color="#FFFFFF", anchor="start"))

        if st.get("subtitle"):
            cards_xml.append("    " + eng.text(x + card_w / 2, y + 104, st["subtitle"], pt_size=7.2, bold=True, color="#1E293B"))

        # 3D Asset Slot
        slot_s = min(card_w * 0.46, card_h * 0.44)
        cards_xml.append("    " + eng.slot(st.get("slot", f"panel_{i + 1}"), x + card_w / 2, y + 125 + slot_s / 2, slot_s, slot_s))

        # Bottom takeaway pill
        by = y + card_h - 86
        cards_xml.append(f'    <rect x="{x + 20:.1f}" y="{by:.1f}" width="{card_w - 40:.1f}" height="66" rx="10" fill="{c_wash}" stroke="{c_mid}" stroke-width="1.5" stroke-dasharray="6 4"/>')
        cards_xml.append("    " + eng.text(x + card_w / 2, by + 41, st.get("takeaway", ""), pt_size=7.0, bold=True, color="#1E293B"))

    # Horizontal arrows (1->2, 2->3, 4->5, 5->6) + S-curve causal spine (3 bottom -> 4 top)
    for a_i, b_i in [(0, 1), (1, 2), (3, 4), (4, 5)]:
        if b_i < len(coords):
            x1, y1 = coords[a_i][0] + card_w + 6, coords[a_i][1] + card_h / 2
            x2, y2 = coords[b_i][0] - 6, coords[b_i][1] + card_h / 2
            cards_xml.append("    " + eng.straight_arrow(x1, y1, x2, y2, color="#334155", stroke_w=5.0, head_len=16.0))

    if len(coords) >= 4:
        c3x, c3y = coords[2][0] + card_w / 2, coords[2][1] + card_h
        c4x, c4y = coords[3][0] + card_w / 2, coords[3][1]
        mid_y = 0.5 * (c3y + c4y)
        cards_xml.append(
            f'    <path d="M {c3x:.1f} {c3y:.1f} V {mid_y:.1f} H {c4x:.1f} V {c4y - 14:.1f}" '
            f'fill="none" stroke="#4F2278" stroke-width="4.5" stroke-linejoin="round"/>'
            f'    <polygon points="{c4x:.1f},{c4y - 2:.1f} {c4x - 8:.1f},{c4y - 18:.1f} {c4x + 8:.1f},{c4y - 18:.1f}" fill="#4F2278"/>'
        )
        spine_lbl = config.get("spine_label", "Evidence-graded causal chain")
        cards_xml.append(f'    <rect x="{eng.W / 2 - 260:.1f}" y="{mid_y - 22:.1f}" width="520" height="44" rx="22" fill="#F3EEF9" stroke="#703C9E" stroke-width="1.8"/>')
        cards_xml.append("    " + eng.text(eng.W / 2, mid_y + 8, spine_lbl, pt_size=7.6, bold=True, color="#461D6E"))

    cards_xml.append("  </g>")
    eng.add_layer("\n".join(cards_xml))

    if has_waffle:
        wcfg = config["waffle"]
        wy = row2_y + card_h + 44
        eng.add_layer(eng.waffle_matrix(margin_x + 20, wy + 34, wcfg["categories"], wcfg["total"], cols=15, cell=22.0, gap=4.5, title=wcfg.get("title", "")))
    return eng


# =====================================================================
# 3. MULTISCALE HIERARCHICAL TIERS (Atomic nm -> Mesoscale μm -> Macro mm)
# =====================================================================
def build_multiscale_tiers(config: dict[str, Any], spec: JournalSpec | str = "nature_double") -> SVGEngine:
    """3 horizontal zoom-out tiers with left scale ruler bar & inter-tier causal arrows."""
    eng = SVGEngine(spec=spec)
    tiers = config["tiers"]  # list of 3 dicts: {"scale_tag", "title", "palette", "items": [(slot, label, sublabel)]}
    eng.add_layer(f'  <rect width="{eng.W}" height="{eng.H}" fill="#FFFFFF"/>')

    top_m, bot_m, gap_y = 42.0, 42.0, 44.0
    n_t = len(tiers)
    tier_h = (eng.H - top_m - bot_m - (n_t - 1) * gap_y) / n_t
    ruler_x = 110.0
    card_x = 185.0
    card_w = eng.W - card_x - 36.0

    out = ['  <g id="Multiscale_Framework">']
    # Left continuous scale arrow
    out.append("    " + eng.straight_arrow(ruler_x, eng.H - bot_m - 20, ruler_x, top_m + 20, color="#334155", stroke_w=5.0, head_len=18.0))

    for i, tr in enumerate(tiers):
        y = top_m + i * (tier_h + gap_y)
        pal = tr.get("palette", list(PALETTES)[i % len(PALETTES)])
        c_dark, c_mid, c_wash, _, _, _ = PALETTES[pal]

        # Scale badge on ruler
        out.append(f'    <rect x="24" y="{y + tier_h / 2 - 28:.1f}" width="152" height="56" rx="28" fill="{c_dark}"/>')
        out.append("    " + eng.text(100, y + tier_h / 2 + 8, tr["scale_tag"], pt_size=8.2, bold=True, color="#FFFFFF"))

        # Tier panel
        out.append("    " + eng.soft_shadow_rect(card_x, y, card_w, tier_h, rx=18, fill=c_wash, stroke=c_mid, sw=2.2))
        out.append(f'    <rect x="{card_x:.1f}" y="{y:.1f}" width="14" height="{tier_h:.1f}" rx="7" fill="{c_dark}"/>')
        out.append("    " + eng.text(card_x + 34, y + 44, tr["title"], pt_size=9.6, bold=True, color=c_dark, anchor="start"))

        items = tr.get("items", [])
        m = len(items)
        col_w = (card_w - 60) / max(1, m)
        slot_s = min(tier_h * 0.56, col_w * 0.62)
        for j, (slot_id, lbl, sub) in enumerate(items):
            ix = card_x + 30 + (j + 0.5) * col_w
            iy = y + 54 + slot_s / 2
            out.append("    " + eng.slot(slot_id, ix, iy, slot_s, slot_s))
            out.append("    " + eng.text(ix, iy + slot_s / 2 + 26, lbl, pt_size=7.6, bold=True))
            if sub:
                out.append("    " + eng.text(ix, iy + slot_s / 2 + 52, sub, pt_size=6.6, bold=False, color="#475569"))

    out.append("  </g>")
    eng.add_layer("\n".join(out))
    return eng


# =====================================================================
# 4. 2x2 COMPARATIVE QUADRANT MATRIX (Method A vs. B / Audit Matrix)
# =====================================================================
def build_quadrant_matrix(config: dict[str, Any], spec: JournalSpec | str = "jec_double") -> SVGEngine:
    eng = SVGEngine(spec=spec)
    eng.add_layer(f'  <rect width="{eng.W}" height="{eng.H}" fill="#FFFFFF"/>')
    quads = config["quadrants"]  # 4 dicts: {"label", "title", "palette", "slots": [(id, cap)], "bullets": [...]}
    mx, my, gx, gy = 36.0, 86.0, 44.0, 44.0
    qw = (eng.W - 2 * mx - gx) / 2.0
    qh = (eng.H - my - 36.0 - gy) / 2.0

    out = ['  <g id="Quadrant_Matrix">']
    if config.get("main_title"):
        out.append("    " + eng.text(eng.W / 2, 54, config["main_title"], pt_size=10.8, bold=True, color="#0F172A"))

    for i, q in enumerate(quads[:4]):
        r_i, c_i = divmod(i, 2)
        x = mx + c_i * (qw + gx)
        y = my + r_i * (qh + gy)
        pal = q.get("palette", list(PALETTES)[i % len(PALETTES)])
        c_dark, c_mid, c_wash, _, _, _ = PALETTES[pal]

        out.append("    " + eng.soft_shadow_rect(x, y, qw, qh, rx=18, fill="#FFFFFF", stroke=c_mid, sw=2.2))
        out.append(f'    <rect x="{x:.1f}" y="{y:.1f}" width="{qw:.1f}" height="64" rx="18" fill="{c_dark}"/>')
        out.append(f'    <rect x="{x:.1f}" y="{y + 32:.1f}" width="{qw:.1f}" height="32" fill="{c_dark}"/>')
        out.append("    " + eng.text(x + 28, y + 43, q["title"], pt_size=9.2, bold=True, color="#FFFFFF", anchor="start"))

        slots = q.get("slots", [])
        for j, (sid, cap) in enumerate(slots[:2]):
            sx = x + 130 + j * 210
            sy = y + 68 + (qh - 76) * 0.45
            out.append("    " + eng.slot(sid, sx, sy, 155, 155))
            out.append("    " + eng.text(sx, sy + 104, cap, pt_size=7.4, bold=True))

        bx0 = x + qw * 0.54 if len(slots) == 1 else x + qw * 0.58
        for k, bul in enumerate(q.get("bullets", [])[:4]):
            by = y + 122 + k * 54
            out.append(f'    <circle cx="{bx0:.1f}" cy="{by - 8:.1f}" r="5.5" fill="{c_mid}"/>')
            out.append("    " + eng.text(bx0 + 18, by, bul, pt_size=7.2, anchor="start"))

    out.append("  </g>")
    eng.add_layer("\n".join(out))
    return eng


# =====================================================================
# 5. HUB-AND-SPOKE RADIAL NETWORK (Ideal for TOC / Graphical Abstract & Reviews)
# =====================================================================
def build_hub_and_spoke(config: dict[str, Any], spec: JournalSpec | str = "elsevier_ga") -> SVGEngine:
    eng = SVGEngine(spec=spec)
    eng.add_layer(f'  <rect width="{eng.W}" height="{eng.H}" fill="#FFFFFF"/>')
    cx, cy = eng.W / 2.0, eng.H / 2.0
    r_core = min(eng.W, eng.H) * 0.21
    spokes = config["spokes"]  # list of dicts: {"title", "subtitle", "slot", "palette", "angle_deg"}

    out = ['  <g id="Hub_And_Spoke">']
    n_s = len(spokes)
    for i, sp in enumerate(spokes):
        ang = sp.get("angle_deg", -90.0 + i * (360.0 / n_s))
        rx = eng.W * 0.35
        ry = eng.H * 0.33
        nx = cx + rx * math.cos(math.radians(ang))
        ny = cy + ry * math.sin(math.radians(ang))
        pal = sp.get("palette", list(PALETTES)[i % len(PALETTES)])
        c_dark, c_mid, c_wash, _, _, _ = PALETTES[pal]

        # Spoke connector line
        sx1 = cx + (r_core + 14) * math.cos(math.radians(ang))
        sy1 = cy + (r_core + 14) * math.sin(math.radians(ang))
        out.append("    " + eng.straight_arrow(sx1, sy1, nx, ny, color=c_mid, stroke_w=3.8, head_len=14.0))

        cw, ch = min(320.0, eng.W * 0.20), min(210.0, eng.H * 0.28)
        out.append("    " + eng.soft_shadow_rect(nx - cw / 2, ny - ch / 2, cw, ch, rx=16, fill=c_wash, stroke=c_mid, sw=2.0))
        ss = min(cw * 0.42, ch * 0.66)
        out.append("    " + eng.slot(sp["slot"], nx - cw * 0.24, ny, ss, ss))
        out.append("    " + eng.text(nx + cw * 0.16, ny - 10, sp["title"], pt_size=8.0, bold=True, color=c_dark))
        if sp.get("subtitle"):
            out.append("    " + eng.text(nx + cw * 0.16, ny + 24, sp["subtitle"], pt_size=6.8, color="#334155"))

    # Center core medallion
    out.append(f'    <circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r_core + 10:.1f}" fill="#FFFFFF" stroke="#C99B3B" stroke-width="4"/>')
    out.append("    " + eng.slot("center", cx, cy, r_core * 2, r_core * 2, shape="circle"))
    if config.get("center_title"):
        out.append("    " + eng.text(cx, cy + r_core + 36, config["center_title"], pt_size=9.2, bold=True, color="#0F172A"))
    out.append("  </g>")
    eng.add_layer("\n".join(out))
    return eng


# =====================================================================
# 6. AI4SCIENCE ACTIVE-LEARNING FLYWHEEL (Closed-Loop Physics-ML-Exp)
# =====================================================================
def build_ai4science_loop(config: dict[str, Any], spec: JournalSpec | str = "jec_double") -> SVGEngine:
    """Circular active-learning flywheel connecting Physics Simulation -> Descriptors -> Surrogate ML -> BO -> Experiment."""
    nodes = config.get("nodes", [
        {"title": "1. Physics Sim.", "subtitle": "FDTD / DFT / COMSOL", "slot": "node_1", "palette": "cobalt"},
        {"title": "2. Descriptors", "subtitle": "ΔT, D_{eff}, N / −OH", "slot": "node_2", "palette": "teal"},
        {"title": "3. ML Surrogate", "subtitle": "Grouped CV (ŷ)", "slot": "node_3", "palette": "plum"},
        {"title": "4. Bayesian Opt.", "subtitle": "Acquisition Max.", "slot": "node_4", "palette": "amber"},
        {"title": "5. Synthesis & Test", "subtitle": "Rigorous Controls", "slot": "node_5", "palette": "emerald"},
    ])
    eng = SVGEngine(spec=spec)
    eng.add_layer(f'  <rect width="{eng.W}" height="{eng.H}" fill="#FFFFFF"/>')
    cx, cy = eng.W / 2.0, eng.H / 2.0 + 25.0
    r_orbit = min(eng.W, eng.H) * 0.34

    out = ['  <g id="AI4Science_Flywheel">']
    if config.get("main_title"):
        out.append("    " + eng.text(cx, 56, config["main_title"], pt_size=10.8, bold=True))

    # Orbit ring + clockwise arrows
    out.append(f'    <circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r_orbit:.1f}" fill="none" stroke="#CBD5E1" stroke-width="10"/>')
    n = len(nodes)
    for i, nd in enumerate(nodes):
        ang = -90.0 + i * (360.0 / n)
        mid_next = ang + 0.5 * (360.0 / n)
        pal = nd.get("palette", list(PALETTES)[i % len(PALETTES)])
        c_dark, c_mid, c_wash, _, _, _ = PALETTES[pal]
        out.append("    " + eng.tangent_arrow(cx, cy, r_orbit, mid_next, cw=True, size=20.0, color=c_dark))

        nx, ny = eng.polar(cx, cy, r_orbit, ang)
        cw, ch = 300.0, 220.0
        out.append("    " + eng.soft_shadow_rect(nx - cw / 2, ny - ch / 2, cw, ch, rx=18, fill="#FFFFFF", stroke=c_mid, sw=2.4))
        out.append("    " + eng.slot(nd["slot"], nx - 72, ny + 8, 120, 120))
        out.append("    " + eng.text(nx + 64, ny - 16, nd["title"], pt_size=8.0, bold=True, color=c_dark))
        out.append("    " + eng.text(nx + 64, ny + 22, nd["subtitle"], pt_size=6.8, color="#334155"))

    # Central active-learning hub
    out.append(f'    <circle cx="{cx:.1f}" cy="{cy:.1f}" r="126" fill="#F8FAFC" stroke="#703C9E" stroke-width="3.5"/>')
    out.append("    " + eng.slot("center", cx, cy - 14, 150, 150, shape="circle"))
    out.append("    " + eng.text(cx, cy + 92, config.get("hub_label", "Closed-Loop Discovery"), pt_size=7.6, bold=True, color="#461D6E"))
    out.append("  </g>")
    eng.add_layer("\n".join(out))
    return eng
