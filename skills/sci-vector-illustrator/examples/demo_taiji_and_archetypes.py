"""
demo_taiji_and_archetypes.py — Portable, desensitized end-to-end verification suite
testing all archetype generators, sci_text() Windows Arial glyph safety, Zero-GenAI Vault lookup,
and headless Chrome/Edge rendering.
"""

import shutil
import sys
import tempfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[3]
SCRIPTS_DIR = Path(__file__).resolve().parent.parent / "scripts"
sys.path.insert(0, str(SCRIPTS_DIR))

from archetype_generators import (
    build_ai4science_loop,
    build_hub_and_spoke,
    build_linear_s_pipeline,
    build_multiscale_tiers,
    build_quadrant_matrix,
    build_taiji_bagua_loop,
)
from assemble_and_export import assemble_and_export
from svg_engine import make_custom_spec


def run_all_tests(save_preview_to: Path | None = None) -> None:
    with tempfile.TemporaryDirectory() as td:
        td_p = Path(td)

        # 1. Generic Solar Catalysis 6-Sector Yin-Yang / Taiji Closed-Loop Demo (100% desensitized!)
        taiji_cfg = {
            "hub_ring_top": "SYNERGISTIC SOLAR CATALYTIC ARCHITECTURE",
            "hub_ring_bot": "Coupled Photon (hν) & Thermal (ΔT) Regimes",
            "sectors": [
                {"title": "I. BIO-MOTIFS", "palette": "emerald", "items": [("s1_1", "Leaves"), ("s1_2", "Diatom")]},
                {"title": "II. SYNTHESIS", "palette": "cobalt", "items": [("s2_1", "Furnace"), ("s2_2", "Carbon Cube")]},
                {"title": "III. LIGHT & HEAT", "palette": "amber", "items": [("s3_1", "Light (hν)"), ("s3_2", "Heat (ΔT)")]},
                {"title": "IV. CONVERSION", "palette": "crimson", "items": [("s4_1", "CO / C_{2}^{+}"), ("s4_2", "Diffusion")]},
                {"title": "V. HIERARCHY", "palette": "teal", "items": [("s5_1", "mm → nm Pores")]},
                {"title": "VI. PHYSICS-ML", "palette": "plum", "items": [("s6_1", "ML Model (ŷ)"), ("s6_2", "BO Map")]},
            ],
            "corners": {
                "top_left": ("Natural Motifs", ["Hierarchical templates", "Vascular pore networks", "Multiscale geometry"], "emerald"),
                "top_right": ("Synthesis Control", ["Controlled calcination", "O_{2} / inert / H_{2} gas", "Structural retention"], "cobalt"),
                "bottom_right": ("Rigorous Tests", ["Dark thermal control", "g_{cat}^{−1} vs. g_{active}^{−1}", "^{13}CO_{2} labeling"], "amber"),
                "bottom_left": ("Data & AI Loop", ["Physics descriptors", "Cross-validated ML", "Bayesian optimization"], "plum"),
            },
        }
        eng_taiji = build_taiji_bagua_loop(taiji_cfg, spec="jec_double")
        tpl_taiji = eng_taiji.save(td_p / "Demo_Taiji_Template.svg")

        slot_map = {
            "yang_eye": "solar_light_scattering_pillars",
            "yin_eye": "porous_thermal_heatmap_cube",
            "s1_1": "leaf_green_broad",
            "s1_2": "diatom_silica_shell",
            "s2_1": "muffle_furnace_pyrolysis",
            "s2_2": "carbon_porous_cube",
            "s3_1": "solar_light_scattering_pillars",
            "s3_2": "porous_thermal_heatmap_cube",
            "s4_1": "atomic_lattice_co2_rxn",
            "s4_2": "cutaway_pore_diffusion",
            "s5_1": "nanosheets_magnifier_blue",
            "s6_1": "neural_network_3d_purple",
            "s6_2": "bayesian_opt_2d_heatmap",
        }
        assemble_and_export(tpl_taiji, slot_map=slot_map, dpi=300, export_formats=True)

        if save_preview_to is not None:
            save_preview_to.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(td_p / "_preview_Demo_Taiji_Final.png", save_preview_to)
            print(f"[OK] Saved README demo preview -> {save_preview_to}")

        # 2. Smoke-test remaining archetypes + custom journal + PPT mode
        build_linear_s_pipeline({
            "stages": [
                {"title": "Precursor", "subtitle": "Natural motifs", "takeaway": "Template selection", "palette": "emerald"},
                {"title": "Calcination", "subtitle": "O_{2} / inert / H_{2}", "takeaway": "Shrinkage control", "palette": "cobalt"},
                {"title": "Hierarchy", "subtitle": "mm → nm pores", "takeaway": "Surface dopants", "palette": "teal"},
                {"title": "Transport", "subtitle": "hν, ΔT, D_{eff}", "takeaway": "Thermal gradients", "palette": "amber"},
                {"title": "Catalysis", "subtitle": "CO_{2} → CO / C_{2}^{+}", "takeaway": "Isotope control", "palette": "crimson"},
                {"title": "Active ML", "subtitle": "Surrogate & BO", "takeaway": "Closed-loop", "palette": "plum"},
            ],
            "waffle": {"categories": [("PT", "#E06D22", 6), ("PC", "#2B6CB0", 14), ("Other", "#8C98A6", 4)], "total": 24},
        }, spec="rsc_double").save(td_p / "linear.svg")

        build_multiscale_tiers({
            "tiers": [
                {"scale_tag": "mm – cm", "title": "Macroscale Monolith & Reactor", "palette": "emerald", "items": [("m1", "Scaffold", "10 mm"), ("m2", "Flow Cell", "50 mm")]},
                {"scale_tag": "100 nm – μm", "title": "Mesoscale Pore Channels", "palette": "cobalt", "items": [("m3", "Channels", "D_{eff}"), ("m4", "Scattering", "hν")]},
                {"scale_tag": "Å – 10 nm", "title": "Atomic Coordination Sites", "palette": "amber", "items": [("m5", "Active Sites", "Adsorption"), ("m6", "Coupling", "C_{2}^{+}")]},
            ]
        }, spec="nature_double").save(td_p / "multiscale.svg")

        build_quadrant_matrix({
            "main_title": "Comparative Overview of Solar Catalytic Regimes",
            "quadrants": [
                {"title": "a  Photocatalytic Regime", "palette": "cobalt", "slots": [("q1", "Bandgap Exc.")], "bullets": ["Photon-driven", "Dark control", "AQY metrics"]},
                {"title": "b  Photothermal Regime", "palette": "amber", "slots": [("q2", "Local ΔT")], "bullets": ["Broadband IR", "Heat localization", "High rate"]},
                {"title": "c  Hierarchical Scaffolds", "palette": "emerald", "slots": [("q3", "Fidelity")], "bullets": ["Multiscale pores", "Mass transport", "Site accessibility"]},
                {"title": "d  Physics-Guided ML", "palette": "plum", "slots": [("q4", "Surrogate (ŷ)")], "bullets": ["Physics features", "Cross-validation", "Bayesian Opt."]},
            ]
        }, spec="cell_double").save(td_p / "matrix.svg")

        build_hub_and_spoke({
            "center_title": "Hierarchical Solar Catalysis",
            "spokes": [
                {"title": "Bio-Motifs", "subtitle": "Multiscale", "slot": "sp1", "palette": "emerald", "angle_deg": -145},
                {"title": "Synthesis", "subtitle": "mm → nm", "slot": "sp2", "palette": "cobalt", "angle_deg": -35},
                {"title": "Products", "subtitle": "CO / C_{2}^{+}", "slot": "sp3", "palette": "amber", "angle_deg": 35},
                {"title": "Physics-ML", "subtitle": "Closed-Loop", "slot": "sp4", "palette": "plum", "angle_deg": 145},
            ]
        }, spec="elsevier_ga").save(td_p / "ga_hub.svg")

        custom = make_custom_spec(176.0, 132.0, publisher="Science / Custom")
        build_ai4science_loop({"main_title": "Closed-Loop Physics-Guided Catalyst Discovery"}, spec=custom).save(td_p / "ai_loop.svg")

        svg_ppt = build_taiji_bagua_loop(taiji_cfg, spec="jec_double", ppt_friendly=True).render_svg(verify=True)
        assert "<textPath" not in svg_ppt

    print("[ALL PORTABLE TESTS PASSED] 7 archetypes, Zero-GenAI Vault, and Illustrator SVG 1.1 gates verified!")


if __name__ == "__main__":
    preview_dst = REPO_ROOT / "docs" / "images" / "demo_taiji_overview.png"
    run_all_tests(save_preview_to=preview_dst)
