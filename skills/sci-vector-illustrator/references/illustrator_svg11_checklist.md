# Adobe Illustrator & PowerPoint Strict SVG 1.1 Compatibility Checklist

Every rule below was proven through real-world Adobe Illustrator testing on Windows. Violating even ONE rule will cause broken imports or popup errors in Illustrator.

---

## 1. Why Browser-Valid SVG 2.0 Breaks in Adobe Illustrator

| Symptom in Adobe Illustrator | Root Cause in SVG Code | Mandatory Strict SVG 1.1 Solution |
| :--- | :--- | :--- |
| **Entire colored rings, cards, or hubs completely vanish** | Group or shape has `filter="url(#shadow)"` using `<feDropShadow>` or `<feGaussianBlur>` | **Delete all `<filter>` tags.** Draw soft drop shadows as native offset vector shapes (`fill="#0F172A" fill-opacity="0.055"` shifted by `dx=+3, dy=+5`). |
| **All curved `<textPath>` titles pile up at `(0, 0)` top-left corner** | `<textPath href="#tp_1">` uses bare SVG 2.0 `href` without `xlink:` | Declare `xmlns:xlink="http://www.w3.org/1999/xlink"` on `<svg version="1.1">` and ALWAYS write **`<textPath xlink:href="#tp_1">`** and **`<image xlink:href="data:...">`** (never bare `href=`). |
| **Popup `"往返至 Tiny 时剪贴将丢失"` (Clipping lost on roundtrip to Tiny)** | Circular center slot uses `<clipPath id="clip_c">` + `clip-path="url(#clip_c)"` | **Delete all `<clipPath>` tags.** Mark circular slots `data-shape="circle"` so `assemble_and_export.py` applies a 2× supersampled circular alpha mask directly to the embedded PNG! |
| **Popup `"Arial: 某些替代字形不可用"` + `[□]` tofu boxes in `CO₂`, `CH₄`, `C₂⁺`, `g⁻¹`** | Windows `C:\Windows\Fonts\arial.ttf` **does NOT contain** Unicode `₂` (`U+2082`), `₄` (`U+2084`), `⁺` (`U+207A`), `⁻` (`U+207B`)! Browsers silently substitute Cambria/Segoe; Illustrator renders `[□]`. | **Never emit Unicode `₀–₉`, `₊`, `₋`, `⁺`, `⁻` in SVG text.** Always pass strings through `sci_text()` in `svg_engine.py`, which outputs pure ASCII `0-9`, `+`, `−` (`U+2212`, which IS in Arial!) inside zero-sum `<tspan dy="...">`. |
| **Popup `"Missing Fonts: Helvetica / Liberation Sans"`** | `font-family="Arial, Helvetica, 'Liberation Sans', sans-serif"` | Illustrator parses the whole fallback string as a literal font name on Windows! Always write **`font-family="Arial"`** (single exact installed font name). |
| **Arrowheads resize weirdly or vanish when ungrouping in AI / PPT** | SVG `<marker>` definitions on `<line>` / `<path>` | Prefer `SVGEngine.straight_arrow()` and `SVGEngine.tangent_arrow()`, which emit explicit `<line>` + `<polygon>` arrowheads that scale 100% predictably in Illustrator and PowerPoint. |

---

## 2. Verified Safe Non-ASCII Symbols in Windows `arial.ttf` & `arialbd.ttf`

Tested directly against Windows `arial.ttf` & `arialbd.ttf` `cmap` tables:
- **SAFE (`True` in both Regular & Bold)**:
  - Greek: `Δ` (`U+0394`), `ν` (`U+03BD`), `μ` (`U+03BC`), `α`, `β`, `γ`, `λ`, `θ`, `π`, `σ`, `ω`, `Ω`
  - Math & Arrows: `→` (`U+2192`), `←` (`U+2190`), `↔` (`U+2194`), `−` (`U+2212` true minus), `±` (`U+00B1`), `×` (`U+00D7`), `≈` (`U+2248`), `≤` (`U+2264`), `≥` (`U+2265`), `∞` (`U+221E`)
  - Punctuation & Accents: `–` (`U+2013` en-dash), `—` (`U+2014` em-dash), `·` (`U+00B7` middle dot), `•` (`U+2022` bullet), `ŷ` (`U+0177`), `Å` (`U+00C5`), `°` (`U+00B0`)
- **UNSAFE (`False` in Windows Arial — auto-converted by `sci_text()`)**:
  - All Unicode subscripts `₀₁₂₃₄₅₆₇₈₉₊₋₌₍₎` (`U+2080–U+208E`)
  - Unicode superscripts `⁰⁴⁵⁶⁷⁸⁹⁺⁻⁼⁽⁾` (`U+2070, U+2074–U+207E`)

---

## 3. PowerPoint ("Insert SVG → Convert to Shape") Compatibility Notes

If the user explicitly wants to edit the vector base inside **Microsoft PowerPoint** rather than Adobe Illustrator:
- Pass `ppt_friendly=True` to `SVGEngine` / `archetype_generators.py`.
- PowerPoint ignores `<textPath>` curvature when converting an SVG to native Office shapes; `ppt_friendly=True` automatically replaces curved `<textPath>` headers with clean horizontal text banners so 1-click "Convert to Shape" in PowerPoint preserves every label in place.
