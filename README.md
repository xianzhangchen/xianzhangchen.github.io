# Xian-Zhang Chen — academic homepage

Static academic website for [Xian-Zhang Chen](https://xianzhangchen.github.io/). The build writes the research text, figures, publications and articles into HTML. Local JavaScript adds navigation, appearance controls, the electron transport workflow and search.

## Languages and routes

The root opens in English, regardless of browser language. The seven main pages have English and Chinese editions. The language switch keeps the current section when opening the corresponding page.

| Page | English | 中文 |
| --- | --- | --- |
| Home | `/` | `/zh/` |
| Research | `/research.html` | `/zh/research.html` |
| Publications | `/publications.html` | `/zh/publications.html` |
| Resources | `/blog/index.html` | `/zh/blog/index.html` |
| News | `/news.html` | `/zh/news.html` |
| About | `/about.html` | `/zh/about.html` |
| Contact | `/contact.html` | `/zh/contact.html` |

Both Resources indexes link to the same articles under `/blog/<slug>.html`. Each article keeps its original language and permalink. The language switch on an article opens the other language’s Resources index. Publication titles and author lists retain their bibliographic spelling in both editions.

## Local preview

Run these commands from the repository root.

```sh
python3 scripts/build_site.py
python3 scripts/check_site.py
python3 scripts/preview.py --port 8765
```

Open [http://127.0.0.1:8765/](http://127.0.0.1:8765/). The preview server listens only on this computer and blocks hidden paths such as `.git`. Stop it with Ctrl+C. Opening HTML directly with `file://` does not resolve site-root links correctly; use the preview server.

Building requires Python 3.9+ and [Pandoc 3.8.3](https://pandoc.org/installing.html). Pandoc converts Markdown and LaTeX equations into HTML and native MathML. Hosting the generated website requires neither tool, a package manager, nor a backend server.

On Windows, use `python` in place of `python3` if needed. In PowerShell, set `$env:PYTHONUTF8 = "1"` in the current session before building so the Pandoc subprocess handles Chinese text consistently.

## Where to edit

| Content | Source |
| --- | --- |
| Site title, identity, contact details, research themes, education, employment | `data/profile.json` |
| Portrait used on Home and About | `img/xc_pics.jpg` |
| Optional photographic banner | `data/profile.json` → `home_banner` |
| Complete publication records, PDFs, selected work, contributions | `data/publications.json` |
| News and homepage updates | `data/news.json` |
| Notes index, language, summaries and publication state | `blog/posts/index.json` |
| Palette comparison tool | `data/site-appearance.json` |
| Markdown notes | `blog/posts/*.md` |
| Edited HTML article bodies | `content/articles/*.html` |
| Build orchestration, page metadata, articles, news and generated files | `scripts/build_site.py` |
| Header, footer, homepage, biography and contact | `scripts/site_ui.py` |
| Transport animation and workflow | `scripts/device.py`, `scripts/workflow.py`, `assets/workflow.js`, `assets/workflow.css` |
| Selected publication artwork and original figures | `img/publication/selection/`, `img/publication/fig1/` |
| Research articles and player markup | `scripts/research.py`, `assets/research.css` |
| Shared player and controls | `assets/perspectives.js`, `assets/perspectives.css` |
| Animated illustrations | `scripts/{am,mzm,sgm}_scene.py`, `assets/{am,mzm,sgm}-scene.js` |
| Publication records, citation formatter and filters | `scripts/papers_ui.py`, `assets/papers.css`, `assets/papers.js` |
| Resources index | `scripts/resources_ui.py`, `assets/resources.css` |
| Global styling, interactions and appearance | `assets/site.css`, `assets/site.js`, `assets/theme-init.js` |
| CV layouts | `XC-EN-CV/XC-EN-CV.tex`, `XC-CN-CV/XC-CN-CV.tex` |

Edit the sources and rebuild. Commit the generated HTML for direct GitHub Pages hosting with `.nojekyll`. The build also generates the sitemap, bibliography, compatibility pages and legacy data fragments. The checker uses `data/build-manifest.json` to locate generated pages.

Keep each bilingual pair of fields together when editing the profile. Examples include `intro` and `intro_zh`, and the education and employment fields `title` and `title_zh`. For a portrait replacement, check the intrinsic width and height in `scripts/site_ui.py`.

The historical template files under `css/`, `js/`, `bootstrap-3.3.6-dist/` and `single-work.html` sit outside the generated-page checks.

## Research illustrations

The homepage and Research share an interactive schematic of electron transport. Visitors can move the tip with a pointer or arrow keys, pause at any step and follow either feedback loop. The upper path covers characterization and experimental tests. The lower path covers control and device design. The displayed trajectories, maps and curves are illustrative. They do not reproduce measurements or numerical solutions.

Edit bilingual labels, captions, research notes and examples together in `STEPS` in `scripts/workflow.py`. Keep step identifiers consistent with the player in `assets/workflow.js` and the layer styles in `assets/workflow.css`. Keep the static and interactive projections in `scripts/device.py` and `assets/workflow.js` aligned. Check both return routes, manual probe motion, keyboard navigation and reduced motion.

The `research` array in `data/profile.json` controls the order, titles, questions and anchors for Home (`#perspectives`) and Research (`#cases`). The keys `#altermagnets`, `#superconductivity` and `#graphene` connect the workflow to the three cases. Each module supplies a bilingual first frame and stage captions. The player supports pause, chapter selection, left and right arrow keys and an enlarged view. It starts paused when reduced motion is requested.

The altermagnet scene uses the channel directions in [Fig. 1 of the preprint](https://arxiv.org/abs/2603.06487) and the total in-gap conductance. The six Majorana scenes describe a path from an InAs–Al junction to a proposed computing system. The [junction study](https://arxiv.org/abs/2504.20031) concerns the device geometry. The graphene line profiles illustrate the trend in Figs. 8 and 9 of [Phys. Rev. B 107, 085420](https://doi.org/10.1103/PhysRevB.107.085420). For numerical values, consult the paper.

## Add or update publications

Add an object to `data/publications.json`. Keep a stable `id`, a full author array, year, publication status, journal citation, DOI, primary URL and PDF URL. Use a site-root path for local files, for example `/attaches/publications/paper.pdf`. Do not infer acceptance dates or journal details from a preprint.

`selected: true` includes a paper on the homepage. Use `short` and `short_zh` for compact headings, `finding` and `finding_zh` for the result, and `contribution` and `contribution_zh` only for documented personal contributions. Keep `summary` accurate. Optional fields include `code` and `supplement`.

Save the complete first figure from the paper as `img/publication/fig1/<id>.png` and add `fig1_alt` and `fig1_alt_zh`. It appears as the default thumbnail and in the Fig. 1 viewer. If a dedicated illustration exists, specify `image`, `image_alt` and `image_alt_zh` to use it for the thumbnail. The Fig. 1 link still opens the paper figure. For exported slides with blank margins, optional `image_viewbox` and `image_size` set the displayed bounds and the intrinsic pixel dimensions.

The Publications page supports keyword, year and publication-type filters. `bibtex_entry` in `scripts/papers_ui.py` supplies both the individual BibTeX entries and the bibliography download. After editing a record, check its permalink, citation and download links and synchronize both CVs as described below.

## Add a note

Each index entry needs a unique `slug`, title, ISO date, category, tags array, language, excerpt and status.

- `published`: requires `content`, a Markdown or HTML body path relative to the repository.
- `external`: requires an `https://` original article `url`; the generated landing page links to that original.
- `draft`: excluded from public indexes and article generation.

Markdown article sections should start at `##`. Write equations with `$...$` or `$$...$$`; keep code in fenced blocks. HTML body fragments must not include an outer document, scripts or an H1. The site supplies the title, navigation and metadata. Use stable, unique heading IDs for article contents links.

Original URLs such as `blog-post.html?p=...` and the original Vim article URL remain available. The compatibility script accepts only a predefined route table; it never interpolates an arbitrary URL from the query string.

The Resources index highlights the Kwant tutorial. Other notes tagged `BdG` appear together. Update localized display titles and featured descriptions in `scripts/resources_ui.py` as needed.

## News images

Home and News share `data/news.json`. Use a date with the precision supported by the source. Include `title`, `summary`, `title_zh` and `summary_zh` for both languages. Home shows dates and titles for the latest three records. News also includes the summaries and optional images. Set `image` to a site-root path and add an `image_alt` description. Use `image_fit: "cover"` for a photo intended to fill the frame. Leave `image` empty when there is no illustration.

### Note covers

Each entry in `blog/posts/index.json` has a `cover` object:

```json
"cover": { "enabled": true, "src": "", "alt": "" }
```

- Set `enabled` to `false` or leave `src` empty to use the default illustration for a featured item or a text-only listing for a standard note.
- To show an image, set `src` to a site-root image path such as `/img/blog/my-note.jpg`, and give `alt` a concise description.

Add the image file before building; the checker verifies that configured local images exist. Empty `src` values are valid and require no image file.

## Appearance and local fonts

The header has a dark-mode control. Check light and dark appearances for text contrast, diagrams, navigation and article tables. The [palette comparison tool](http://127.0.0.1:8765/appearance.html) remains available by direct URL outside the public navigation. Its palette descriptions and values are in `data/site-appearance.json`. To change the initial palette, set `default_theme` to an existing theme ID and rebuild.

The site serves Cormorant Garamond (regular and italic) and Inter (regular) as local variable WOFF2 files from Fontsource Variable 6.0.1. Both families use the SIL Open Font License. Keep the [Cormorant Garamond license](assets/fonts/cormorant-garamond-LICENSE.txt) and [Inter license](assets/fonts/inter-LICENSE.txt) with the files in `assets/fonts/`.

## Homepage research banner

首页默认显示边缘输运交互示意图。额外的照片横幅默认关闭。需要启用时，在 `data/profile.json` 的 `home_banner` 字段下配置模式、图片和间隔。下面是固定显示一张照片的配置示例。

```json
"home_banner": {
  "enabled": true,
  "src": "/img/research/quantum-materials-banner-v1.jpg",
  "alt": "AI-generated conceptual research image.",
  "mode": "fixed",
  "interval_ms": 6000,
  "slides": [
    { "src": "/img/research/quantum-materials-banner-v1.jpg", "alt": "AI-generated quantum-materials device concept." },
    { "src": "/img/research/quantum-materials-banner-v2.jpg", "alt": "AI-generated graphene device and scanning probe concept." }
  ]
}
```

- `enabled: false` 完全隐藏横幅。
- `mode: "fixed"` 固定显示 `slides[0]`，至少需要一张图。更换固定图片时，修改 `slides[0]`，并同步顶层 `src` 和 `alt`。
- `mode: "carousel"` 按顺序轮播 `slides`，至少需要两张图。
- `interval_ms` 是轮播间隔，单位为毫秒，必须是大于等于 `3000` 的整数；当前 `6000` 表示六秒。
- 每张图片使用本地 `src` 路径，并填写非空的 `alt` 描述。顶层 `src` 和 `alt` 同时用作无 JavaScript 时的首图后备，始终与 `slides[0]` 保持一致。
- 鼠标悬停、键盘焦点进入横幅、页面切到后台或系统请求减少动态效果时，轮播自动暂停。

修改后，在仓库根目录运行以下命令，然后刷新本地预览：

```sh
python3 scripts/build_site.py
```

当前两张图分别展示量子材料测量硬件与扫描探针下的石墨烯器件，均为 AI 生成的研究概念图。来源与生成提示词记录在 [img/research/README.md](img/research/README.md)。

## Synchronize and regenerate CVs

```sh
python3 scripts/sync_cv_data.py
python3 scripts/sync_cv_data.py --check
```

This synchronizes the publication blocks in both TeX files from `data/publications.json`. The surrounding layout, biographical material, employment and contact details are edited in their TeX sources; update those whenever the corresponding profile data changes.

Compile each standalone CV with XeLaTeX from its source directory. Prefer a temporary output directory so auxiliary files stay out of the repository:

```sh
mkdir -p /tmp/xzchen-cv-en /tmp/xzchen-cv-zh
cd XC-EN-CV
xelatex -interaction=nonstopmode -halt-on-error -output-directory=/tmp/xzchen-cv-en XC-EN-CV.tex
xelatex -interaction=nonstopmode -halt-on-error -output-directory=/tmp/xzchen-cv-en XC-EN-CV.tex
cd ../XC-CN-CV
xelatex -interaction=nonstopmode -halt-on-error -output-directory=/tmp/xzchen-cv-zh XC-CN-CV.tex
xelatex -interaction=nonstopmode -halt-on-error -output-directory=/tmp/xzchen-cv-zh XC-CN-CV.tex
```

Inspect every rendered page and extracted text, then copy the verified PDFs to their existing repository paths. Update `profile.updated` when publishing a coordinated content update. Fonts and CV images are retained for reproducibility.

## Checks and publishing

```sh
python3 scripts/build_site.py --check
python3 scripts/check_site.py
python3 scripts/sync_cv_data.py --check
node --check assets/site.js
node --check assets/theme-init.js
node --check assets/papers.js
node --check assets/workflow.js
```

The content checker verifies generated-page metadata, one H1, unique IDs, internal files and fragments, allowed link protocols, article index consistency, and visible unfinished content. CI runs the build and content checks; it does not publish or change Pages settings.

Before publishing, inspect desktop and mobile layouts, menu keyboard access, both languages, dark mode, the transport animation and reduced motion. Test publication filters and BibTeX copying, the Resources index, old article URLs, the bibliography and both CV downloads. Review the local preview before committing and pushing. GitHub Pages continues to use the repository’s existing deployment configuration.
