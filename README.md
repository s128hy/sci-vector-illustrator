# Sci-Vector-Illustrator | 科研顶刊零 AI 混合矢量绘图技能包

**一款面向 *Nature Reviews*、*Science*、*Chem. Soc. Rev.*、*J. Energy Chem.*、*Joule* 等顶刊综述与图文摘要（TOC / Graphical Abstract）的 100% 零文生图（Zero-GenAI）确定性混合矢量绘图 Agent Skill 与可复用 3D 科学素材库。**  
**A publication-grade, 100% Zero-GenAI deterministic hybrid-vector scientific illustration Agent Skill & reusable procedural 3D asset vault for premier journals.**

---

## 视觉预览 | Visual Previews

### 1. 端到端实测样张：太极双鱼协同核 + 6 扇区顺时针闭环总览图 | End-to-End Demo: Taiji/Bagua 6-Sector Closed-Loop Overview
![Taiji Bagua Closed-Loop Overview Demo](./docs/images/demo_taiji_overview.png)

### 2. 内置 100% 纯代码零 AI 3D 科学素材库（首批 16 件） | Bundled Zero-GenAI Procedural 3D Asset Vault (16 Curated Assets)
![Zero-GenAI Procedural 3D Scientific Asset Vault](./docs/images/vault_gallery.png)

---

## 为什么做这个项目？ | Why `sci-vector-illustrator`?

### 中文说明
在撰写顶刊综述（Review）或制作图文摘要（Graphical Abstract）时，直接用文生图模型“抽卡”存在三大致命痛点：**① 化学上下标乱码与统计格数造假；② 位图无法在 Adobe Illustrator 中分层精修；③ 违反 *Nature*、*Science*、Elsevier/Cell Press 等出版社对文生图（Generative AI Images）的版权与合规禁令。**

`sci-vector-illustrator` 采用 **「严格 SVG 1.1 纯矢量排版底座 + 100% 纯代码确定性 3D/2D 科学元件 + 自动视觉碰撞巡检」** 架构：
- **100% 零文生图合规（Zero-GenAI Provenance）**：所有小物件均由确定性 Python 几何/光影算法（`NumPy` 等轴测光线投影、斐波那契球面 Phong 着色、分形叶脉/多级蜂窝贝塞尔场景、`Matplotlib` 响应曲面）生成，自动签发 `*_PROVENANCE_CERTIFICATE.txt` 血统证书，版权 100% 归作者，无需写 AI 图像披露声明。
- **Adobe Illustrator 零报错直开（Strict SVG 1.1）**：彻底剔除会导致 AI 图层消失的 `<filter>`/`<feDropShadow>`、导致弧形字飞到左上角的裸 `href`、触发剪贴警告的 `<clipPath>`，并自动扫描 Windows `arial.ttf` 字库将 `CO_{2}`、`C_{2}^{+}`、`g_{cat}^{−1}`、`^{13}CO_{2}` 转为纯 ASCII 零漂移 `<tspan dy>`，杜绝化学式变 `[□]` 方框。
- **五号字（`10.5 pt`）实寸物理字号校准**：内置 **15 套六大出版集团单/双栏与 TOC 预设**及陌生期刊自适应接口，告别“屏幕看很大、打印糊一团”。
- **7 大顶刊高频构图开箱即用**：对角全景罗盘（Compass Wheel）、太极双鱼闭环（Taiji/Bagua Loop）、线性/S 型因果管道（Linear/S-Curve）、跨尺度分层架构（Multiscale Tiers）、2×2 对比审计矩阵（Quadrant Matrix）、星系发散 TOC（Hub-and-Spoke）、AI4Science 闭环飞轮（Active-Learning Flywheel）。

### English Overview
End-to-end text-to-image generators hallucinate chemical formulas (`C2*` vs `C2+`), fabricate literature counts, produce uneditable rasters, and violate strict publisher bans on generative AI artwork (*Nature* Portfolio, *Science*, Elsevier/Cell Press Graphical Abstracts).

`sci-vector-illustrator` solves this by decoupling **deterministic code-rendered 3D scientific assets** from **Strict SVG 1.1 vector typography & quantitative charts**:
- **100% Zero-GenAI Compliance**: Sub-assets are deterministically computed via Python (`numpy`, `Pillow`, `matplotlib`, mathematical Bézier/gradient geometry) with hard provenance gates blocking `ai_render` diffusion pixels and auto-generating `*_PROVENANCE_CERTIFICATE.txt`.
- **Zero-Popup Adobe Illustrator & PowerPoint SVG 1.1**: Zero `<filter>`, zero `<clipPath>`, strict `xlink:href`, automatic `arial.ttf` glyph verification via `sci_text()`, plus `ppt_friendly=True` mode for native PowerPoint shape conversion.
- **Print-Calibrated Typography & 15 Publisher Presets**: Built-in specs for Elsevier (*JEC*), Cell Press (*Joule*), *Nature Reviews*, RSC (*Chem. Soc. Rev.*), ACS (*Chem. Rev.*), and Wiley (*Adv. Mater.*), calibrated to `7–10.8 pt` (Chinese Word 5-hao) physical print legibility.

---

## 目录结构 | Repository Structure

```text
sci-vector-illustrator-repo/
├── install.ps1                                   # Windows 一键安装同步脚本 | One-click installer
├── requirements.txt                              # Python 依赖 | Dependencies (Pillow, numpy, matplotlib)
├── asset_vault/                                  # 16 件纯代码零 AI 科研 3D 素材库 | Bundled Zero-GenAI Vault
│   ├── catalog.json                              # 双语元数据与血统索引 | Portable bilingual catalog
│   ├── VAULT_GALLERY.png                         # 素材库可视化总览图 | Visual index sheet
│   └── 01_生物原型_BioPrototypes/ ... 07_.../
├── docs/images/                                  # README 预览样张 | Documentation previews
└── skills/sci-vector-illustrator/                # 核心 Agent Skill 包 | Core Agent Skill package
    ├── SKILL.md                                  # 主控工作流与五大质量门禁 | Master workflow & 5 gates
    ├── scripts/
    │   ├── svg_engine.py                         # Strict SVG 1.1 引擎 + sci_text() + 15 期刊预设 + TTF 校验
    │   ├── archetype_generators.py               # 7 大顶刊构图模板生成器 | 7 top-journal layout generators
    │   ├── procedural_3d_library.py              # 100% 纯代码确定性 3D/矢量元件渲染库
    │   ├── assemble_and_export.py                # 一键拼装 + 零 AI 校验 + 矢量 PDF / 600 DPI LZW TIFF 导出
    │   └── vault_manager.py                      # 素材库检索、归档与可视化图册管理 CLI
    ├── references/
    │   ├── journal_specs.md                      # 六大出版社尺寸、TOC 比例与 pt/五号字换算手册
    │   ├── layout_archetypes.md                  # 7 大构图选型指南与 Python 调用示例
    │   ├── asset_style_bible.md                  # 纯代码确定性 3D 四大渲染技法手册
    │   └── illustrator_svg11_checklist.md        # Adobe Illustrator & PowerPoint 零报错避坑清单
    └── examples/
        └── demo_taiji_and_archetypes.py          # 全套 7 模板端到端回归自检脚本
```

---

## 快速安装与验证 | Quick Installation & Verification

### 1. 安装依赖与部署 Skill | Install Dependencies & Skill

```powershell
# 1. 安装基础科学绘图依赖 (或使用你现有的科研虚拟环境)
pip install -r requirements.txt

# 2. 一键安装到全局 Antigravity / Agent Skills 目录（含内置素材库）
.\install.ps1

# 可选：同时指定自定义全局素材库路径与工作区路径
.\install.ps1 -VaultDir "E:\反重力工作区\科研3D素材库" -WorkspaceDir "E:\反重力工作区"
```

### 2. 运行端到端自检 | Run End-to-End Verification

```powershell
python .\skills\sci-vector-illustrator\scripts\vault_manager.py list
python .\skills\sci-vector-illustrator\examples\demo_taiji_and_archetypes.py
```

---

## 日常对话调用示例 | Usage Examples in Chat

安装完成后，在任意工作区直接用自然语言描述需求即可自动触发：

- **一键直出模式（Fast-Track Mode）**：
  > “帮我按 *Nature Energy* 双栏标准画一张跨尺度多级分层结构图（`mm–cm` 反应器、`nm–μm` 介孔通道、`Å–nm` 原子活性位点），优先复用素材库里的纯代码 3D 元件，导出 Adobe Illustrator 可编辑 SVG 和 600 DPI TIFF。”
- **两阶段对齐模式（Prototype-First Mode）**：
  > “阅读这篇综述初稿，帮我设计 Fig. 1 总览图（或 *Joule* 1:1 Graphical Abstract），先结合论文逻辑推荐 2–3 套最合适的构图方案供我和导师确认，定稿后再生成全套零 AI 矢量文件。”
