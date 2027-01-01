"""Gate selection of spin–valley channels, following arXiv:2603.06487, Fig. 1.

The paired cones are schematic valley spectra. The ribbon below uses the
positive x direction of Fig. 1(b–d). G sums the in-gap two-terminal channels
in Fig. 3, not the signed Hall conductivities. The gate symbol indicates
polarity only. Both biased examples are beyond the topological transition.
"""

from math import cos, pi, sin, sqrt


def steps(zh: bool):
    if zh:
        return [
            ('螺旋边缘态', '栅极接地时，自旋、能谷与动量相互锁定。每条边上的 α↓ 和 β↑ 模式反向传播。'),
            ('栅控选择 β 谷', '正栅压增大到超过临界值时，α 谷的边缘态消失，只剩下 β↑ 手性通道，带隙内电导减半。'),
            ('手性反转', '将栅压反向后，α↓ 取代 β↑，自旋与传播方向同时翻转，电导仍为 e²/h。'),
        ]
    return [
        ('Helical edge states', 'With the gate grounded, the spin–valley locked modes α↓ and β↑ travel opposite ways on each edge.'),
        ('Selecting the β valley', 'Above a positive gate threshold, only the chiral β↑ channel remains. The in-gap conductance halves.'),
        ('Reversing chirality', 'Reversing the gate polarity selects α↓. Spin and propagation reverse while conductance stays at e²/h.'),
    ]


# In this view the α↓ branch on the far edge travels left and β↑ travels
# right. Each valley's partner on the near edge moves the other way.
_VALLEYS = {
    'alpha': ('#14569d', '#2386e7', '#91d6ff'),
    'beta':  ('#bc5709', '#ff9414', '#ffe881'),
}


def _materials():
    metals = {
        'field': '#e1f4ff #9fc8ed #ddebfa #a8d4f2 #ecf9ff',
        'gate': '#895324 #df9b43 #ffda82 #bc741e #ffd270 #9f621f',
        'glass': '#4d7eae #c9e8ff #6ba2d5 #c7edff #6399ca #3c6494',
        'film': '#1b4276 #4787c4 #2d5990 #6ba1dc #204f88',
        'gate-end': '#965a1d #c68433 #ffca64 #b8731c #874717',
        'glass-end': '#345d88 #6294c4 #9ec8ec #588dbc #315482',
        'film-end': '#153b68 #315b93 #517eb3 #244c81 #12345d',
        'contact': '#9ab5cd #e6f2fa #7b99b4 #d2e1f0 #f7fcff #b3c5dc #809fbc',
        'pad': '#eba534 #ffe1a4 #ffc55a #fff3bf #f2a433',
    }
    result = []
    for name, colors in metals.items():
        stops = colors.split()
        gradient = ''.join(f'<stop offset="{i/(len(stops)-1):.2f}" stop-color="{c}"/>'
                           for i, c in enumerate(stops))
        result.append(f'<linearGradient id="am-{name}" x2=".95" y2=".15">{gradient}</linearGradient>')
    for name, (dark, mid, light) in _VALLEYS.items():
        result.append(f'''
<linearGradient id="am-{name}-band">
 <stop stop-color="{dark}"/><stop offset=".2" stop-color="{mid}"/>
 <stop offset=".4" stop-color="{light}"/><stop offset=".67" stop-color="{mid}"/>
 <stop offset=".91" stop-color="{dark}"/><stop offset="1" stop-color="{mid}"/>
</linearGradient>
<radialGradient id="am-{name}-light">
 <stop stop-color="white"/><stop offset=".23" stop-color="{light}"/>
 <stop offset=".53" stop-color="{mid}" stop-opacity=".64"/><stop offset="1" stop-color="{mid}" stop-opacity="0"/>
</radialGradient>
<radialGradient id="am-{name}-atom" cx=".32" cy=".23" r=".81">
 <stop stop-color="white"/><stop offset=".4" stop-color="{light}"/>
 <stop offset=".85" stop-color="{mid}"/><stop offset="1" stop-color="{dark}"/>
</radialGradient>''')
    return ''.join(result)


def _cone_mesh():
    """Project the meridians and latitude rings of a gapped Dirac cone."""
    mesh = []
    for n in range(1, 14):
        theta = n * pi / 14
        points = []
        for radius in range(0, 58, 3):
            y = sqrt(11**2 + (52 * radius / 57)**2)
            points.append(f'{radius*cos(theta):.1f} {y + .2*radius*sin(theta):.1f}')
        mesh.append('M' + ' '.join(points))
    for radius in range(10, 57, 6):
        y = sqrt(11**2 + (52 * radius / 57)**2)
        mesh.append(f'M-{radius} {y:.1f}a{radius} {radius*.2:.1f} 0 0 0 {radius*2} 0')
    return ''.join(mesh)


def _valley(name, x, y, symbol, side):
    dark, mid, light = _VALLEYS[name]
    # A spectral branch traverses the gap only in a nontrivial valley.
    return f'''
<g transform="translate({x} {y})">
 <g id="am-{name}-spectrum">
  <use href="#am-cone" fill="url(#am-{name}-band)" stroke="{dark}"/>
  <use href="#am-cone" transform="scale(1 -1)" fill="url(#am-{name}-band)" stroke="{dark}"/>
  <ellipse cy="-53" rx="57" ry="11.4" fill="{mid}" stroke="{dark}" stroke-width="1.4"/>
  <ellipse cy="-53" rx="54" ry="9" fill="{light}" opacity=".66"/>
  <ellipse cy="-53" rx="46" ry="6.5" fill="{mid}" opacity=".63" stroke="white"/>
  <path d="M-57 53a57 11.4 0 0 0 114 0" fill="none" stroke="{dark}" stroke-width="1.7"/>
 </g>
 <g id="am-{name}-crossing">
  <circle r="22" fill="url(#am-{name}-light)"/>
  <path d="M{side*18} -22L{-side*18} 22" stroke="white" stroke-width="7" stroke-linecap="round"/>
  <path d="M{side*18} -22L{-side*18} 22" stroke="{dark}" stroke-width="4" stroke-linecap="round"/>
 </g>
 <g id="am-{name}-label">
  <path d="M{side*76} 0H{side*37}L{side*25} -12" stroke="{dark}" fill="none" stroke-width="1.6"/>
  <circle cx="{side*25}" cy="-12" r="3.1" fill="{mid}"/>
  <text x="{side*113-10}" y="10" fill="{dark}" font-size="36" font-style="italic">{symbol}</text>
  <use href="#am-spin" transform="translate({side*113+15} 0) scale(1 {side})" fill="{mid}" stroke="{dark}"/>
 </g>
</g>'''


# The visible rim runs from the front left through the front right to the
# back right. Project the film, insulator, gate and bias trace identically.
_PROJECTION = (1, .1, -.65, .93, 115, 129)


def _point(x, y, depth):
    a, b, c, d, tx, ty = _PROJECTION
    return f'{a*x + c*y + tx:g} {b*x + d*y + ty + depth:g}'


def _rim(depth):
    return [_point(x, y, depth) for x, y in ((0, 140), (500, 140), (500, 0))]


def _layer(z, height, kind):
    left, corner, right = _rim(z)
    base_left, base_corner, base_right = _rim(z + height)
    return f'''
<g stroke="#fff" stroke-opacity=".62" stroke-width=".75" stroke-linejoin="round">
 <path d="M{left}L{corner} {base_corner} {base_left}Z" fill="url(#am-{kind})"/>
 <path d="M{corner}L{right} {base_right} {base_corner}Z" fill="url(#am-{kind}-end)"/>
</g>'''


def _channel(name, y, direction):
    """Build static arrows and a train of carriers extending past both contacts."""
    dark, mid, light = _VALLEYS[name]
    return f'''
<g transform="translate(250 {y}) scale({direction} 1)">
 <path d="M-215 0H215" stroke="{mid}" stroke-width="20" opacity=".21"/>
 <path d="M-215 0H215" stroke="{dark}" stroke-width="10"/>
 <path d="M-215 0H215" stroke="{mid}" stroke-width="7"/>
 <path d="M-215 -1H215" stroke="{light}" stroke-width="2"/>
 <g clip-path="url(#am-rail)">
  <g transform="matrix(1 0 {.65*direction} 1 0 0)"><g data-am-train="{name}">
   {''.join(f'<use href="#am-{name}-packet" x="{i}"/>' for i in range(-330, 260, 98))}
  </g></g>
 </g>
 <g transform="matrix(1 0 {.65*direction} 1 0 0)">
  <path d="M-16-12 21 0-16 12-10 0Z" fill="{dark}" stroke="white" stroke-width="1.8" stroke-linejoin="round"/>
  <path d="M-10-7 12 0-6 0Z" fill="{mid}"/>
 </g>
</g>'''


def _packet(name):
    dark, _, light = _VALLEYS[name]
    return f'''
<g id="am-{name}-packet">
 <ellipse rx="21" ry="14" fill="url(#am-{name}-light)"/>
 <path d="M-31 0L0-3V3Z" fill="{light}"/>
 <circle r="6.5" fill="url(#am-{name}-atom)" stroke="{dark}" stroke-width=".9"/>
 <circle r="3.5" fill="white"/>
</g>'''


def svg(zh: bool):
    label = ('交错磁中的栅控螺旋与手性边缘输运' if zh else
             'Gate-controlled helical and chiral edge transport in an altermagnet')
    return f'''<svg viewBox="0 0 640 390" xmlns="http://www.w3.org/2000/svg" role="img"
 aria-label="{label}" font-family="Cambria, Georgia, Times New Roman, serif" text-anchor="middle">
<defs>
{_materials()}
<g id="am-cone">
 <path d="M-57 53Q-12 11 0 11T57 53A57 11.4 0 0 1-57 53Z" stroke-width="1.1"/>
 <path d="{_cone_mesh()}" fill="none" stroke="white" opacity=".49" stroke-width=".85"/>
</g>
<path id="am-spin" d="M0-18 8-4H3V16H-3V-4H-8Z" stroke-width="1" stroke-linejoin="round"/>
<clipPath id="am-rail"><rect x="-214" y="-15" width="428" height="30"/></clipPath>
{_packet('alpha')}{_packet('beta')}
<pattern id="am-lattice" width="34" height="34" patternUnits="userSpaceOnUse" x="0" y="1">
 <path d="M0 0L34 34M0 16L16 0M16 34L34 16"
  fill="none" stroke="#5480ac" stroke-width="1.25"/>
 <g transform="matrix(1 0 .65 1 8 8)">
  <circle r="5.5" fill="url(#am-alpha-atom)" stroke="#48759e"/>
 </g>
 <g transform="matrix(1 0 .65 1 25 25)">
  <circle r="5.5" fill="url(#am-beta-atom)" stroke="#b77023"/>
 </g>
</pattern>
<filter id="am-shadow" x="-30%" y="-40%" width="160%" height="190%"><feGaussianBlur stdDeviation="10"/></filter>
<g id="am-terminal">
 <path d="M0 0H46V140H0Z" fill="url(#am-contact)" stroke="#517397"/>
 <path d="M4 2H43V138H4Z" fill="none" stroke="#fff" opacity=".74"/>
 <path d="M0 38H27L40 51V89L27 102H0" fill="url(#am-pad)" stroke="#b97318"/>
 <path d="M0 40H26L38 52V88L26 100H0" fill="none" stroke="#fff0b8" stroke-width="1.7"/>
 <path d="M0 53H29M0 61H29M0 69H29M0 77H29M0 85H29" stroke="#976016" stroke-width="2" opacity=".46"/>
</g>
</defs>
<path d="M{_point(0, 0, 33)}L{' '.join(_rim(33))}Z" transform="translate(5 5)"
 fill="#183d70" opacity=".23" filter="url(#am-shadow)"/>
{_layer(25, 8, 'gate')}{_layer(9, 16, 'glass')}{_layer(0, 9, 'film')}
<path id="am-bias" d="M{' '.join(_rim(29))}" fill="none" stroke="#ffea99"
 stroke-width="3.5" stroke-linejoin="round" opacity="0"/>
<g transform="matrix({' '.join(map(str, _PROJECTION))})">
 <rect width="500" height="140" fill="url(#am-field)" stroke="#6597c5" stroke-width="1.5"/>
 <rect x="45" y="3" width="410" height="134" fill="url(#am-lattice)" opacity=".75"/>
 <g id="am-alpha-flow">{_channel('alpha', 9, -1)}{_channel('alpha', 131, 1)}</g>
 <g id="am-beta-flow">
  <g id="am-beta-far">{_channel('beta', 31, 1)}</g>
  <g id="am-beta-near">{_channel('beta', 109, -1)}</g>
 </g>
 <use href="#am-terminal"/>
 <use href="#am-terminal" transform="translate(500 0) scale(-1 1)"/>
</g>
{_valley('alpha', 247, 73, 'α', -1)}
{_valley('beta', 426, 90, 'β', 1)}
<g fill="#214d76" font-size="31">
 <g id="am-gate-control" transform="translate({_point(125, 140, 29)})" color="#466380">
  <path d="M0 0V31" stroke="currentColor" stroke-width="3"/>
  <circle r="4.5" fill="currentColor" stroke="#fff" stroke-width="1.2"/>
  <circle cy="50" r="21" fill="currentColor"/>
  <g transform="translate(0 50)" stroke="white" stroke-linecap="round" fill="none">
   <path id="am-ground" d="M0-12V-2M-12-2H12M-8 4H8M-4 10H4" stroke-width="3"/>
   <path id="am-positive" d="M-10 0H10M0-10V10" stroke-width="4.5" opacity="0"/>
   <path id="am-negative" d="M-10 0H10" stroke-width="4.5" opacity="0"/>
  </g>
  <text x="-48" y="59" font-style="italic">V<tspan dy="7" font-size="21">g</tspan></text>
 </g>
 <text x="439" y="374"><tspan font-style="italic">G</tspan> = <tspan id="am-count">2</tspan><tspan font-style="italic">e²/h</tspan></text>
</g>
</svg>'''
