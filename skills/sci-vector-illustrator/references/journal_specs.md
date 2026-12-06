# Journal Specifications & Print Typography Calibration

## 1. Built-In Publisher Presets (`JOURNAL_PRESETS` in `scripts/svg_engine.py`)

| Preset Key | Publisher / Representative Journals | Physical Size (`W × H`) | Aspect / Type | Recommended Print Font Scale | Export Spec |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `jec_double` | **Elsevier** (*J. Energy Chem.*, *Appl. Catal. B*, *Chem. Eng. J.*) | `180 × 135 mm` | `4:3` Double-Column | Title `10.8 pt` (五号), Band `10.2 pt`, Caption `7.5–8 pt`, Min `6.5 pt` | PDF + `600 DPI` RGB LZW TIFF (`4252 × 3189 px`) |
| `jec_single` | **Elsevier** Single-Column | `90 × 75 mm` | Single-Column | Title `9.5 pt`, Header `9.0 pt`, Caption `7.5 pt`, Min `6.5 pt` | PDF + `600 DPI` LZW TIFF |
| `elsevier_ga` | **Elsevier Graphical Abstract** (*JEC*, ScienceDirect banner) | `200 × 80 mm` | Strict **`2.5:1`** Wide Banner | Title `11.5 pt`, Header `10.5 pt`, Caption `8.5 pt` | `≥ 1328 × 531 px` (`≥ 300 DPI` TIFF/PDF) |
| `nature_double` | **Nature Portfolio** (*Nature Reviews*, *Nat. Energy*, *Nat. Catal.*) | `183 × 137 mm` | Double-Column (max H `247 mm`) | Panel labels **`8 pt` bold lowercase (`a`, `b`, `c`)**; headers `9.5 pt`; labels `6.5–7.5 pt` | Vector PDF / EPS + `600 DPI` TIFF |
| `nature_1_5col` | **Nature Portfolio** 1.5-Column | `130 × 100 mm` | `120–136 mm` width | Panel `8 pt` bold lowercase; body `6.5–7.5 pt` | Vector PDF |
| `nature_single` | **Nature Portfolio** Single-Column | `89 × 75 mm` | `88–90 mm` width | Panel `8 pt` bold lowercase; body `6.0–7.0 pt` | Vector PDF |
| `rsc_double` | **RSC** (*Chem. Soc. Rev.*, *Energy Environ. Sci.*, *JMCA*) | `178 × 133.5 mm` | Double-Column (`17.1–17.8 cm`) | Headers `9.8 pt`, Captions `7.5 pt`, Standard scheme `7 pt` | Vector PDF + `600 DPI` TIFF |
| `rsc_toc` | **RSC TOC Graphic** (*Chem. Soc. Rev.*) | `80 × 40 mm` | Strict **`2:1`** (`8 × 4 cm` max) | Minimal text (`7–8.5 pt`), key labels only, zero title repetition | `600 DPI` TIFF (`1890 × 945 px`) |
| `cell_double` | **Cell Press** (*Joule*, *Chem*, *Matter*) | `174 × 130.5 mm` | Double-Column (`174 mm`) | Arial `8–10.8 pt`, Min `6.5 pt` | Vector PDF + `600 DPI` TIFF |
| `cell_ga` | **Cell Press Graphical Abstract** (*Joule*, *Chem*) | `150 × 150 mm` | Strict **`1:1` Square** | Arial `8–12 pt`, clean self-explanatory flow | `≥ 1200 × 1200 px` (`300–600 DPI` TIFF/PDF) |
| `acs_double` | **ACS** (*Chem. Rev.*, *JACS*, *ACS Catal.*, *ACS Nano*) | `177.8 × 133 mm` | Double-Column (`7.0 in`) | Arial/Helvetica `7.5–10.5 pt`, line width `≥ 0.5 pt` | Vector PDF / RGB EPS / TIFF |
| `acs_toc` | **ACS TOC Graphic** | `82.5 × 44.5 mm` | **`3.25 × 1.75 in`** (`~1.85:1`) | Arial `6–8.5 pt`, minimal text | `≥ 300 DPI` TIFF (`975 × 525 px` @ 300 dpi) |
| `wiley_double` | **Wiley-VCH** (*Adv. Mater.*, *Angew. Chem.*, *Adv. Energy Mater.*) | `175 × 131 mm` | Double-Column (`170–175 mm`) | Arial/Helvetica `7.5–10.5 pt`, Min `6.5 pt` | Vector PDF + `600 DPI` TIFF |
| `wiley_toc_sq` | **Wiley Square ToC** | `55 × 50 mm` | **`1.1:1`** Block | Arial `6.5–8 pt`, vibrant high-contrast visual | `600 DPI` TIFF (`1299 × 1181 px`) |
| `wiley_toc_wide`| **Wiley Wide ToC** | `110 × 20 mm` | **`5.5:1`** Ribbon | Arial `6.5–8 pt` | `600 DPI` TIFF |

---

## 2. Dynamic Protocol for Any Other Journal (自适应新期刊流程)

Whenever the user names a journal not listed above (e.g., *Science*, *PNAS*, *National Science Review*, *Nano-Micro Letters*, *Chinese Journal of Catalysis*, *SusMat*):

1. Run a targeted web search: `"<Journal Name>" "author guidelines" figure width single double column "graphical abstract" dimensions`.
2. Extract:
   - Single / Double column width in `mm` (or convert `inches × 25.4`);
   - Graphical abstract / TOC width × height or pixel ratio;
   - Required sans-serif font (`Arial` strongly preferred on Windows so glyph validation runs cleanly against `C:\Windows\Fonts\arial.ttf`) and minimum font size (`pt`).
3. Instantiate `make_custom_spec(width_mm=..., height_mm=..., publisher=..., min_pt=..., dpi=600)` in `svg_engine.py`.

---

## 3. Physical `pt` ↔ Chinese Font Size ↔ SVG Units (`10 units = 1 mm`)

On a standard `10×` precision canvas (`viewBox_W = 10 × width_mm`):
$$\text{SVG font-size} = \text{pt} \times 0.35278 \times 10 = \text{pt} \times 3.528$$

| Chinese Word Size | Physical `pt` | SVG Units (`scale=10`) | Recommended Role in Double-Column Review Figure |
| :--- | :--- | :--- | :--- |
| 小四 | `12.0 pt` | `42.3` | Main figure banner title (if used) |
| **五号 (Target Anchor)** | **`10.5 pt`** | **`37.0`** | **Corner headlines (`36–38`) & outer wheel sector titles (`35–37`)** |
| **小五** | **`9.0 pt`** | **`31.8`** | **Card titles, pipeline stage banners (`30–33`)** |
| **六号** | **`7.5 pt`** | **`26.5`** | **3D widget captions & corner bullet takeaways (`25–28`)** |
| 七号 (Minimum Floor) | `6.0–6.5 pt` | `21.2–22.9` | Axis symbols (`ΔT`, `D_eff`), waffle legends (`18–23`), center ring rim text |
| *Below 5.5 pt* | `< 5.5 pt` | `< 19.0` | **FORBIDDEN** on double-column figures (unreadable in print; trim word count instead!) |
