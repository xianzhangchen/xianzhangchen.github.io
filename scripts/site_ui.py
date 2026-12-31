"""Bilingual page shell and sections for the personal site."""
from html import escape as e
from pathlib import Path
if __package__:
    from .workflow import story
else:
    from workflow import story

ROOT = Path(__file__).resolve().parents[1]
MENU = [
    ('index.html', 'Home', '首页'),
    ('research.html', 'Research', '研究'),
    ('publications.html', 'Publications', '论文'),
    ('blog/index.html', 'Resources', '资源'),
    ('news.html', 'News', '动态'),
    ('about.html', 'About', '简介'),
    ('contact.html', 'Contact', '联系'),
]
ROUTES = {item[0] for item in MENU}


def loc(zh, target):
    return ('/zh/' if zh else '/') + target


def header(profile, active, path, zh):
    base = path.removeprefix('zh/')
    is_pair = base in ROUTES
    entries = []
    for slug, en, cn in MENU:
        selected = ' aria-current="page"' if active == slug else ''
        entries.append(f'<li><a href="{loc(zh, slug)}"{selected}>{cn if zh else en}</a></li>')
    other = loc(not zh, base if is_pair else 'blog/index.html')
    switch_name = 'English' if zh else '中文'
    if not is_pair:
        switch_name += ' resources' if zh else '资源'
    return f"""
  <a class="skip-link" href="#main">{'跳到正文' if zh else 'Skip to content'}</a>
  <header class="site-header" id="top">
    <div class="header-inner">
      <a class="brand" href="{loc(zh, 'index.html')}"><img src="/assets/icons/monogram.svg" width="43" height="43" alt=""><span>{e(profile['name'])}<small lang="zh-CN">{profile['name_zh']}</small></span></a>
      <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="site-nav" aria-label="{'导航菜单' if zh else 'Menu'}"><i></i><i></i></button>
      <nav id="site-nav" aria-label="{'主导航' if zh else 'Main navigation'}"><ul class="nav-links">{''.join(entries)}</ul></nav>
      <div class="utilities">
        <a class="lang" href="{other}" hreflang="{'en' if zh else 'zh-CN'}" lang="{'en' if zh else 'zh-CN'}" aria-label="{switch_name}" data-pair="{int(is_pair)}">{'EN' if zh else '中文'}</a>
        <button class="night" type="button" aria-label="{'深色模式' if zh else 'Dark mode'}" aria-pressed="false">
          <svg width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
            <path class="moon" d="M21 14A9.4 9.4 0 0 1 10 3a9.3 9.3 0 1 0 11 11Z"/>
            <g class="sun"><circle cx="12" cy="12" r="4"/><path d="M12 2v2m0 16v2M2 12h2m16 0h2M5 5l1.4 1.4m11.2 11.2L19 19M5 19l1.4-1.4M17.6 6.4L19 5"/></g>
          </svg>
        </button>
      </div>
    </div>
  </header>"""


def profiles(p):
    keys = [('scholar','Google Scholar'), ('orcid','ORCID'), ('github','GitHub'), ('researchgate','ResearchGate')]
    return ''.join(f'<a href="{e(p[key])}">{name} ↗</a>' for key, name in keys)


def footer(p, zh):
    return f"""
  <footer class="site-footer"><div class="page-container">
    <div class="footer-top">
      <div><strong>{e(p['name'])}</strong><p>{'凝聚态理论 · 中国宁波' if zh else 'Condensed matter theory · Ningbo, China'}</p></div>
      <div class="footer-links">{profiles(p)}</div>
    </div>
    <div class="footer-bottom"><span>© 2026 {e(p['name'])}</span><a href="mailto:{p['email']}">{p['email']}</a><a href="#top">{'返回顶部' if zh else 'Back to top'} ↑</a></div>
  </div></footer>"""


def section_title(title, url, more):
    return f'<div class="section-heading"><h2>{title}</h2><a class="text-link" href="{url}">{more} →</a></div>'


def home_content(profile, papers, zh, research_art, updates):
    text = story(profile,zh)
    text += '<section class="block themes" id="perspectives">' + section_title(
        '研究视角' if zh else 'Perspectives on transport', loc(zh,'research.html')+'#cases',
        '研究案例' if zh else 'View case studies')
    text += '<div class="directions">'
    for item in profile['research']:
        title = item['zh'] if zh else item['title']
        text += f"""<article class="direction">
          <h3><a href="{loc(zh,'research.html')}#{item['anchor']}">{e(title)} <span aria-hidden="true">↗</span></a></h3>
          {research_art(item, zh)}</article>"""
    text += '</div></section>'
    text += '<section class="block" id="highlights">' + section_title(
        '代表工作' if zh else 'Selected publications', loc(zh, 'publications.html'),
        '全部论文' if zh else 'All publications')
    for paper in papers:
        if not paper.get('selected'):
            continue
        pid = paper['id']
        article = loc(zh, 'publications.html') + '#' + pid
        label = '预印本' if zh else 'Preprint'
        venue = (label + ' · ' if paper['status'] == 'preprint' else '') + paper['citation']
        contribution = paper.get('contribution_zh' if zh else 'contribution') or paper.get('contribution', '')
        credit = f'<p class="credit"><b>{"我的工作" if zh else "My contribution"}</b> {e(contribution)}</p>' if contribution else ''
        heading = e(paper.get('short_zh' if zh else 'short', paper['title']))
        finding = e(paper.get('finding_zh' if zh else 'finding',paper.get('summary','')))
        fig1 = f'/img/publication/fig1/{pid}.png'
        has_fig1 = (ROOT / fig1.lstrip('/')).is_file()
        display = paper.get('image') or (fig1 if has_fig1 else '')
        media_html = fig_link = ''
        fig_alt = e(paper.get('fig1_alt_zh' if zh else 'fig1_alt', paper['title']))
        if display:
            alt = e(paper.get('image_alt_zh' if zh else 'image_alt', paper['title'])) if paper.get('image') else fig_alt
            image = f'<img loading="lazy" src="{e(display)}" alt="{alt}">'
            if paper.get('image') and paper.get('image_viewbox'):
                # Some presentation exports include an empty area beside the illustration.
                w, h = paper['image_size']
                image = f"""<svg viewBox="{e(paper['image_viewbox'])}" role="img" aria-label="{alt}">
                  <image href="{e(display)}" width="{w}" height="{h}"/></svg>"""
            media_html = f'<a class="work-figure" href="{e(display)}" data-zoom data-alt="{alt}">{image}</a>'
        if has_fig1:
            fig_link = f'<a href="{fig1}" data-zoom data-alt="{fig_alt}">{"图 1" if zh else "Fig. 1"} ↗</a>'
        extra = ''.join(f'<a href="{e(paper[k])}">{value} ↗</a>' for k,value in [('pdf','PDF'), ('code','Code'), ('supplement','Supplement')] if paper.get(k))
        text += f"""<article class="work" id="work-{pid}">{media_html}
          <div><p class="venue">{e(venue)}</p><h3><a href="{article}">{heading}</a></h3>
          <p>{finding}</p>{credit}<div class="inline-links"><a href="{e(paper['url'])}">{'arXiv' if paper['status']=='preprint' else 'DOI'} ↗</a>{fig_link}{extra}</div></div></article>"""
    text += '</section><section class="block">' + section_title(
        '近期动态' if zh else 'Recent updates', loc(zh,'news.html'), '全部动态' if zh else 'All news')
    text += updates + '</section>'
    return text


def about_body(p, zh):
    group = e(p['group'])
    role = e(p['role'])
    intro = e(p['intro_zh' if zh else 'intro'])
    detail = (f'我在宁波东方理工大学与<a href="{group}">周通教授课题组</a>合作开展研究。' if zh else
              f'I work with <a href="{group}">Prof. Tong Zhou’s group</a> in Ningbo, China.')
    methods = ('我使用 Kwant 研究量子输运与 Bogoliubov–de Gennes 模型，用微磁模拟研究磁性织构，并通过第一性原理计算研究电子结构。' if zh else
               'I use Kwant for quantum transport and Bogoliubov–de Gennes models, micromagnetic simulations for magnetic textures, and first-principles calculations for electronic structure.')
    text = f"""<section class="bio">
      <div class="bio-photo"><img src="/img/xc_pics.jpg" width="597" height="833" alt="{e(p['name'])}"></div>
      <div><p class="eyebrow">{'个人简介' if zh else 'Biography'}</p>
      <h1>{p['name_zh'] if zh else p['name']} <small>{p['name'] if zh else p['name_zh']}</small></h1>
      <p class="bio-role">{role}<br>{e(p['affiliation_zh' if zh else 'affiliation'])}</p>
      <p>{intro}</p><p>{detail}</p>
      <div class="button-row"><a href="{p['cv']['en']}" class="button">CV · English ↗</a>
      <a class="text-link" href="{p['cv']['zh']}">中文简历 ↗</a></div>
      <div class="inline-links">{profiles(p)}</div></div>
    </section>
    <section class="methods"><h2>{'研究方法' if zh else 'Methods'}</h2><p>{methods}</p></section>
    <div class="timeline-pair">"""
    for key, title in [('employment','工作经历' if zh else 'Employment'), ('education','教育背景' if zh else 'Education')]:
        text += f'<section><h2>{title}</h2>'
        for item in p[key]:
            period = item['period'].replace('Present','至今') if zh else item['period']
            text += f"""<div class="milestone"><small>{period}</small><h3>{e(item['title_zh' if zh else 'title'])}</h3>
              <p>{e(item['institution_zh' if zh else 'institution'])}</p></div>"""
        text += '</section>'
    return text + f"""</div><div class="inline-links bio-contact"><a href="mailto:{p['email']}">{p['email']}</a>
       <a href="mailto:{p['gmail']}">{p['gmail']}</a><a href="{loc(zh,'contact.html')}">{'联系我' if zh else 'Get in touch'} →</a></div>"""


def contact_body(p, zh):
    reading = ''.join(f'<a href="{e(item["url"])}">{e(item["title"])} ↗</a>' for item in p['resources'])
    return f"""<section class="contact"><p class="eyebrow">{'联系' if zh else 'Contact'}</p>
      <h1>{'学术交流与合作' if zh else 'Let’s talk research'}</h1>
      <p class="lead">{'欢迎来信讨论量子输运、交错磁性和拓扑超导，或洽谈合作与学术访问。' if zh else 'I welcome questions about quantum transport, altermagnets and topological superconductivity, as well as proposals for collaboration and academic visits.'}</p>
      <div class="timeline-pair">
        <section><h2>{'电子邮箱' if zh else 'Email'}</h2><div class="milestone">
          <small>{'工作' if zh else 'Work'}</small><a href="mailto:{p['email']}">{p['email']}</a>
          <small>{'个人' if zh else 'Personal'}</small><a href="mailto:{p['gmail']}">{p['gmail']}</a></div></section>
        <section><h2>{'办公室' if zh else 'Office'}</h2><div class="milestone"><p>{e(p['affiliation_zh' if zh else 'affiliation'])}</p>
          <p>{e(p['office'])} · {'浙江宁波' if zh else e(p['address'])}</p>
          <a href="{e(p['group'])}">{'周通课题组' if zh else 'Zhou Group'} ↗</a></div></section>
      </div>
      <section class="methods"><h2>{'学术主页' if zh else 'Profiles'}</h2><div class="inline-links">{profiles(p)}</div></section>
      <section class="methods"><h2>{'阅读资源' if zh else 'Reading'}</h2><div class="inline-links">{reading}</div></section>
    </section>"""
