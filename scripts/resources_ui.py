"""Static resources index. The original language and permalink stay with each note."""
from datetime import date
from html import escape


_TRANSLATIONS = {
    "bdg-basic-knowledge": "Bogoliubov–de Gennes 理论基础",
    "bdg-equation-different-spaces": "不同表象下的 BdG 方程",
    "bdg-equation-tight-binding": "紧束缚近似下的 BdG 方程",
    "instructions-to-server-usage": "科研计算服务器使用指南",
    "physics-article-updates": "物理学论文动态",
    "pyx-publication-ready": "用 PyX 绘制期刊插图",
    "vim-iterm-setting": "在 macOS 上配置 Vim 与 iTerm",
}


def _meta(post, zh):
    day = date.fromisoformat(post["date"])
    month = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()[day.month - 1]
    when = f"{day.year} 年 {day.month} 月 {day.day} 日" if zh else f"{day.day} {month} {day.year}"
    language = "中文" if post["language"].startswith("zh") else ("英文" if zh else "English")
    return f'<time datetime="{day.isoformat()}">{when}</time> · {language}'


def _cover(post):
    cover = post.get("cover") or {}
    if not cover.get("enabled", True) or not cover.get("src"):
        return ""
    return (f'<img class="res-cover" loading="lazy" src="{escape(cover["src"])}" '
            f'alt="{escape(cover.get("alt") or post["title"])}" width="940" height="400">')


def _kwant():
    return '''<div class="res-code" aria-hidden="true"><code><span>import</span> kwant.digest

u = kwant.digest.<b>uniform</b>(key, salt=salt)
V = W * (u - <span>0.5</span>)</code></div>'''


def resources_body(posts, zh=False):
    def label(en, cn):
        return cn if zh else en

    features = {
        "add-disorder-by-kwant": (
            label("Computational tutorial", "计算教程"),
            label("Reproducible disorder in Kwant", "在 Kwant 中构造可复现的无序势"),
            label("Assign a fixed potential to each lattice site, then vary the disorder strength while keeping the same sample.",
                  "用格点标识和随机盐固定样品的无序分布，在同一样品上改变无序强度。附完整计算示例。"),
            _kwant, label("Read the tutorial", "阅读教程")),
    }
    items = {p["slug"]: p for p in posts if p.get("status") != "draft"}
    featured = []
    for slug, (kind, title, description, art, action) in features.items():
        if slug not in items:
            continue
        post = items.pop(slug)
        featured.append(f'''<article>
<div class="res-label">{kind}</div>
{_cover(post) or art()}
<h2><a href="/blog/{slug}.html">{title}</a></h2>
<p>{description}</p>
<div class="res-more"><span>{action} →</span><span>{_meta(post, zh)}</span></div>
</article>''')

    parts = [f'''<div class="res-index">
<header><div class="res-label">{label("Resources", "研究资源")}</div>
<h1>{label("Notes &amp; methods", "科研笔记与计算方法")}</h1></header>''']
    if featured:
        parts.append('<div class="res-features">' + ''.join(featured) + '</div>')

    for theory in (True, False):
        group = [p for p in items.values() if ("BdG" in p["tags"]) == theory]
        if not group:
            continue
        title = (label("Superconductivity &amp; BdG theory", "超导与 BdG 理论") if theory
                 else label("Tools &amp; further reading", "计算工具与延伸阅读"))
        parts.append(f'<section class="res-group"><h2>{title}</h2><ul>')
        for post in sorted(group, key=lambda p: p["date"], reverse=True):
            slug = post["slug"]
            heading = _TRANSLATIONS.get(slug, post["title"]) if zh else post["title"]
            cover = _cover(post)
            parts.append(f'''<li><a class="res-entry{' res-has-cover' if cover else ''}" href="/blog/{escape(slug)}.html">
{cover}<span>{escape(heading)}</span>
<span class="res-date">{_meta(post, zh)}</span><span aria-hidden="true">→</span>
</a></li>''')
        parts.append('</ul></section>')
    return '\n'.join(parts) + '</div>'
