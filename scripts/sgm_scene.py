"""Graphene constriction and a transverse gate scan, after PRB 107, 085420, Figs. 8–9."""
from math import exp


def steps(zh):
    if zh:
        return [
            ("窄探针", "电子穿过石墨烯收缩口。探针横向扫描时，电导在两侧边缘附近各出现一个极小值。"),
            ("扩大探测范围", "探针势覆盖更大的区域，两侧的响应开始重叠，电导曲线的双谷变得平缓。"),
            ("宽探针", "宽探针使电导下降得更多，却难以分辨两侧边缘。下方虚线标出窄探针的响应。"),
        ]
    return [
        ("Narrow tip", "As the tip crosses the graphene channel, conductance dips near each edge of the constriction."),
        ("Wider potential", "The tip perturbs a larger area. The two dips broaden and begin to overlap."),
        ("Broad tip", "Conductance falls further, but the two edges are barely resolved. Dashes trace the narrow-tip scan."),
    ]


def svg(zh):
    # The transport coordinate y runs along the sheet. The tip scans x at y=0.
    # The hexagons are enlarged to make the armchair edge orientation legible.
    def half_width(y):
        return 140 * (1 - (1 - 199 / 600) * exp(-(y / 82)**2))

    def line(factor):
        return ' '.join(f'{y},{factor*half_width(y):.1f}' for y in range(-246, 247, 6))

    sheet = 'M' + line(-1) + 'L' + ' '.join(reversed(line(1).split())) + 'Z'
    flow = []
    for i in range(-3, 4):
        d = line(i * .215)
        flow.append(f'''<path id="sg-stream{i}" d="M{d}"/>
<use href="#sg-stream{i}" stroke="#67dfff" stroke-opacity=".40" stroke-width="3"/>
<use href="#sg-stream{i}" stroke="#8ee8ff" stroke-width="5" stroke-dasharray="15 73" stroke-dashoffset="{i*i*9}"/>
<use href="#sg-stream{i}" stroke="#fff" stroke-width="7.5" stroke-dasharray="2 86" stroke-dashoffset="{i*i*9-13}"/>''')

    # Schematic profiles, deliberately without a numeric y scale. The pronounced
    # edge minima near x/a0 = 200,400 merge into a broad dip as d increases.
    traces = []
    for i, (depth, width, edge, sigma) in enumerate(((10, 134, 14, 22), (30, 175, 15, 46), (53, 232, 7, 82))):
        def response(x):
            return depth * exp(-(x / width)**2) + edge * sum(exp(-((x - side) / sigma)**2) for side in (-96, 96))
        points = ' '.join(f'{x/3:.1f},{response(x):.2f}' for x in range(-300, 301, 5))
        traces.append(f'<path id="sg-trace{i}" d="M{points}" fill="none"/>')
    label = '扫描栅探针' if zh else 'SGM tip'
    description = ('探针横向扫描石墨烯量子点接触。示意曲线给出电导随探针位置的变化。' if zh else
                   'A scanning gate traverses a graphene quantum point contact. The sketch plots the change in conductance against tip position.')
    return f'''<svg viewBox="0 0 640 390" width="640" height="390" role="img" aria-label="{description}"
    xmlns="http://www.w3.org/2000/svg" font-family="Inter, sans-serif">
<defs>
<linearGradient id="sg-blue" x2=".42" y2=".95">
 <stop stop-color="#125187"/><stop offset=".5" stop-color="#237cc2"/><stop offset="1" stop-color="#0e4c8b"/>
</linearGradient>
<linearGradient id="sg-metal">
 <stop stop-color="#724017"/><stop offset=".16" stop-color="#eb9526"/>
 <stop offset=".37" stop-color="#ffdb77"/><stop offset=".48" stop-color="#fff5cc"/>
 <stop offset=".68" stop-color="#f6b742"/><stop offset=".94" stop-color="#c67518"/><stop offset="1" stop-color="#ffbd49"/>
</linearGradient>
<linearGradient id="sg-gold" x2=".2" y2="1">
 <stop stop-color="#ffc044"/><stop offset=".38" stop-color="#ffe499"/><stop offset=".76" stop-color="#ec9a2a"/><stop offset="1" stop-color="#ffca5b"/>
</linearGradient>
<radialGradient id="sg-field">
 <stop stop-color="#fff"/><stop offset=".14" stop-color="#ffe67e"/><stop offset=".4" stop-color="#ff9919" stop-opacity=".85"/>
 <stop offset="1" stop-color="#ff8a05" stop-opacity="0"/>
</radialGradient>
<pattern id="sg-lattice" width="36" height="20.785" patternUnits="userSpaceOnUse">
 <path d="M0 0H12L18 10.392 12 20.785H0M18 10.392H30L36 0M30 10.392 36 20.785" stroke="#b5e2ff" stroke-width="1.5" fill="none"/>
 <g fill="#e2f5ff"><circle r="2.6"/><circle cy="20.785" r="2.6"/>
 <circle cx="36" r="2.6"/><circle cx="36" cy="20.785" r="2.6"/>
 <circle cx="12" r="2.6"/><circle cx="12" cy="20.785" r="2.6"/>
 <circle cx="18" cy="10.392" r="2.6"/><circle cx="30" cy="10.392" r="2.6"/></g>
</pattern>
<path id="sg-sheet" d="{sheet}"/>
<g id="sg-contact">
 <path d="M-20 -142H20V142H-20Z" transform="translate(8 17)" fill="#93531a"/>
 <path d="M20 -142L28 -125V159L20 142Z" fill="#bb721d"/>
 <path d="M-20 -142H20V142H-20Z" fill="url(#sg-gold)" stroke="#f8c05a" stroke-width="2"/>
 <path d="M16 -140V140M-16 -140V140" stroke="#ffefae" stroke-width="2"/>
</g>
{''.join(traces)}
</defs>
<g font-size="23" font-weight="600" fill="#234f7b">
 <text x="34" y="48">{label}</text>
 <text x="34" y="80" fill="#ac5b09" id="sg-d">d = 20 a₀</text>
</g>
<g transform="translate(30 8) scale(.92)">
<g transform="matrix(.94 -.17 .47 .54 320 212)">
 <use href="#sg-sheet" transform="translate(-11 24)" fill="#3577ab" opacity=".13"/>
 <use href="#sg-sheet" transform="translate(-5 10)" fill="#19497c" stroke="#19497c" stroke-width="3"/>
 <use href="#sg-sheet" fill="url(#sg-blue)" stroke="#599ccc" stroke-width="3"/>
 <use href="#sg-sheet" fill="url(#sg-lattice)" opacity=".57"/>
 <g id="sg-flow" fill="none" stroke-linecap="round">{''.join(flow)}</g>
 <use href="#sg-contact" transform="translate(-250 -10)"/><use href="#sg-contact" transform="translate(235 -10)"/>
 <path d="M0 -148V148" fill="none" stroke="#a8651a" stroke-width="3" stroke-dasharray="7 8"/>
 <path d="M-14 -46H14M-14 46H14" stroke="white" stroke-width="5" stroke-linecap="round"/>
 <g id="sg-spot" transform="translate(0 -46) scale(.71)">
  <circle r="52" fill="url(#sg-field)"/>
  <circle r="24" stroke="#ffa016" stroke-width="3" fill="none"/>
  <circle r="15" fill="#ffbc37" fill-opacity=".6" stroke="#fff7d9" stroke-width="3"/>
 </g>
</g>
<g id="sg-tip" transform="translate(298.38 187.16)">
 <path d="M0 0V-32" stroke="#f08d0d" stroke-width="3" stroke-dasharray="3 3"/>
 <path d="M-29 -120H29V-98Q23 -72 2 -17Q0 -12 -2 -17Q-23 -72 -29 -98Z" fill="url(#sg-metal)" stroke="#b06b1d" stroke-width="1.3"/>
 <ellipse cy="-120" rx="29" ry="9" fill="#ffcd60" stroke="#bb7c27" stroke-width="1.5"/>
 <ellipse cy="-120" rx="21" ry="6" fill="#d58522"/>
 <path d="M-29 -98Q0 -83 29 -98" fill="none" stroke="#915316" stroke-width="2"/>
 <path d="M-28 -95Q0 -80 28 -95" fill="none" stroke="#fff7ce" stroke-width="2"/>
</g>
</g>
<g transform="translate(493 301)" stroke-linecap="round" stroke-linejoin="round">
 <path d="M-100 -9V67H108M-100 0H100" fill="none" stroke="#7b9bbc" stroke-width="2"/>
 <g fill="#234f7b" font-size="21" font-weight="500">
  <text x="-115" y="34" text-anchor="end">δG/G₀</text><text x="116" y="72" font-style="italic">x</text>
 </g>
 <path d="M-33 0V67M33 0V67" stroke="#b0c5dd" stroke-dasharray="4 6" stroke-width="2"/>
 <use href="#sg-trace0" id="sg-ref" stroke="#80a6c9" stroke-width="3" stroke-dasharray="4 6" opacity="0"/>
 <use href="#sg-trace0" id="sg-curve" stroke="#1969ad" stroke-width="4.5"/>
 <path id="sg-cursor" d="M-33 0V66" stroke="#f19b24" stroke-width="2.4"/>
 <circle id="sg-point" cx="-33" cy="20" r="7" fill="#f18b0a" stroke="white" stroke-width="2.6"/>
</g>
</svg>'''
