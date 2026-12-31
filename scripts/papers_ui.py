"""Bilingual bibliography. The download and each on-page citation share one formatter."""
from html import escape
import re
from urllib.parse import urlsplit


def bibtex_entry(paper):
    def tex(value):
        return str(value).replace('\\', r'\textbackslash{}').replace('&', r'\&').replace('%', r'\%').replace('_', r'\_')

    fields = [
        ('title', '{' + tex(paper['title']) + '}'),
        ('author', ' and '.join(tex(a) for a in paper['authors'])),
        ('year', str(paper['year'])),
        ('journal', tex(paper['venue'])),
        ('doi', paper['doi']),
        ('url', paper['url']),
    ]
    if paper['status'] == 'preprint':
        fields += [('archivePrefix', 'arXiv'), ('eprint', paper['citation'].removeprefix('arXiv:'))]
    else:
        match = re.search(r'\b(\d+),\s*([\w]+)\s*\(', paper['citation'])
        if match:
            fields += [('volume', match[1]), ('pages', match[2])]
        else:
            article = re.search(r',\s*(e\d+)\s*\(', paper['citation'])
            if article:
                fields.append(('pages', article[1]))
    body = ',\n'.join('  ' + key + ' = {' + value + '}' for key, value in fields if value)
    return '@article{' + paper['id'] + ',\n' + body + '\n}'


def _url(value):
    if urlsplit(value).scheme not in ('', 'https', 'http'):
        raise ValueError('Invalid publication link: ' + value)
    return escape(value)


def _record(paper, zh):
    preprint = paper['status'] == 'preprint'
    kind = ('预印本' if zh else 'Preprint') if preprint else ('期刊论文' if zh else 'Journal article')
    author_names = []
    for name in paper['authors']:
        text = escape(name)
        if name in ('X.-Z. Chen', 'Xian-Zhang Chen', 'Xianzhang Chen'):
            text = f'<strong>{text}</strong>'
        author_names.append(text)
    resources = [
        ('url', 'arXiv' if preprint else 'DOI'),
        ('pdf', 'PDF'),
        ('supplement', '补充材料' if zh else 'Supplement'),
        ('code', '代码' if zh else 'Code'),
    ]
    links = ''.join(
        f'<a href="{_url(paper[key])}">{label}<span aria-hidden="true">↗</span></a>'
        for key, label in resources if paper.get(key)
    )
    terms = ' '.join([paper['title'], *paper['authors'], paper['citation'], str(paper['year']),
                      paper['venue'], paper['doi'], paper.get('summary', ''), paper.get('short_zh', ''),
                      paper.get('finding_zh', ''), paper['status'], kind])
    title = escape(paper['title'])
    copy = '复制 BibTeX' if zh else 'Copy BibTeX'
    return f'''<li class="publication-item" id="{escape(paper['id'])}" data-status="{escape(paper['status'])}" data-search="{escape(terms)}">
<div class="pub-source"><span>{kind}</span><cite lang="en">{escape(paper['citation'])}</cite></div>
<h3 class="publication-title" lang="en"><a href="{_url(paper['url'])}">{title}</a></h3>
<p class="publication-authors" lang="en">{', '.join(author_names)}</p>
<div class="pub-links">{links}<button type="button" class="pub-copy" hidden>
<svg aria-hidden="true" width="15" height="15" viewBox="0 0 18 18" fill="none" stroke="currentColor" stroke-width="1.4"><rect x="6" y="6" width="10" height="10" rx="1.5"/><path d="M12 4V3a1 1 0 0 0-1-1H3a1 1 0 0 0-1 1v8a1 1 0 0 0 1 1h1"/></svg>
<span aria-live="polite">{copy}</span></button></div>
<details class="pub-bib"><summary>BibTeX</summary><pre><code>{escape(bibtex_entry(paper))}</code></pre></details>
</li>'''


def publication_groups(papers, zh=False):
    groups = []
    for year in sorted({p['year'] for p in papers}, reverse=True):
        records = [p for p in papers if p['year'] == year]
        records.sort(key=lambda p: (p['status'] == 'preprint', -p.get('number', 0)))
        articles = ''.join(_record(p, zh) for p in records)
        groups.append(f'''<section class="publication-group" data-year="{year}" aria-labelledby="year-{year}">
<h2 id="year-{year}">{year}</h2><ol class="publication-list">{articles}</ol></section>''')
    return '\n'.join(groups)


def publications_body(papers, zh=False):
    def t(en, cn):
        return cn if zh else en

    journals = sum(p['status'] == 'published' for p in papers)
    years = sorted({p['year'] for p in papers}, reverse=True)
    year_options = ''.join(f'<option value="{year}">{year}</option>' for year in years)
    statuses = (('', t('All', '全部'), len(papers)),
                ('published', t('Journal articles', '期刊论文'), journals),
                ('preprint', t('Preprints', '预印本'), len(papers) - journals))
    buttons = ''.join(
        f'<button type="button" data-kind="{key}" aria-pressed="{str(not key).lower()}">'
        f'{label} <span>{count}</span></button>' for key, label, count in statuses
    )
    title = t('Papers <em>&amp;</em> preprints', '论文与预印本')
    return f'''<div class="pub-index" data-lang="{t('en', 'zh')}">
<div class="pub-heading"><div><p>{t('Publications', '研究成果')}</p><h1>{title}</h1></div>
<a href="/data/publications.bib" download>{t('Download all BibTeX entries', '下载全部 BibTeX 条目')} <span aria-hidden="true">↓</span></a></div>
<div class="pub-filters" hidden>
<div class="pub-kinds" role="group" aria-label="{t('Publication type', '论文类型')}">{buttons}</div>
<div class="pub-fields">
<label class="pub-search"><svg aria-hidden="true" width="17" height="17" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.6"><circle cx="8.5" cy="8.5" r="6.4"/><path d="m13.2 13.2 4.8 4.8"/></svg>
<input type="search" id="publication-search" aria-label="{t('Search publications', '检索论文')}" placeholder="{t('Search papers', '检索论文')}" autocomplete="off"></label>
<select id="publication-year" aria-label="{t('Publication year', '发表年份')}"><option value="">{t('All years', '全部年份')}</option>{year_options}</select></div>
<div class="pub-results" hidden><span id="publication-count" role="status" aria-live="polite"></span>
<button type="button" class="pub-reset">{t('Clear filters', '清除筛选')} ×</button></div>
</div>
<p id="publication-empty" hidden>{t('No matching papers. Try another keyword or year.', '没有找到相关论文，请更换关键词或年份。')}</p>
{publication_groups(papers, zh)}
</div>'''
