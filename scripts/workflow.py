"""Shared, bilingual research narrative. Only the presentation depends on JavaScript."""
from html import escape

if __package__:
    from .device import device
else:
    from device import device


# The two routes share their first three steps. Each ends in its own feedback path.
STEPS = [
    ('observe', '01', 'Observation', '发现问题',
     'Drag the tip to see how a local potential deflects electrons.', '拖动探针，观察局域势如何改变电子的传播路径。',
     'A material property, an unexpected measurement or a limitation of a device sets the question. In a graphene constriction, for instance, a charged tip can disturb a conductance plateau.',
     '问题可以来自材料的性质、实验中的异常信号，也可以来自量子器件的局限。例如，带电探针靠近石墨烯收缩区时，原本平坦的电导平台会怎样变化？',
     'graphene', 'Scanning gates', '石墨烯扫描栅'),
    ('model', '02', 'Model building', '构建模型',
     'Represent the material as a lattice coupled to two leads.', '把材料和电极写进一个紧束缚模型。',
     'I choose the relevant electronic states, specify how electrons hop between sites and couple the sample to leads. A local potential represents the perturbation from the tip.',
     '选取与问题相关的电子态，用格点之间的跃迁描述电子运动，接上源极和漏极。探针带来的扰动可以写成一个随位置变化的局域势。',
     'graphene', 'Graphene models', '石墨烯模型'),
    ('predict', '03', 'Mechanism', '机制与预测',
     'How does scattering by a local potential affect transport?', '局域势引起的散射，会在电导中留下什么特征？',
     'Scattering theory connects the local potential to transmission. On a quantized conductance plateau, the leading response to a weak probe is quadratic in its strength. That prediction can be tested.',
     '用散射理论把局域势与透射联系起来。理论预言，在电导量子化平台上，弱探针引起的电导变化主要与探针势强度的平方成正比。这个关系可以通过实验检验。',
     'graphene', 'Conductance plateaus', '量子化电导平台'),
    ('measure', '04a', 'Characterization', '计算表征',
     'Calculate transport, scanning gate (SGM) and tunneling (STM) signals.', '计算输运、扫描栅（SGM）和扫描隧道显微（STM）信号。',
     'I calculate conductance through the device and its response to a moving gate (SGM). To look at the spatial distribution of states, I can also simulate local tunneling spectra (STM).',
     '先算两端电导，再移动虚拟探针，计算扫描栅显微镜（SGM）下的电导变化。若要分辨电子态的空间分布，还可以模拟扫描隧道显微镜（STM）下的局域隧穿谱。',
     'graphene', 'Scanning gate response', '扫描栅响应'),
    ('experiment', '05a', 'Experiment', '实验方案',
     'Vary the tip voltage and compare the conductance maps.', '改变探针电压，比较不同电压下的电导图。',
     'A useful experiment distinguishes competing explanations. One test is to scan the same region at several tip voltages and compare the scaling of the response on and off a plateau.',
     '区分不同机制，需要能把它们分辨开的测量。一个方案是用不同探针电压扫描同一区域，比较电导平台内外的响应如何随电压变化。',
     'graphene', 'A proposed test', '可检验的预言'),
    ('discovery', '06a', 'New observations', '新的实验现象',
     'An unexpected signal raises a new question about the model.', '实验中出现的新信号，成为下一轮建模的起点。',
     'If a feature in an experimental map is absent from the calculation, I return to the assumptions about boundaries, disorder and interactions. Which ingredient is missing?',
     '若实验图中出现计算没能解释的结构，就回到模型，逐一检查边界、无序与相互作用。究竟遗漏了哪一种物理因素？',
     'graphene', 'Resolving the edges', '分辨边缘信号'),
    ('control', '04b', 'Control', '提出调控手段',
     'Can a gate steer electrons into a selected channel?', '能否通过栅压改变电子的传播通道？',
     'To control transmission, I vary gate voltage, geometry or magnetic texture in a model. For example, gates can reshape the potential that confines a conducting channel.',
     '要改变电子的透射，可以调节栅压、器件几何形状或磁性织构。例如，用分裂栅改变限域势，就能研究导电通道如何随栅压演化。',
     'altermagnets', 'Gate control', '交错磁体中的栅控'),
    ('prototype', '05b', 'Device design', '器件原型',
     'Turn a control mechanism into a testable device geometry.', '把调控机制转化为可检验的器件原型。',
     'I translate a predicted effect into a device proposal, specifying the contacts, gates and readout. In a superconducting device, even the shape of a junction can be a control parameter.',
     '从预言的物理效应出发，确定原型中的电极、栅极和读出方式。在超导器件中，约瑟夫森结本身的几何形状也能成为调控参数。',
     'superconductivity', 'Junction geometry', '约瑟夫森结几何设计'),
    ('limit', '06b', 'Device limitations', '器件的新问题',
     'Which imperfections limit the device’s operating range?', '哪些不完美因素会限制器件的工作范围？',
     'I test whether the proposed effect survives imperfections such as disorder or a misaligned field. A narrow operating range points to the next design problem and a new model.',
     '检验无序、尺寸偏差或磁场失准是否会破坏预期效应。器件在哪些条件下失效，往往提示下一轮建模需要解决什么问题。',
     'superconductivity', 'Field misalignment', '磁场方向与拓扑能隙')
]

ICONS = {
    'observe': '<circle cx="13" cy="13" r="8.5"/><path d="m19.5 19.5 8 8M7 14h3l2-5 2 8 2-5h3"/>',
    'model': '<path d="m5 10 11-6 11 6v12l-11 6-11-6zM5 10l11 6 11-6m-11 6v12M5 22l11-6 11 6M16 4v12"/><circle cx="16" cy="16" r="2.5" fill="currentColor"/>',
    'predict': '<path d="M4 4v23h24M7 22c3-14 5-20 10-9s7 6 10-7"/><circle cx="17" cy="13" r="2" fill="currentColor"/>',
    'measure': '<path d="m4 18 12 6 12-6M4 23l12 6 12-6M10 4h12v5l-6 9-6-9zM10 9h12"/>',
    'experiment': '<path d="M5 6h22v17H5zM8 15h3l3-6 4 11 3-7 3 2M16 23v5m-6 0h12"/>',
    'control': '<path d="M4 7h5m5 0h14M4 16h15m5 0h4M4 25h8m5 0h11"/><circle cx="11.5" cy="7" r="2.5"/><circle cx="21.5" cy="16" r="2.5"/><circle cx="14.5" cy="25" r="2.5"/>',
    'prototype': '<rect x="6" y="6" width="20" height="20" rx="2"/><rect x="11" y="11" width="10" height="10" rx="1"/><path d="M11 3v3m5-3v3m5-3v3M11 26v3m5-3v3m5-3v3M3 11h3m-3 5h3m-3 5h3m20-10h3m-3 5h3m-3 5h3"/>',
}


def navigation(zh):
    nodes = ''
    for key,num,en,cn,*_ in STEPS:
        icon = (f'<span class="node-icon"><svg viewBox="0 0 32 32" aria-hidden="true">{ICONS[key]}</svg></span>'
                if key in ICONS else '<span aria-hidden="true">↩</span>')
        nodes += f'''<button type="button" data-step="{key}" class="step-{key}" aria-controls="view" aria-pressed="{str(key=="observe").lower()}">{icon}<span>{cn if zh else en}</span></button>'''
    return f'''<div class="workflow-map" role="group" aria-label="{'选择研究步骤' if zh else 'Research steps'}">
      <svg class="links" viewBox="0 0 1000 248" preserveAspectRatio="none" aria-hidden="true">
        <defs><marker id="wf-arrow" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto" markerUnits="userSpaceOnUse"><path d="M1 1 6 4 1 7" fill="none" stroke="currentColor" stroke-width="1.6"/></marker></defs>
        <g fill="none" stroke="currentColor" stroke-width="1.4" marker-end="url(#wf-arrow)">
          <path data-link="model" d="M80 110H239"/>
          <path data-link="predict" d="M280 110H439"/>
          <path data-link="measure" d="M480 110H547C578 110 577 58 610 58H659"/>
          <path data-link="experiment" d="M700 58H879"/>
          <path data-link="control" d="M480 110H547C578 110 577 162 610 162H659"/>
          <path data-link="prototype" d="M700 162H879"/>
          <path data-link="discovery" class="feedback" d="M920 58H950Q986 58 986 38V29Q986 10 950 10H100Q80 10 80 30V76"/>
          <path data-link="limit" class="feedback" d="M920 162H950Q986 162 986 182V218Q986 238 950 238H100Q80 238 80 218V178"/>
        </g></svg>
        {nodes}</div>'''


def player(zh):
    prev,play,pause,nxt = (('上一步','播放研究流程','暂停研究流程','下一步') if zh else ('Previous step','Play workflow','Pause workflow','Next step'))
    return f'''<div class="player" hidden>
        <button type="button" class="prev" aria-label="{prev}" title="{prev}"><svg viewBox="0 0 20 20"><path d="m12 4-6 6 6 6"/></svg></button>
        <button type="button" class="play" aria-label="{play}" data-play="{play}" data-pause="{pause}" title="{play}"><svg viewBox="0 0 20 20"><path class="resume" d="M5 3v14l11-7z"/><path class="pause" d="M7 4v12m6-12v12"/></svg></button>
        <button type="button" class="next" aria-label="{nxt}" title="{nxt}"><svg viewBox="0 0 20 20"><path d="m8 4 6 6-6 6"/></svg></button></div>'''


def story(p,zh,research=False):
    def t(en,cn):
        return cn if zh else en

    base = '/zh/' if zh else '/'
    heading = t('Electron transport<br><span>in quantum devices</span>', '量子器件中的<br><span>电子输运</span>')
    if research:
        heading = t('From observation<br><span>to device design</span>', '从物理现象<br><span>到器件设计</span>')
    eyebrow = t('Research approach','研究方法') if research else t('Condensed matter theory','凝聚态理论')
    left = f'<p class="eyebrow">{eyebrow}</p><h1 id="hero-title">{heading}</h1>'
    if research:
        for key,num,en,cn,_,__,detail,detail_cn,anchor,ref,ref_cn in STEPS:
            left += f'''<div class="stage-detail" data-detail="{key}"{'' if key=='observe' else ' hidden'}>
              <p>{t(detail,detail_cn)}</p><a class="text-link" href="#{anchor}">{t(ref,ref_cn)} →</a></div>'''
    else:
        left += f'''<p class="intro-copy">{escape(p['intro_short_zh' if zh else 'intro_short'])}</p>
        <a class="identity" href="{base}about.html">
          <img src="/img/xc_pics.jpg" alt="" width="597" height="833">
          <span><strong>{t(p['name'],p['name_zh'])}</strong><small>{t(p['role']+' · IDT &amp; EIT, Ningbo', '宁波东方理工大学<span class="separator"> · </span><span class="role">Research Assistant Professor</span>')}</small></span>
        </a>
        <div class="button-row">
          <a class="button" href="{base}publications.html">{t('Publications','学术论文')} <span>→</span></a>
          <a class="text-link cv-link" href="{p['cv']['zh' if zh else 'en']}"><svg width="16" height="18" viewBox="0 0 18 20" fill="none" stroke="currentColor" stroke-width="1.45"><path d="M3 1h8l4 4v14H3zM11 1v5h4M6 10h6m-6 4h6"/></svg>{t('Curriculum vitae','个人简历')}</a>
        </div>'''
    captions = ''.join(f'<div data-caption="{key}"{"" if key=="observe" else " hidden"}><b>{num}</b> <span>{t(en,cn)}</span><p>{t(question,question_cn)}</p></div>'
                       for key,num,en,cn,question,question_cn,*_ in STEPS)
    more = f'''<a class="text-link more-research" href="{'#cases' if research else base+'research.html'}">{t('Research cases','研究案例') if research else t('Explore research','深入了解')} →</a>'''
    transcript = ''.join(f'<li><strong>{t(a,b)}</strong> {t(c,d)}</li>' for _,__,a,b,_,__,c,d,*_ in STEPS)
    return f'''<section class="story{' strategy' if research else ''}" data-stage="observe" aria-labelledby="hero-title">
      <div class="hero">
        <div class="hero-copy">{left}</div>
        <figure id="view" class="transport">
          {device(zh)}
          <figcaption><div class="narration" aria-live="off">{captions}</div>{player(zh)}</figcaption>
        </figure>
      </div>
      <div id="workflow" class="workflow">
        <div class="section-heading"><h2>{t('Research workflow','研究流程')}</h2>{more}</div>
        {navigation(zh)}
        <noscript><ol>{transcript}</ol></noscript>
      </div>
    </section>'''
