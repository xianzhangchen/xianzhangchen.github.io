"""The three research perspectives, shared by the home and research pages."""
from html import escape as e

if __package__:
    from . import am_scene, mzm_scene, sgm_scene
else:
    import am_scene, mzm_scene, sgm_scene


SCENES = {
    'altermagnets': ('AM', am_scene),
    'superconductivity': ('MZM', mzm_scene),
    'graphene': ('SGM', sgm_scene),
}


def research_art(item, zh=False):
    key, scene = SCENES[item['anchor']]
    title = e(item['zh'] if zh else item['title'])
    steps = scene.steps(zh)
    bars, captions = [], []
    for n, (stage, detail) in enumerate(steps, 1):
        label = f'{n}. {e(stage)}'
        bars.append(f'''<button class="film-step" type="button" title="{label}" aria-label="{label}">
           <span class="film-track"><span></span></span><span class="film-name">{label}</span></button>''')
        captions.append(f'''<div class="film-note"{' hidden' if n > 1 else ''}>
          <strong><span>{n:02} / {len(steps):02}</span>{e(stage)}</strong>
          <span>{e(detail)}</span></div>''')
    expand = '放大动画' if zh else 'Expand animation'
    toggle = '暂停' if zh else 'Pause'
    return f'''<figure class="film" data-scene="{key}" aria-label="{title}">
      <div class="film-art">{scene.svg(zh)}</div>
      <figcaption>
        <div class="film-bar" hidden>
          <button type="button" class="film-play" aria-label="{toggle}" title="{toggle}">
            <svg viewBox="0 0 24 24" aria-hidden="true">
              <path class="film-pause-icon" d="M8 5v14m8-14v14" stroke-width="3"/>
              <path class="film-play-icon" d="M6 4l13 8-13 8Z" fill="currentColor"/>
            </svg>
          </button>
          <div class="film-chapters">{''.join(bars)}</div>
          <button type="button" class="film-expand" aria-label="{expand}" title="{expand}" aria-haspopup="dialog">
            <svg viewBox="0 0 24 24" aria-hidden="true">
              <path class="film-open-icon" d="M4 9V4h5m6 0h5v5m0 6v5h-5M9 20H4v-5"/>
              <path class="film-close-icon" d="M5 5l14 14M19 5L5 19"/>
            </svg>
          </button>
        </div>
        <div class="film-notes">{''.join(captions)}</div>
      </figcaption>
    </figure>'''


def research_body(items, zh):
    def t(en, cn):
        return cn if zh else en

    papers = '/zh/publications.html#' if zh else '/publications.html#'
    cases = {
        'altermagnets': (
            t('In our model of a two-dimensional altermagnet, spin, valley and momentum are locked together. Two modes travel in opposite directions on each edge. Each carries a different spin and belongs to a different valley.',
              '在我们研究的二维交错磁体中，自旋、能谷与动量相互锁定。同一条边缘上有两个反向传播的模式，分别对应不同的自旋和能谷。'),
            t('A gate shifts the energies of the two sublattices in opposite directions. Beyond a critical shift, one valley loses its topological edge channel. Transport becomes chiral. Reversing the gate selects the other spin and valley and reverses the direction of motion along the edge.',
              '栅压让两个子晶格的在位能向相反方向移动。交错势超过临界值时，一个能谷失去拓扑边缘通道，体系由螺旋型输运转为手性输运。反转栅压后，透射电子的自旋和能谷同时切换，沿同一边缘的传播方向也随之反转。'),
            [(papers+'chen2026altermagnets', t('Gate control · Preprint', '栅控拓扑输运 · 预印本')),
             ('https://arxiv.org/pdf/2603.06487#page=1', t('Device model · Fig. 1', '器件模型 · 图 1'))]),
        'superconductivity': (
            t('A magnetic field cannot align with every branch of a Josephson junction network at once. A tilted field can close the energy gap that separates Majorana zero modes from bulk states. In our calculations, bending the junction scatters bulk states and can reopen that gap.',
              '在约瑟夫森结网络中，同一磁场无法同时沿着所有分支。磁场偏转时，隔离马约拉纳零模与体态的能隙可能闭合。我们的计算表明，弯曲结的边界可以散射体态，使拓扑能隙重新打开。'),
            t('The animation places this junction design in a possible route to topological computing. It follows a gated InAs–Al device through zero-mode control, braiding and fusion to proposed logic gates, chips and readout systems.',
              '这段动画把结的设计放回拓扑量子计算的整体设想。从带栅极的 InAs–Al 异质结出发，依次演示零模调控、编织与融合，再展示逻辑门、芯片和计算机的设计愿景。'),
            [(papers+'huang2025braiding', t('Curved junctions · Preprint', '弯曲平面结 · 预印本')),
             ('https://arxiv.org/pdf/2504.20031', t('Read the paper', '论文全文'))]),
        'graphene': (
            t('In scanning gate microscopy (SGM), a charged tip perturbs the potential locally. We calculate how the conductance changes as the tip crosses the narrowest part of a graphene quantum point contact (QPC).',
              '扫描栅显微术（SGM）利用带电探针改变局域势。我们让探针横向扫过石墨烯量子点接触（QPC）最窄的截面，计算每个位置引起的两端电导变化。'),
            t('A narrow tip resolves two conductance minima near the edges. As the range d of the tip potential grows, the minima blur together. The curves sketch this trend from Figs. 8 and 9. The edge features measure sensitivity to the tip and need not coincide with peaks in the current density.',
              '窄探针能在两侧边缘附近分辨出两个电导极小值。随着探针势作用范围 d 增大，两处信号逐渐难以区分。动画中的曲线示意了论文图 8、图 9 的变化趋势。边缘信号反映电导对探针的敏感性，并不意味着电流密度也在此处达到峰值。'),
            [(papers+'chen2023sgm', t('SGM theory · PRB (2023)', '扫描栅理论 · PRB（2023）')),
             ('/attaches/publications/2023-PRB-XZC.pdf#page=10', t('Scans · Figs. 8–9', '扫描结果 · 图 8–9'))]),
    }
    nav = ''.join(f'''<a href="#{item['anchor']}"><span>0{i}</span>{e(item['zh'] if zh else item['title'])}</a>'''
                  for i, item in enumerate(items, 1))
    result = f'''<div class="rs-page" id="cases">
    <nav aria-label="{t('Research cases', '研究案例')}">{nav}</nav>'''
    for i, item in enumerate(items, 1):
        tag = item['anchor']
        title = e(item['zh'] if zh else item['title'])
        question = e(item['question_zh'] if zh else item['question'])
        lead, detail, links = cases[tag]
        sources = ''.join(f'<a href="{url}">{label} ↗</a>' for url, label in links)
        result += f'''<section class="rs-topic" id="{tag}" aria-labelledby="rs-q{i}">
<div class="rs-text"><p class="rs-label"><span>0{i}</span>{title}</p>
<h2 id="rs-q{i}">{question}</h2><p>{lead}</p><p>{detail}</p><div class="rs-refs">{sources}</div></div>
{research_art(item, zh)}
</section>'''
    return result + '</div>'
