"""
vault_manager.py — Portable Reusable 3D Scientific Asset Vault Manager (100% Zero-GenAI).

Vault path auto-resolution order:
  1. Environment variable `SCI_VECTOR_VAULT`
  2. Bundled `<repo_root>/asset_vault` (when running inside cloned git repo)
  3. Bundled `<skill_dir>/asset_vault` (when installed standalone with vault)
  4. `E:/反重力工作区/科研3D素材库` (if present on local workstation) or `~/sci-vector-vault`
"""

from __future__ import annotations

import argparse
import json
import math
import os
import shutil
from datetime import datetime
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFont


def resolve_vault_root() -> Path:
    env_p = os.environ.get("SCI_VECTOR_VAULT")
    if env_p:
        return Path(env_p).expanduser().resolve()
    here = Path(__file__).resolve()
    # Check <repo_root>/asset_vault (scripts -> sci-vector-illustrator -> skills -> repo_root)
    repo_vault = here.parents[3] / "asset_vault"
    if repo_vault.exists():
        return repo_vault
    skill_vault = here.parents[1] / "asset_vault"
    if skill_vault.exists():
        return skill_vault
    local_e = Path(r"E:\反重力工作区\科研3D素材库")
    if local_e.exists():
        return local_e
    return Path.home() / "sci-vector-vault"


VAULT_ROOT = resolve_vault_root()

CATEGORIES = {
    "bio_prototypes": "01_生物原型_BioPrototypes",
    "reactors_synthesis": "02_反应器与制备_Reactors",
    "porous_nanostructures": "03_多孔与纳米结构_Nanostructures",
    "molecules_catalysis": "04_分子与表面催化_Catalysis",
    "light_heat_transport": "05_光热与传质物理_Transport",
    "ml_data_maps": "06_机器学习与优化图_ML_Maps",
    "central_cores": "07_全景中心核_CentralCores",
    "misc": "99_通用科研元件_Misc",
}

ALLOWED_PROVENANCE = ("procedural_3d", "pure_vector", "cc0_or_lab")


def load_catalog(vault_dir: Path = VAULT_ROOT) -> dict:
    cf = vault_dir / "catalog.json"
    if cf.exists():
        return json.loads(cf.read_text(encoding="utf-8"))
    return {"version": "2.0-zero-genai", "updated_at": "", "assets": []}


def save_catalog(cat: dict, vault_dir: Path = VAULT_ROOT) -> None:
    vault_dir.mkdir(parents=True, exist_ok=True)
    for folder in CATEGORIES.values():
        (vault_dir / folder).mkdir(parents=True, exist_ok=True)
    cat.pop("vault_root", None)  # keep catalog.json 100% portable with relative paths only
    cat["updated_at"] = datetime.now().isoformat(timespec="seconds")
    (vault_dir / "catalog.json").write_text(json.dumps(cat, ensure_ascii=False, indent=2), encoding="utf-8")


def ingest_asset(
    src_path: Path,
    asset_id: str,
    category: str,
    zh_name: str,
    en_name: str,
    tags: list[str],
    aliases: list[str] | None = None,
    source_type: str = "procedural_3d",
    shape_hint: str = "rect",
    vault_dir: Path = VAULT_ROOT,
) -> dict:
    if category not in CATEGORIES:
        raise ValueError(f"Invalid category '{category}'. Choose from: {list(CATEGORIES)}")
    if source_type not in ALLOWED_PROVENANCE:
        raise ValueError(
            f"Zero-GenAI Policy Violation: source_type='{source_type}' is blocked from the publication vault! "
            f"Only deterministic/clean sources are allowed: {ALLOWED_PROVENANCE}"
        )
    cat = load_catalog(vault_dir)
    sub_dir = CATEGORIES[category]
    (vault_dir / sub_dir).mkdir(parents=True, exist_ok=True)

    ext = src_path.suffix.lower()
    dst_rel = f"{sub_dir}/{asset_id}{ext}"
    dst_abs = vault_dir / dst_rel
    if src_path.resolve() != dst_abs.resolve():
        shutil.copy2(src_path, dst_abs)

    with Image.open(dst_abs) as im:
        w, h = im.size

    entry = {
        "id": asset_id,
        "category": category,
        "zh_name": zh_name,
        "en_name": en_name,
        "tags": tags,
        "aliases": aliases or [],
        "rel_path": dst_rel,
        "width": w,
        "height": h,
        "source_type": source_type,
        "shape_hint": shape_hint,
        "added_at": datetime.now().strftime("%Y-%m-%d"),
    }

    cat["assets"] = [a for a in cat["assets"] if a["id"] != asset_id]
    cat["assets"].append(entry)
    cat["assets"].sort(key=lambda x: (CATEGORIES.get(x["category"], "99"), x["id"]))
    save_catalog(cat, vault_dir)
    return entry


def search_vault(query: str, vault_dir: Path = VAULT_ROOT) -> list[dict]:
    cat = load_catalog(vault_dir)
    q_tokens = [t.strip().lower() for t in query.replace(",", " ").split() if t.strip()]
    results = []
    for a in cat.get("assets", []):
        haystack = " ".join([
            a["id"], a["category"], a["zh_name"], a["en_name"],
            " ".join(a.get("tags", [])), " ".join(a.get("aliases", [])),
        ]).lower()
        score = sum(1 for tok in q_tokens if tok in haystack)
        if score > 0 or not q_tokens:
            results.append((score, a))
    results.sort(key=lambda t: (-t[0], t[1]["id"]))
    return [a for _, a in results]


def build_gallery_and_readme(vault_dir: Path = VAULT_ROOT) -> None:
    cat = load_catalog(vault_dir)
    assets = cat.get("assets", [])
    if not assets:
        return

    cols = 4
    rows = math.ceil(len(assets) / cols)
    cell_w, cell_h = 320, 360
    sheet = Image.new("RGB", (cols * cell_w, rows * cell_h + 74), (248, 250, 252))
    draw = ImageDraw.Draw(sheet)

    windir = Path(os.environ.get("WINDIR", r"C:\Windows")) / "Fonts"
    try:
        f_hdr = ImageFont.truetype(str(windir / "msyhbd.ttc"), 24)
        f_id = ImageFont.truetype(str(windir / "arialbd.ttf"), 15)
        f_zh = ImageFont.truetype(str(windir / "msyh.ttc"), 15)
    except Exception:
        f_hdr = f_id = f_zh = ImageFont.load_default()

    draw.rectangle([0, 0, cols * cell_w, 60], fill=(15, 23, 42))
    draw.text((24, 15), f"Zero-GenAI Procedural 3D Scientific Asset Vault ({len(assets)} Curated Assets)", fill=(255, 255, 255), font=f_hdr)

    for idx, a in enumerate(assets):
        r_i, c_i = divmod(idx, cols)
        x0 = c_i * cell_w + 16
        y0 = 76 + r_i * cell_h
        img_p = vault_dir / a["rel_path"]
        if img_p.exists():
            im = Image.open(img_p).convert("RGB").resize((cell_w - 32, cell_w - 32), Image.Resampling.LANCZOS)
            sheet.paste(im, (x0, y0))
        draw.rectangle([x0 - 1, y0 - 1, x0 + cell_w - 32, y0 + cell_w - 32], outline=(203, 213, 225), width=2)
        draw.text((x0 + 4, y0 + cell_w - 24), a["id"], fill=(30, 41, 59), font=f_id)
        draw.text((x0 + 4, y0 + cell_w - 3), f"{a['zh_name']} [{a['source_type']}]", fill=(22, 101, 52), font=f_zh)

    sheet.save(vault_dir / "VAULT_GALLERY.png", optimize=True)

    md = [
        "# 科研 3D 纯代码零 AI 素材库 | Zero-GenAI Scientific 3D Asset Vault\n",
        f"- **收录数量 / Total Assets**: `{len(assets)}` (`100% Deterministic Pure-Code / Zero-GenAI`)",
        "- **可视化总览 / Visual Gallery**: [`VAULT_GALLERY.png`](./VAULT_GALLERY.png)\n",
        "| ID | Category | 中文名称 | English Name | Size | Provenance | Relative Path |",
        "| :--- | :--- | :--- | :--- | :--- | :--- | :--- |",
    ]
    for a in assets:
        md.append(
            f"| `{a['id']}` | `{a['category']}` | {a['zh_name']} | {a['en_name']} | "
            f"`{a['width']}×{a['height']}` | `{a['source_type']}` | `{a['rel_path']}` |"
        )
    (vault_dir / "README.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print(f"[OK] Built portable VAULT_GALLERY.png & README.md in {vault_dir} ({len(assets)} assets)")


def rebuild_index_from_existing_files(vault_dir: Path = VAULT_ROOT) -> None:
    """Index the 16 bundled pure-code assets already placed inside vault_dir."""
    defs = [
        ("01_生物原型_BioPrototypes/leaf_green_broad.png", "leaf_green_broad", "bio_prototypes", "翠绿阔叶标本", "Broad Green Plant Leaf", ["leaf", "leaves", "plant", "叶片", "树叶", "植物", "biotemplate"], ["q1_1"], "rect"),
        ("01_生物原型_BioPrototypes/pine_wood_cube.png", "pine_wood_cube", "bio_prototypes", "松木多孔年轮方块", "Pine Wood Porous Cube", ["wood", "timber", "cellulose", "木材", "松木", "木块", "vascular"], ["q1_2"], "rect"),
        ("01_生物原型_BioPrototypes/pollen_spiky_sphere.png", "pollen_spiky_sphere", "bio_prototypes", "金黄刺状花粉微球", "Golden Echinulate Pollen Microsphere", ["pollen", "spore", "microsphere", "花粉", "孢子", "微球"], ["q1_3"], "rect"),
        ("01_生物原型_BioPrototypes/butterfly_wing_silver.png", "butterfly_wing_silver", "bio_prototypes", "珠光银蓝蝴蝶鳞翅", "Iridescent Butterfly Wing Specimen", ["butterfly", "wing", "photonic", "蝴蝶", "蝶翼", "光子晶体"], ["q1_4"], "rect"),
        ("01_生物原型_BioPrototypes/diatom_silica_shell.png", "diatom_silica_shell", "bio_prototypes", "硅藻多孔生物硅壳", "Siliceous Pennate Diatom Frustule", ["diatom", "frustule", "biosilica", "硅藻", "生物硅"], ["q1_5"], "rect"),
        ("02_反应器与制备_Reactors/muffle_furnace_pyrolysis.png", "muffle_furnace_pyrolysis", "reactors_synthesis", "高温马弗炉煅烧热解", "Laboratory Muffle Furnace Pyrolysis", ["furnace", "pyrolysis", "calcination", "马弗炉", "煅烧", "热解"], ["q2_1"], "rect"),
        ("03_多孔与纳米结构_Nanostructures/carbon_porous_cube.png", "carbon_porous_cube", "porous_nanostructures", "暗黑碳化多级多孔块体", "Carbonized Porous Monolith Cube", ["carbon", "porous", "monolith", "scaffold", "多孔碳", "碳块"], ["q2_2"], "rect"),
        ("03_多孔与纳米结构_Nanostructures/nanosheets_magnifier_blue.png", "nanosheets_magnifier_blue", "porous_nanostructures", "多级蓝色纳米片与放大镜", "Layered Porous Nanosheets with Magnifier", ["nanosheet", "hierarchy", "multiscale", "magnifier", "纳米片", "多级孔"], ["q2_3"], "rect"),
        ("05_光热与传质物理_Transport/solar_light_scattering_pillars.png", "solar_light_scattering_pillars", "light_heat_transport", "太阳光多重散射微柱阵", "Solar Light Trapping Micro-Pillar Array", ["light", "solar", "scattering", "photon", "光捕获", "多重散射"], ["q3_1"], "rect"),
        ("05_光热与传质物理_Transport/porous_thermal_heatmap_cube.png", "porous_thermal_heatmap_cube", "light_heat_transport", "多孔催化剂局域热梯度块", "Porous Catalyst Thermal Gradient Cube", ["heat", "photothermal", "temperature", "gradient", "热局域", "光热"], ["q3_2"], "rect"),
        ("05_光热与传质物理_Transport/cutaway_pore_diffusion.png", "cutaway_pore_diffusion", "light_heat_transport", "剖切孔道气体传质流线", "Cutaway Porous Mass Transport Streamlines", ["diffusion", "mass_transport", "pore", "streamline", "传质", "扩散"], ["q3_3"], "rect"),
        ("04_分子与表面催化_Catalysis/atomic_lattice_co2_rxn.png", "atomic_lattice_co2_rxn", "molecules_catalysis", "原子晶格活性位点催化转化", "Atomic Catalyst Lattice Gas Conversion", ["co2", "ch4", "c2", "catalysis", "lattice", "active_site", "催化", "活性位点"], ["q3_4"], "rect"),
        ("06_机器学习与优化图_ML_Maps/neural_network_3d_purple.png", "neural_network_3d_purple", "ml_data_maps", "3D紫蓝多层人工神经网络", "3D Glossy Multilayer Neural Network", ["ml", "neural_network", "surrogate", "ai", "神经网络", "机器学习"], ["q4_1"], "rect"),
        ("06_机器学习与优化图_ML_Maps/bayesian_opt_2d_heatmap.png", "bayesian_opt_2d_heatmap", "ml_data_maps", "2D贝叶斯优化响应曲面图", "2D Bayesian Optimization Contour Surface", ["bo", "bayesian", "heatmap", "contour", "optimization", "贝叶斯优化"], ["q4_2"], "full"),
        ("07_全景中心核_CentralCores/core_pearl_biovein_honeycomb.png", "core_pearl_biovein_honeycomb", "central_cores", "亮白金翠绿叶脉融合蜂窝核", "Luminous Pearl-Gold Bio-Vein & Honeycomb Core", ["center", "core", "bio", "honeycomb", "leaf_vein", "中心核", "叶脉", "蜂窝"], ["center"], "circle"),
        ("07_全景中心核_CentralCores/core_cutaway_porous_microsphere.png", "core_cutaway_porous_microsphere", "central_cores", "深邃金黑剖切多级多孔微球核", "Cutaway Hierarchical Porous Microsphere Core", ["center", "core", "microsphere", "cutaway", "porous", "中心核", "剖切微球"], [], "circle"),
    ]
    save_catalog({"version": "2.0-zero-genai", "updated_at": "", "assets": []}, vault_dir)
    for rel, aid, cat, zh, en, tags, aliases, shint in defs:
        p = vault_dir / rel
        if p.exists():
            ingest_asset(p, aid, cat, zh, en, tags, aliases=aliases, source_type="procedural_3d", shape_hint=shint, vault_dir=vault_dir)
    build_gallery_and_readme(vault_dir)


def main():
    ap = argparse.ArgumentParser(description="Manage the Portable Zero-GenAI 3D Scientific Asset Vault.")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p_s = sub.add_parser("search", help="Search vault by bilingual keywords")
    p_s.add_argument("query", nargs="*", default=[])

    sub.add_parser("list", help="List summary counts by category")
    sub.add_parser("gallery", help="Rebuild VAULT_GALLERY.png and README.md")
    sub.add_parser("rebuild-index", help="Rebuild portable catalog.json from bundled asset files")

    p_in = sub.add_parser("ingest", help="Ingest a new deterministic 3D asset into the vault")
    p_in.add_argument("src", type=Path)
    p_in.add_argument("--id", required=True)
    p_in.add_argument("--cat", required=True, choices=list(CATEGORIES))
    p_in.add_argument("--zh", required=True)
    p_in.add_argument("--en", required=True)
    p_in.add_argument("--tags", default="")
    p_in.add_argument("--source", default="procedural_3d", choices=list(ALLOWED_PROVENANCE))
    p_in.add_argument("--shape", default="rect", choices=["rect", "circle", "full"])

    args = ap.parse_args()
    if args.cmd == "rebuild-index":
        rebuild_index_from_existing_files()
    elif args.cmd == "gallery":
        build_gallery_and_readme()
    elif args.cmd == "list":
        cat = load_catalog()
        by_c: dict[str, int] = {}
        for a in cat.get("assets", []):
            by_c[a["category"]] = by_c.get(a["category"], 0) + 1
        print(f"Vault Root: {VAULT_ROOT} (Total: {len(cat.get('assets', []))} Zero-GenAI assets)")
        for k, folder in CATEGORIES.items():
            print(f"  - {k:24s} ({folder}): {by_c.get(k, 0)}")
    elif args.cmd == "search":
        q = " ".join(args.query)
        hits = search_vault(q)
        print(f"Found {len(hits)} match(es) for '{q}':")
        for a in hits:
            print(f"  [{a['id']}] ({a['category']}) {a['zh_name']} / {a['en_name']} -> {VAULT_ROOT / a['rel_path']}")
    elif args.cmd == "ingest":
        tags = [t.strip() for t in args.tags.split(",") if t.strip()]
        e = ingest_asset(args.src, args.id, args.cat, args.zh, args.en, tags, source_type=args.source, shape_hint=args.shape)
        build_gallery_and_readme()
        print(f"[OK] Ingested '{e['id']}' -> {VAULT_ROOT / e['rel_path']}")


if __name__ == "__main__":
    main()
