# Deterministic Pure-Code 3D & Vector Asset Style Bible (100% Zero-GenAI)

To guarantee **100% publisher compliance across *Nature*, *Science*, Elsevier (*JEC*), Cell Press (*Joule* GA), RSC, ACS, and Wiley** with **zero Generative-AI image copyright or disclosure risk**, all formal sub-assets in `assets/` and the Asset Vault are created via **deterministic code rendering** (`source_type="procedural_3d"`, `"pure_vector"`, or verified `"cc0_or_lab"`).

---

## 1. Vault-First Reuse

Always query the Asset Vault before writing new asset code:
```bash
python scripts/vault_manager.py search "<english and chinese keywords>"
```

---

## 2. Four Deterministic Pure-Code Rendering Techniques

Choose the deterministic technique best suited to the scientific object (reference implementations in [`scripts/procedural_3d_library.py`](../scripts/procedural_3d_library.py)):

### Technique A: 2× Supersampled `numpy` Isometric 3D Ray/UV Projection
- **Best For**: 3D porous carbon/oxide monoliths, natural wood grain cubes, 3D infrared thermal-gradient catalyst blocks, layered perovskite/zeolite crystals.
- **How it works**: Solve exact 2×2 isometric face UV coordinates (`top`, `left`, `right`) on a `2048×2048` float grid, apply mathematical procedural textures (concentric growth rings, multi-scale recessed circular/Voronoi pore cavities with dark inner walls + bright rim highlights, or `matplotlib` `turbo` thermal fields), add edge bevels, and downsample with `Image.Resampling.LANCZOS` to `1024×1024`.

### Technique B: 3D Fibonacci-Sphere Phong + Z-Sorted Geometry (`numpy` + `PIL`)
- **Best For**: Pollen/spore microspheres, core–shell nanoparticles, hollow mesoporous spheres, plasmonic metal nanospheres.
- **How it works**: Compute surface normals $(n_x, n_y, n_z)$ analytically on a sphere, evaluate Phong diffuse + specular + rim lighting with upper-left-front light $\mathbf{L}=(-0.42, -0.52, 0.74)$, and render radial spikes/ligands sorted strictly back-to-front by $z$.

### Technique C: Mathematical Bézier + Multi-Stop Gradient 3D SVG Scenes (`procedural_3d_library.py`)
- **Best For**: Botanical leaves (`gen_pure_code_leaf`), iridescent butterfly wings (`gen_pure_code_butterfly_wing`), diatom biosilica shells, laboratory muffle furnaces/flow reactors, stacked nanosheets with magnifying lens, cutaway pore diffusion channels, atomic catalyst lattices with ball-and-stick molecules, 3D glossy neural networks, and luminous central medallions (`gen_pure_code_pearl_biovein_core`).
- **Important Subtlety**:
  - When rendering a standalone `1024×1024` white-background icon PNG via headless Chrome, **DO NOT put grey outer `<feDropShadow>` on the exterior silhouette** if the icon will be placed over colored sector gradients! Keep exterior silhouettes crisp on pure `#FFFFFF` so BFS exterior-white flood-fill leaves zero grey halo.
  - Full-bleed circular central cores (`center.png`) CAN freely use `<feGaussianBlur>` for soft sunbeams because the entire circle is retained inside a 2× anti-aliased circular alpha mask.

### Technique D: Exact Computational Plots (`matplotlib`, Zero Text)
- **Best For**: 2D Bayesian optimization response surfaces, DFT free-energy surfaces, volcano plots, FDTD electric-field maps.
- **Rule**: Always render with `ax.set_axis_off()` and `pad_inches=0` at `1024×1024` (zero raster tick labels or colorbars!), then draw crisp vector border frames and `sci_text()` axis titles (`ΔT`, `D_{eff}`) in `SVGEngine`.

---

## 3. Unified Studio Visual Rules

1. **Consistent Lighting**: Upper-left 45° studio key light across every icon in the same figure.
2. **Canvas & Margin**: `1024 × 1024 px`, pure `#FFFFFF` background, ~10–12% clean white margin on all 4 sides so nothing clips.
3. **Zero Raster Text**: Never draw text, formulas, or numbers inside raster PNG icons — 100% of typography belongs in the Strict SVG 1.1 vector template.
4. **Reproducibility Archive**: Keep the generator `.py` script inside the project's figure folder alongside `*_PROVENANCE_CERTIFICATE.txt` so every pixel can be regenerated deterministically if requested during peer review.
