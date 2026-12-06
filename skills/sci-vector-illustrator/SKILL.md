---
name: sci-vector-illustrator
description: >-
  Design, assemble, and export publication-grade, 100% Zero-GenAI deterministic scientific overview figures,
  review schematics, mechanistic cascades, Taiji/Bagua closed-loop wheels, panoramic compasses,
  multiscale hierarchies, and Graphical Abstracts / TOC graphics for top-tier journals
  (Nature Reviews, Science, Chem. Soc. Rev., Journal of Energy Chemistry, Joule, Chem. Rev., Adv. Mater., or any custom venue).
  Combines strict Adobe Illustrator SVG 1.1 vector templates (calibrated to print pt / Word 5-hao typography
  with zero missing glyphs) and deterministic pure-code 3D/vector scientific assets into editable SVG, Vector PDF, and 600 DPI LZW TIFF.
---

# Scientific Hybrid-Vector Illustrator (`sci-vector-illustrator`)

Use this skill whenever the user asks to design, redraw, or optimize a **scientific review overview figure**, **Graphical Abstract / TOC**, **mechanistic pathway**, **Taiji/Bagua closed-loop wheel**, **panoramic compass**, **multiscale framework**, or **AI4Science roadmap** that must be **natively editable in Adobe Illustrator (or PowerPoint)** and **100% compliant with strict publisher anti-GenAI policies** (*Nature*, *Science*, Elsevier/*JEC*, Cell Press/*Joule*, RSC, ACS, Wiley).

## Core Doctrine: 100% Deterministic Code Rendering (Zero-GenAI)

Major publishers restrict or prohibit black-box text-to-image diffusion outputs due to copyright ambiguity and scientific hallucination, while **explicitly permitting deterministic, reproducible code-driven graphics**.

Final deliverables and the Reusable 3D Asset Vault MUST NEVER contain text-to-image diffusion pixels:
1. **Pure Vector Base (`*_Template.svg`)**: Built via [`scripts/svg_engine.py`](./scripts/svg_engine.py) or [`scripts/archetype_generators.py`](./scripts/archetype_generators.py). Holds all frames, gradients, arrows, `sci_text()` chemical/math labels, and `assert`-verified quantitative charts.
2. **100% Deterministic Pure-Code 3D/Vector Sub-Assets (`procedural_3d` / `pure_vector` / `cc0_or_lab`)**:
   - Retrieved first from the Reusable 3D Asset Vault (auto-resolved via `SCI_VECTOR_VAULT`, bundled `asset_vault/`, or `E:\反重力工作区\科研3D素材库`; managed by [`scripts/vault_manager.py`](./scripts/vault_manager.py)).
   - Missing 3D icons, porous monoliths, biological motifs, reactors, molecular lattices, neural networks, and 2D contour maps are deterministically generated via Python code ([`scripts/procedural_3d_library.py`](./scripts/procedural_3d_library.py)).
3. **Automated Assembly, Provenance Certificate & Print Export**: [`scripts/assemble_and_export.py`](./scripts/assemble_and_export.py) blocks any `ai_render` asset, writes `*_PROVENANCE_CERTIFICATE.txt` alongside `*_Final.svg`, and exports Vector `.pdf` + `600 DPI .png` + `600 DPI RGB LZW .tif`.

---

## Dual-Mode Adaptive Execution Workflow

### Mode A — Fast-Track One-Shot Mode (需求明确时直接一键出终稿)
Use when the user specifies the target archetype/layout and content modules:
1. Select journal preset from [`references/journal_specs.md`](./references/journal_specs.md) (for unlisted journals, run one `search_web` lookup for `<Journal> author guidelines figure width graphical abstract dimensions` and pass `make_custom_spec(...)`).
2. Search the Asset Vault via [`scripts/vault_manager.py`](./scripts/vault_manager.py) for matching pure-code 3D assets.
3. Write deterministic Python generators (following [`scripts/procedural_3d_library.py`](./scripts/procedural_3d_library.py) and [`references/asset_style_bible.md`](./references/asset_style_bible.md)) for any missing icons, render at `1024×1024`, visually inspect, and ingest reusable icons into the Vault (`--source procedural_3d`).
4. Generate `*_Template.svg`, run `assemble_and_export.py`, **visually inspect `_preview_*_Final.png` via `read_file`**, fix any micro-overlap, and deliver `*_Final.svg` + `.pdf` + `600 DPI .tif` + `*_PROVENANCE_CERTIFICATE.txt`.

### Mode B — Prototype-First Two-Stage Mode (开放式总览图 / 新论文 Fig. 1 先对齐再精装)
Use when the user provides a manuscript/topic without locking a layout:
1. Extract exact terminology, reaction conditions, control rules, and table counts from the manuscript.
2. Propose 2–3 best-fitting archetypes from [`references/layout_archetypes.md`](./references/layout_archetypes.md) for user selection.
3. Once locked, execute Steps 2–4 of Mode A.

---

## Five Non-Negotiable Quality Gates

1. **Gate 1 — Zero-GenAI Provenance Gate**: Every embedded asset must originate from deterministic Python/SVG code (`procedural_3d` / `pure_vector`) or verified author/CC0 material (`cc0_or_lab`). Keep generator `.py` scripts inside the figure output folder for peer-review reproducibility.
2. **Gate 2 — Strict Adobe Illustrator SVG 1.1 & Windows `Arial` Glyph Gate** ([`references/illustrator_svg11_checklist.md`](./references/illustrator_svg11_checklist.md)):
   - **ZERO `<filter>` / `<feDropShadow>`** in final `.svg` (use native offset semi-transparent vector shapes).
   - **ZERO `<clipPath>`** in final `.svg` (circular slots use `data-shape="circle"` 2× alpha-masked PNGs).
   - **100% `xlink:href`** on `<textPath>` and `<image>` (never bare `href`).
   - **100% Windows `Arial` TTF Verified**: Pass all text through `sci_text()` (`"CO_{2} → CO / CH_{4} / C_{2}^{+}"`, `"g_{cat}^{−1}"`, `"^{13}CO_{2}"`), verified automatically against `arial.ttf` & `arialbd.ttf`. Pass `ppt_friendly=True` when native PowerPoint shape conversion is requested.
3. **Gate 3 — Print-Calibrated Typography (Word 五号 `10.5 pt` Scale)**:
   - Corner/Main headlines: `9.5–11.0 pt` bold (`34–39` units at `10 units/mm`).
   - Sector/Card banners: `8.5–10.2 pt` bold (`30–36` units, single-line preferred).
   - Widget captions & bullets: `7.0–8.2 pt` bold (`25–29` units). Floor `≥ 6.0 pt` (`21` units).
4. **Gate 4 — Quantitative & Scientific Rigor Gate**:
   - Hard `assert actual == expected` on every statistical waffle/bar chart;
   - Zero fabricated tick numbers on 2D contour/BO maps (axes `ΔT`, `D_{eff}` drawn in pure vector SVG);
   - Exact physical symbols (`hν` with `U+03BD`, `C_{2}^{+}` vs `C_{2}*`, minus `−` `U+2212`).
5. **Gate 5 — Mandatory Visual Render & Zero-Collision Audit**:
   - Always inspect `_preview_*_Final.png` with `read_file` before replying; confirm 0 truncated `<textPath>` strings, 0 overlapping labels/icons, and 0 white-box fringes over gradient backgrounds.

---

## Quick CLI Commands

```powershell
# 1. Search or list 100% Zero-GenAI assets in the Vault
python scripts/vault_manager.py list
python scripts/vault_manager.py search "leaf furnace CO2 porous"

# 2. Ingest a newly coded deterministic 3D asset into the Vault
python scripts/vault_manager.py ingest ./assets/flow_cell.png --id flow_electrolyzer_3d --cat reactors_synthesis --zh "流动池电解反应器" --en "3D Flow-Cell Electrolyzer" --tags "flow,electrolyzer,reactor" --source procedural_3d

# 3. Assemble *_Template.svg -> *_Final.svg + Provenance Certificate + PDF + 600 DPI LZW TIFF
python scripts/assemble_and_export.py "./Fig1_Template.svg" --dpi 600
```

## Detailed References
- [`references/journal_specs.md`](./references/journal_specs.md) — Publisher dimensions, TOC ratios & `pt`/五号 conversion table
- [`references/layout_archetypes.md`](./references/layout_archetypes.md) — 7 top-tier review layout archetypes & Python recipes
- [`references/asset_style_bible.md`](./references/asset_style_bible.md) — Deterministic pure-code 3D/vector rendering recipes
- [`references/illustrator_svg11_checklist.md`](./references/illustrator_svg11_checklist.md) — Strict SVG 1.1 & Windows Arial rules
