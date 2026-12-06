# Top-Tier Scientific Layout Archetypes Guide

All 7 archetypes below are directly supported via [`scripts/svg_engine.py`](../scripts/svg_engine.py) and [`scripts/archetype_generators.py`](../scripts/archetype_generators.py). Pick the archetype that matches the **scientific logic** of the figure rather than forcing every topic into a single shape.

---

## Archetype 1: Panoramic X-Diagonal Compass + 4 Pastel Corners (`compass_wheel`)
- **Best For**: Flagship review `Fig. 1` covering **4 complementary pillars** around a unified central material/catalytic paradigm (e.g., *I. Precursor Motifs*, *II. Synthesis & Structure*, *III. Transport & Catalysis*, *IV. Benchmarking & ML*).
- **Visual Signature**:
  - Full-bleed 4-quadrant soft pastel washes (`#E4F4EB`, `#E4EEF9`, `#FBEAD9`, `#EEE5F8`) with 5-hao (`38` unit / `10.8 pt`) corner takeaway blocks eliminating dead rectangular corner whitespace.
  - Large circular wheel (`R_band_out = 650` on `1800 × 1350`) split at `45°, 135°, 225°, 315°` so Top, Right, Bottom, and Left each form wide panoramic galleries with radiating radial-gradient sector tints.
  - Single-line `36`-unit (`10.2 pt`) bold curved outer band titles + large `130–152`-unit 3D widgets (`12–15` slots total).

---

## Archetype 2: Yin-Yang / Taiji Dual-Swirl Core + Bagua Closed-Loop (`build_taiji_bagua_loop`)
- **Best For**: Reviews centered on **dual-synergy / Yin-Yang coupling** (e.g., *Photocatalysis (`hν`) ↔ Photothermal (`ΔT`)*, *Theory/ML ↔ Experiment*, *Activity ↔ Selectivity*) surrounded by `4`, `6`, or `8` cyclic stages.
- **Visual Signature**:
  - Mathematically exact S-curved Yin-Yang (`太极双鱼`) dual lobes (`SVGEngine.taiji_lobes`) in warm amber-gold & cool cobalt-blue gradients, with two circular "eye" image slots (`yang_eye`, `yin_eye`)!
  - `4`, `6`, or `8` concentric Bagua-style sectors with outer clockwise dashed streamline arcs and tangent directional arrows showing continuous closed-loop synergy, framed by 4 pastel corner takeaway blocks.
- **Python Quickstart**:
  ```python
  from archetype_generators import build_taiji_bagua_loop
  cfg = {
      "hub_ring_top": "SYNERGISTIC SOLAR CATALYTIC ARCHITECTURE",
      "hub_ring_bot": "Coupled Photon (hν) & Thermal (ΔT) Regimes",
      "sectors": [
          {"title": "I. BIO-MOTIFS", "palette": "emerald", "items": [("s1_1", "Leaves"), ("s1_2", "Diatom")]},
          {"title": "II. SYNTHESIS", "palette": "cobalt", "items": [("s2_1", "Furnace"), ("s2_2", "Carbon Cube")]},
          {"title": "III. LIGHT & HEAT", "palette": "amber", "items": [("s3_1", "Light (hν)"), ("s3_2", "Heat (ΔT)")]},
          {"title": "IV. CONVERSION", "palette": "crimson", "items": [("s4_1", "Diffusion"), ("s4_2", "CO / C_{2}^{+}")]},
          {"title": "V. HIERARCHY", "palette": "teal", "items": [("s5_1", "mm → nm Pores")]},
          {"title": "VI. PHYSICS-ML", "palette": "plum", "items": [("s6_1", "ML Model (ŷ)"), ("s6_2", "BO Map")]},
      ],
      "corners": {
          "top_left": ("Natural Motifs", ["Hierarchical templates", "Vascular pore networks", "Multiscale geometry"], "emerald"),
          "top_right": ("Synthesis Control", ["Controlled calcination", "Inert / reactive gas", "Structural retention"], "cobalt"),
          "bottom_right": ("Rigorous Tests", ["Dark thermal control", "Intrinsic site rate", "Isotope labeling"], "amber"),
          "bottom_left": ("Data & AI Loop", ["Physics descriptors", "Cross-validated ML", "Bayesian optimization"], "plum"),
      }
  }
  eng = build_taiji_bagua_loop(cfg, spec="jec_double")
  eng.save("Taiji_Overview_Template.svg")
  ```

---

## Archetype 3: Linear / S-Curve Causal Pipeline (`build_linear_s_pipeline`)
- **Best For**: Step-by-step **mechanistic or causal chains** where Stage 1 physically causes Stage 2 → Stage 3 → Stage 4 → Stage 5 → Stage 6, optionally paired with a bottom quantitative literature-audit waffle strip.
- **Critical Rule**: Keep arrows strictly unidirectional (`1 → 2 → 3 → [S-curve spine] → 4 → 5 → 6`).

---

## Archetype 4: Multiscale Hierarchical Tiers (`build_multiscale_tiers`)
- **Best For**: *Nature Reviews Materials* / *Adv. Mater.* style figures spanning length scales:
  - **Tier 1 (Top)**: Macroscale / Device / Reactor (`mm – cm`)
  - **Tier 2 (Middle)**: Mesoscale Architecture / Pore Network (`100 nm – 100 μm`)
  - **Tier 3 (Bottom)**: Atomic / Active-Site Coordination (`Å – 10 nm`)

---

## Archetype 5: 2×2 Comparative Quadrant Matrix (`build_quadrant_matrix`)
- **Best For**: Side-by-side critical comparisons (*Regime A vs. Regime B*, *4 Generation Strategies*, or *Pros/Cons/Metrics Benchmark Panels*).

---

## Archetype 6: Hub-and-Spoke Radial Network (`build_hub_and_spoke`)
- **Best For**: **Graphical Abstracts / TOC Graphics** (`elsevier_ga` `2.5:1`, `cell_ga` `1:1`, `rsc_toc` `2:1`, `acs_toc`) where 1 bold central 3D core radiates arrows to 4–6 compact outcome/strategy cards with minimal words.

---

## Archetype 7: AI4Science Closed-Loop Discovery Flywheel (`build_ai4science_loop`)
- **Best For**: Concluding "Future Perspectives / Roadmap" figures in catalysis/materials reviews (*1. Physics Simulation → 2. Interpretable Descriptors → 3. ML Surrogate → 4. Bayesian Optimization → 5. Automated Synthesis & Testing → back to 1*).
