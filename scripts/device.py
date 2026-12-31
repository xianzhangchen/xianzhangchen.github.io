"""Projected vector model for the interactive transport figure. Coordinates are schematic."""
from math import exp, sin, sqrt


def point(x, y, z=0):
    return f'{380 + .91*x + .52*y:.1f},{236 - .265*x + .463*y - z:.1f}'


def surface(x, y, width, depth, z, height, material):
    """Front, cut face and top of a rectangular film in the same projection."""
    a, b = x+width, y+depth
    A, B, C, D = [point(u,v,z) for u,v in ((x,y),(a,y),(a,b),(x,b))]
    E, F, G = [point(u,v,z-height) for u,v in ((x,y),(x,b),(a,b))]
    return f'''<g stroke-linejoin="round" stroke-width=".8" stroke="#fff" stroke-opacity=".62">
    <path d="M{A}L{E} {F} {D}Z" fill="url(#dv-{material}-end)"/>
    <path d="M{D}L{F} {G} {C}Z" fill="url(#dv-{material}-side)"/>
    <path d="M{A}L{B} {C} {D}Z" fill="url(#dv-{material})"/></g>'''


def paint():
    gradients = {
        'glass': '#f9fcff #e8f4ff #aad4fa #f7fdff #cde6ff #90bfe8',
        'glass-side': '#6e99c8 #d7eeff #84b3e4 #d7eeff #a5c9e8 #5887b2',
        'glass-end': '#80a7cd #c9e8ff #8db6e2 #5886b6',
        'blue': '#eaf8ff #669fda #a5c6f4 #5289c6',
        'blue-side': '#2d659e #86c0ff #345e94 #76a9d9 #3264a2 #214f83',
        'blue-end': '#234978 #4876aa #70b3f0 #476996 #244774',
        'au': '#f3a231 #ffca64 #fff0bd #ffbf4d #f8ab33 #ffe6a4 #e5962b',
        'au-side': '#b56b11 #ec9e2b #ac5a13 #ffca53 #bf6913',
        'au-end': '#ad5716 #d48a26 #ffcc62 #d78a19 #ffb637 #a0530d',
        'probe': '#476587 #96b2c7 #eff9ff #c7dbea #8ba3be #506d8c #2d4663 #94acc4',
        'tip': '#a35d16 #e19c2e #ffe8ae #fff2c0 #ffc44e #d08224 #874112 #ffbc46',
        'wave': '#176bbd #46b9ff #bee9ff #74beff #2176c9',
        'orange': '#dc7814 #ffb72f #fff9b3 #ffb52b #f48c15',
        'hot': '#5b9bdd #85d8ff #d2f4ff #fff2ab #ffa320 #e4610d',
    }
    result = ''
    for name, colors in gradients.items():
        stops = colors.split()
        end = ' x2=".90" y2=".43"' if name in ('glass','au','glass-end','blue-end','au-end','wire') else ''
        if name == 'hot':
            end = ' x2="0" y1="1" y2="0"'
        result += f'<linearGradient id="dv-{name}"{end}>'
        result += ''.join(f'<stop offset="{i/(len(stops)-1):.2f}" stop-color="{c}"/>' for i,c in enumerate(stops))
        result += '</linearGradient>'
    return result + '''
    <radialGradient id="dv-orb" cx=".34" cy=".24" r=".78">
      <stop stop-color="#fff"/><stop offset=".15" stop-color="#e3f6ff"/><stop offset=".39" stop-color="#a6dbff"/>
      <stop offset=".7" stop-color="#4b91d3"/><stop offset=".92" stop-color="#205793"/><stop offset="1" stop-color="#92bfe2"/>
    </radialGradient>
    <radialGradient id="dv-burst"><stop stop-color="#fff"/><stop offset=".18" stop-color="#fff4b9"/>
      <stop offset=".45" stop-color="#ffb43c" stop-opacity=".85"/><stop offset="1" stop-color="#ff9e11" stop-opacity="0"/></radialGradient>
    <radialGradient id="dv-fade"><stop offset=".35" stop-color="white"/><stop offset="1" stop-color="white" stop-opacity="0"/></radialGradient>
    <mask id="dv-mask"><ellipse cx="380" cy="226" rx="390" ry="225" fill="url(#dv-fade)"/></mask>
    <pattern id="dv-grid" patternUnits="userSpaceOnUse" width="44" height="44" patternTransform="matrix(.91 -.265 .52 .463 380 236)">
      <path d="M0 44V0H44" stroke="#6ea1ce" fill="none" stroke-width="1.5"/>
      <path d="M0 6V0H4M40 0H44V6M0 38V44H4M40 44H44V38" fill="none" stroke="#538dbb" stroke-width="2.3"/>
    </pattern>
    <filter id="dv-shadow" x="-35%" y="-60%" width="170%" height="220%"><feGaussianBlur stdDeviation="13"/></filter>
    <filter id="dv-haze" x="-45%" y="-80%" width="190%" height="260%"><feGaussianBlur stdDeviation="3.4"/></filter>
    <g id="dv-site"><ellipse cy="6" rx="7" ry="3" fill="#265f9a" opacity=".29"/>
      <circle r="6.3" fill="url(#dv-orb)" stroke="#6dabe2" stroke-width=".35"/></g>
'''


def lattice():
    bonds, sites = [], []
    for y in range(-5,6):
        for n in range(-3,3):
            x = 72*n + (36 if y%2 else 0)
            for u in (x,x+24):
                if abs(u)>185:
                    continue
                a,b = u, y*sqrt(3)*12
                pt = point(a,b,7)
                sites.append(f'<use href="#dv-site" x="{pt.split(",")[0]}" y="{pt.split(",")[1]}"/>')
                if u == x:
                    for dx,dy in ((24,0),(-12,1),(-12,-1)):
                        if abs(a+dx)<186 and abs(y+dy)<=5:
                            bonds.append(f'M{pt}L{point(a+dx,b+dy*sqrt(3)*12,7)}')
    lines = ''.join(bonds)
    return f'''<g class="atomic">
    <path d="{lines}" fill="none" stroke="#5583b6" stroke-width="3.5" stroke-linecap="round"/>
    <path d="{lines}" fill="none" stroke="#d6efff" stroke-width="1.4" transform="translate(0 -1)"/>
    {''.join(sites)}</g>'''


def wires():
    traces = []
    for i in range(-3,4):
        y = i*16
        def bend(x):
            return point(x,y + (1 if i>=0 else -1)*(43-abs(i)*6)*exp(-(x/75)**2),19)
        pts = ' '.join(bend(x) for x in range(-175,176,10))
        color, gradient = ('#ed9018','orange') if i in (-1,0,1) else ('#1673d4','wave')
        opacity = 1 if abs(i)<3 else .74
        traces.append(f'''<g opacity="{opacity}"><defs><path id="dv-path{i}" data-channel="{i}" d="M{pts}" pathLength="100"/></defs>
        <use href="#dv-path{i}" stroke="{color}" stroke-width="7" opacity=".6" filter="url(#dv-haze)"/>
        <use href="#dv-path{i}" stroke="{color}" stroke-width="3.6"/>
        <use href="#dv-path{i}" stroke="url(#dv-{gradient})" stroke-width="2.2"/>
        <use href="#dv-path{i}" class="flow-streak" stroke="#fff" stroke-width="2.3" style="--delay:{i*-.63:.2f}s;--period:{2.1+abs(i)*.28:.2f}s"/>
        <use href="#dv-path{i}" class="flow-bead" stroke="#fff" stroke-width="5.4" style="--delay:{i*-.63:.2f}s;--period:{2.1+abs(i)*.28:.2f}s"/></g>''')
    return '<g fill="none" stroke-linecap="round" stroke-linejoin="round" class="current-lines">'+''.join(traces)+'</g>'


def waves():
    # A rippled potential landscape in the plane of the sample.
    def height(x,y):
        r = sqrt((x*.82)**2+y*y)
        return 23 + 86*exp(-(r/42)**2) + 18*sin(r/9)*exp(-r/110)
    def strip(y):
        return [point(x,y,height(x,y)) for x in range(-162,163,6)]
    mesh = []
    last = strip(-84)
    for y in range(-78,85,6):
        nxt = strip(y)
        color = '#3989d5' if abs(y)>36 else '#e58b25'
        mesh.append(f'<path d="M{" ".join(last+nxt[::-1])}Z" fill="url(#dv-hot)" fill-opacity=".34" stroke="{color}" stroke-width=".84"/>')
        last = nxt
    return '<g class="terrain">'+''.join(mesh)+'</g>'


def tip():
    return '''<g class="probe-move">
    <g transform="translate(380 226)"><ellipse rx="78" ry="43" fill="url(#dv-burst)" opacity=".9"/>
    <g fill="none" stroke="#fca421" stroke-width="1.9" class="tip-rings">
      <ellipse rx="35" ry="19"/><ellipse rx="55" ry="30" opacity=".8"/><ellipse rx="79" ry="43" opacity=".62"/>
      <ellipse rx="102" ry="56" opacity=".4"/></g>
    <ellipse rx="26" ry="13" fill="#fff8cd" opacity=".88"/><ellipse rx="16" ry="8" fill="white"/>
    <path d="M0 0V-42" stroke="#ff9900" stroke-width="3" stroke-dasharray="3 5"/></g>
    <g class="tip-body">
      <path d="M350 71V110Q380 130 410 110V71" fill="url(#dv-probe)"/>
      <path d="M353 108V119L378 190Q380 196 382 190L407 119V108Z" fill="url(#dv-tip)" stroke="#bd7513" stroke-width=".65"/>
      <path d="M354 119Q380 134 406 119" stroke="#fff2c6" stroke-width="1.2" fill="none"/>
      <path d="M363 125L379 183L373 127" fill="#fff5cd" opacity=".68"/>
      <path d="M338 31V94C338 120 422 120 422 94V31Z" fill="url(#dv-probe)" stroke="#7593ad"/>
      <path d="M338 79C338 104 422 104 422 79V88C422 113 338 113 338 88Z" fill="url(#dv-tip)" stroke="#ffd781" stroke-width="1"/>
      <path d="M338 71C338 97 422 97 422 71M338 75C338 101 422 101 422 75" fill="none" stroke="#425b7a" stroke-width="1.1" opacity=".75"/>
      <ellipse cx="380" cy="31" rx="42" ry="16.5" fill="#d8e7f3" stroke="#a5bdd4"/>
      <ellipse cx="380" cy="31" rx="34" ry="12.5" fill="url(#dv-probe)" stroke="#fff"/>
      <path d="M363 31V-10H397V31C397 43 363 43 363 31" fill="url(#dv-probe)"/>
      <ellipse cx="380" cy="192" rx="18" ry="18" fill="url(#dv-burst)" opacity=".84"/>
    </g></g>'''


def annotation(x,y,dx,dy,label,anchor='start'):
    end = x+dx
    side = 1 if anchor=='start' else -1
    return f'''<g class="leader"><path d="M{x} {y}l{dx} {dy}h{side*26}"/>
      <circle cx="{x}" cy="{y}" r="3.3"/><text x="{end+side*34}" y="{y+dy+5}" text-anchor="{anchor}">{label}</text></g>'''


def signal(zh):
    # Qualitative illustrations only. No trace represents experimental data.
    curve = ' '.join(f'{x},{54 + .009*(x-134)**2:.1f}' for x in range(54,215,4))
    label = '示意' if zh else 'Schematic'
    tiles = []
    for i in range(-8,9):
        for j in range(-4,5):
            r = abs((i*i + j*j)**.5 - 3.3)
            k = exp(-.47*r**2) * exp(-.115*j*j)
            c = '#f29925' if k>.34 else '#4089d5'
            tiles.append(f'<rect x="{134+i*10}" y="{75+j*10}" width="9.5" height="9.5" fill="{c}" opacity="{.23+.77*k:.2f}"/>')
    return f'''<g class="signal" transform="translate(4 10)">
      <path d="M45 54H226M129 32l5-8 5 8M219 49l8 5-8 5M134 24V128" fill="none" stroke="currentColor" stroke-width="1.6"/>
      <path d="M{curve}" stroke="#3888d1" stroke-width="3.6" fill="none" class="plot" pathLength="100"/>
      <path d="M54 86Q134 53 214 86" stroke="#e89929" stroke-width="2.8" stroke-dasharray="5 4" fill="none" class="new-curve"/>
      <g class="equation"><text x="83" y="32">ΔG</text><text x="199" y="41">V<tspan dy="4" font-size="14">tip</tspan></text></g>
      <text x="133" y="149" class="plot-key">{label}</text></g>
    <g class="scan-map">{''.join(tiles)}
      <path d="M139 31V130" stroke="#ffe9aa" stroke-width="2.6" class="scan-line"/>
      <text x="135" y="152" class="plot-key">ΔG(x, y) · {label}</text></g>'''


def circuit():
    return '''<g class="traces" fill="none" stroke-linecap="round" stroke-linejoin="round">
      <g stroke="currentColor" stroke-width="2.2">
      <path d="M219 284H54V64H115M125 64H345m70 0H698V183H550M115 53v22M125 43v42"/>
      <circle cx="380" cy="64" r="35"/><path d="M368 76l12-26 12 26m-20-9h16"/>
      <path d="M336 180V123H185v-16M446 247v116h124v-16" stroke-dasharray="6 4"/>
      </g>
      <g fill="#f3a32b" stroke="white" stroke-width="1.8">
        <circle cx="219" cy="284" r="6"/><circle cx="550" cy="183" r="6"/>
        <circle cx="336" cy="180" r="5"/><circle cx="446" cy="247" r="5"/>
      </g>
      <g fill="currentColor" class="equation"><text x="99" y="33">V<tspan dy="4" font-size="14">sd</tspan></text><text x="173" y="99">V₁</text><text x="558" y="339">V₂</text></g></g>
    <g class="defect"><circle cx="443" cy="206" r="31" fill="url(#dv-burst)"/><circle cx="443" cy="206" r="8" fill="#aa561b" stroke="#ffeb9c" stroke-width="2"/></g>'''


def device(zh):
    def t(en,cn):
        return cn if zh else en
    wafer = (surface(-288,-156,576,312,-20,9,'blue')+
             surface(-288,-156,576,312,-6,14,'glass')+
             surface(-288,-156,576,312,0,6,'blue')+
             surface(-288,-156,576,312,4,4,'glass'))
    leads = ''
    for x in (-288,172):
        leads += surface(x,-111,116,222,22,18,'au')
        leads += surface(x+10,-101,96,202,23,1,'au')
    gate = ''.join(surface(-37,y,74,119,42,38,'au') for y in (-156,37))
    title = t('Electron transport through a nanoscale device, schematic','纳米器件中的电子输运示意图')
    return f'''<svg class="device" viewBox="0 0 760 440" width="760" height="440" role="group" aria-label="{title}" xmlns="http://www.w3.org/2000/svg">
    <defs>{paint()}<clipPath id="dv-viewport"><rect width="760" height="440" rx="8"/></clipPath>
    <linearGradient id="dv-top" x2="0" y2="1"><stop stop-color="white" stop-opacity="0"/><stop offset=".13" stop-color="white"/></linearGradient>
    <mask id="dv-crop"><rect width="760" height="460" fill="url(#dv-top)"/></mask></defs>
    <g clip-path="url(#dv-viewport)"><g aria-hidden="true">
    <rect width="760" height="440" fill="url(#dv-grid)" mask="url(#dv-mask)" opacity=".54"/>
    <g class="sample"><g class="support">
      <path d="M{point(-282,-151,-41)}L{point(282,-151,-41)} {point(282,151,-41)} {point(-282,151,-41)}Z" fill="#2963a2" filter="url(#dv-shadow)" opacity=".32"/>
      {wafer}</g>
      <g class="transport-sheet">
      {lattice()}
      {wires()}
      <g class="leads">{leads}</g>
      </g>
      {waves()}
      <g class="gates">{gate}</g>
    </g>
    <g class="probe" mask="url(#dv-crop)">{tip()}</g>
    <g class="contacts">
    {annotation(144,248,-34,-65,t('Source','源极'),'end')}
    {annotation(619,177,27,137,t('Drain','漏极'))}
    </g>
    <g class="probe-label">{annotation(415,62,32,-22,t('Scanning tip ↔','扫描探针 ↔'))}</g>
    <g class="gate-label">{annotation(453,251,48,92,t('Split gate','分裂栅'))}</g>
    <g class="model-label">
      {annotation(276,262,-93,-193,t('Lattice site','格点'),'end')}
      {annotation(397,226,132,137,t('Hopping','跃迁'))}
      <path d="M390 228L405 224" stroke="#f69c27" stroke-width="6.8" stroke-linecap="round"/>
      <circle cx="276" cy="262" r="15" fill="none" stroke="#f69c27" stroke-width="3"/>
      <text x="328" y="51" class="equation">H = H₀ + V</text>
    </g>
    <g class="wave-label">{annotation(377,130,47,-76,t('Local potential','局域势'))}</g>
    {signal(zh)}
    {circuit()}
    <g class="defect-label">{annotation(443,206,50,-146,t('Disorder','无序'))}</g>
    </g>
    <rect class="probe-control" x="328" y="10" width="104" height="211" rx="45"
          role="slider" aria-label="{t('Move the scanning tip','移动扫描探针')}" aria-valuemin="-100" aria-valuemax="100" aria-valuenow="0"
          fill="transparent" tabindex="-1"><title>{t('Drag the tip or use the left and right arrow keys','拖动探针或使用左右方向键')}</title></rect>
    </g></svg>'''
