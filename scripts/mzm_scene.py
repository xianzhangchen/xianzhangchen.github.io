"""Inline, original Majorana device schematics. Motion lives in mzm-scene.js."""
from math import cos, sin, pi


def steps(zh: bool):
    if zh:
        return [
            ("半导体与超导体", "沿用 CMOS 工艺思路，在 InAs 量子阱上制作铝电极与独立栅极。"),
            ("门控马约拉纳零模", "调节直形或折线形平面结的栅压，移动拓扑区段两端的马约拉纳零模。"),
            ("编织与融合读出", "在 X 结中交换两个零模，再将一对零模融合，读出费米子奇偶性。"),
            ("拓扑量子比特与逻辑门", "用四个零模编码一个量子比特，编织可实现 Z 和 H 门，CNOT 还需耦合或测量。"),
            ("拓扑量子芯片", "将多个结集成到同一芯片，利用控制线选通并耦合不同量子比特。"),
            ("迈向拓扑量子计算", "远期目标是在低温下集成量子态的制备、操控与读出，实现容错量子计算。"),
        ]
    return [
        ("Hybrid heterostructure", "A CMOS-style process patterns aluminium contacts and gates above an InAs quantum well."),
        ("Gate-defined zero modes", "Gates move Majorana zero modes at the ends of topological segments in straight or bent junctions."),
        ("Braiding and fusion", "Exchange two modes in an X junction, then fuse a pair to read out its fermion parity."),
        ("Encoded logic gates", "Four modes encode a qubit. Braids implement Z and H, while CNOT needs coupling or measurement."),
        ("Topological chip", "Control lines address and couple individual qubits across a network of junctions."),
        ("Topological computing", "The goal is fault-tolerant computing with state preparation, control and readout at low temperature."),
    ]


def _grad(name, colors, direction=""):
    stops = colors.split()
    return (f'<linearGradient id="mz-{name}" {direction}>' +
            ''.join(f'<stop offset="{i/(len(stops)-1):.3g}" stop-color="#{s}"/>' for i, s in enumerate(stops)) +
            '</linearGradient>')


def _defs():
    diagonal = 'x2="1" y2="0.8"'
    vertical = 'x2="0" y2="1"'
    return (
        _grad("blue", "427ec0 88c4f8 70b3f6 4e96da 3775bb", diagonal)
        + _grad("side", "1c4884 3c82c1 164880")
        + _grad("base", "326b9d 153d6a 102d51", diagonal)
        + _grad("well", "e68018 ffac29 ffe894 ffa428 e27116")
        + _grad("gold", "ffb632 fff3c6 ffc24d ef8e18", diagonal)
        + _grad("edge", "90511f d78626 ffde73 f7ad41 b95e14 975416 eba239")
        + _grad("metal", "6487aa b7dcf9 f8ffff aacadf 678bad 30577b")
        + _grad("glass", "a2d0fa f6fdff c1e0fb 87baed", diagonal)
        + _grad("al", "2565ab 6ea7e8 94d0ff 72b9ff 3982cc", vertical)
        + """<radialGradient id="mz-halo">
          <stop stop-color="#fff7a1"/><stop offset=".31" stop-color="#ffb42a"/>
          <stop offset=".66" stop-color="#ff9000" stop-opacity=".46"/>
          <stop offset="1" stop-color="#ff7600" stop-opacity="0"/>
        </radialGradient>
        <g id="mz-mode">
          <circle r="31" fill="url(#mz-halo)"/>
          <circle r="13" fill="#ff9225" stroke="#fffbcc" stroke-width="2"/>
          <circle r="7" fill="#ffffea"/>
        </g>
        <g id="mz-pad">
          <rect x="-5" y="-10" width="10" height="20" rx="2" fill="url(#mz-gold)"/>
          <path d="M-4-6H4" stroke="#fff2ba" stroke-width="2"/>
        </g>""")


def _label(x, y, text, color="#173e68", extra=""):
    return f'<text x="{x}" y="{y}" fill="{color}" {extra}>{text}</text>'


def _wire(d, color, width=2, extra=""):
    return f'<path d="{d}" stroke="{color}" stroke-width="{width}" fill="none" {extra}/>'


def _heterostructure():
    # Oblique projection, coordinates run along the weak link, across it and vertically.
    def p(u, v, z):
        return f'{56+.98*u+.67*v:.1f},{275+.195*u-.5*v-z:.1f}'

    def block(u, v, w, d, z, h, top, front, end):
        a, b, c, e = (p(i, j, z+h) for i, j in [(u,v), (u+w,v), (u+w,v+d), (u,v+d)])
        return (f'<path d="M{a}L{b}v{h}L{p(u,v,z)}Z" fill="{front}"/>'
                f'<path d="M{b}L{c}v{h}L{p(u+w,v,z)}Z" fill="{end}"/>'
                f'<path d="M{a}L{b} {c} {e}Z" fill="{top}" stroke="#effaff" stroke-opacity=".7"/>')

    out = ['<ellipse cx="322" cy="305" rx="235" ry="46" fill="#234f7b" opacity=".08" transform="rotate(7 322 305)"/>']
    layers = [(34,"url(#mz-blue)","url(#mz-base)","#153456"),
              (20,"url(#mz-glass)","url(#mz-side)","#1a4f89"),
              (15,"#b6dbf9","#7ab7ed","#5594d9"),
              (11,"url(#mz-gold)","url(#mz-well)","#ea8a18"),
              (13,"url(#mz-blue)","#94ccf8","#629ddc")]
    z = 0
    for i, (h, top, front, end) in enumerate(layers):
        out += [f'<g data-mz="slab">{block(0,0,400,200,z,h,top,front,end)}']
        if i == 0:
            out.append(_label(112, 278, "InP", "white", 'transform="rotate(11 112 278)"'))
        out.append('</g>')
        z += h
    out.append('<g data-mz="slab">')
    for v in (123, 0):
        out.append(block(0,v,400,77,93,15,"url(#mz-glass)","url(#mz-metal)","#537eaa"))
        out.append(block(0,v,400,77,108,5,"url(#mz-glass)","#aacff0","#719ec6"))
    out.append('</g><g data-mz="slab">')
    for u in range(30, 390, 61):
        out += [
            block(u, 43, 33, 114, 113, 13, "url(#mz-gold)", "url(#mz-edge)", "#c7791e"),
            f'<g transform="translate({p(u+16,131,126)})">',
            '<ellipse rx="12" ry="6" fill="#b76306"/>',
            '<path d="M-7 0V-35H7V0Q0 6-7 0" fill="url(#mz-metal)"/>',
            '<ellipse cy="-35" rx="7" ry="3" fill="#ecfbff" stroke="#5b7ea5"/>',
            '<ellipse data-mz="bias" rx="35" ry="23" cy="15" fill="url(#mz-halo)" opacity="0"/></g>'
        ]
    out += ['</g>', _wire("M364 123L419 51H449M554 173L595 132V117M526 220L577 271V300",
                           "#315574", 2, 'data-mz="leads"'),
            _label(479,59,"Au"), _label(595,103,"Al"), _label(577,327,"InAs")]
    return ''.join(out)


def _junction():
    return ("""<rect x="53" y="50" width="534" height="273" rx="10" fill="#214d81"/>
        <rect x="53" y="42" width="534" height="273" rx="9" fill="url(#mz-glass)"/>
        <g fill="url(#mz-blue)" stroke="#3b83c2" stroke-width="2">
          <path data-mz="bank" d="M54 171V51Q54 43 62 43H578Q586 43 586 51V171Z"/>
          <path data-mz="bank" d="M54 217V306Q54 314 62 314H578Q586 314 586 306V217Z"/>
        </g>
        <path data-mz="lane" d="M54 194H586" stroke="#2d6294" stroke-width="28" stroke-linecap="butt" fill="none"/>
        <g stroke="#ffac29" stroke-width="28" fill="none">
          <path data-mz="active" d="M95 194H255"/><path data-mz="active" d="M385 194H545"/>
        </g>
        <g stroke="#ffffdd" opacity=".72" stroke-width="3">
          <path data-mz="trace" d="M95 194H255"/><path data-mz="trace" d="M385 194H545"/>
        </g>""" +
        ''.join(f'<g data-mz="zero" transform="translate({x} 194)"><use href="#mz-mode"/>'
                f'<text y="-40" fill="#0d3258">γ{n}</text></g>' for n, x in zip("₁₂₃₄", (95,255,385,545))) +
        _label(320,79,"φ₁ = π","#113253") + _label(320,290,"φ₂ = 0","#113253") +
        _wire("M237 356H363L349 349M363 356L349 363","#d88218",4) + _label(393,363,"Bₓ"))


def _exchange():
    banks = ["M101 34H419L260 173Z", "M430 54V336L282 195Z",
             "M101 356H419L260 217Z", "M90 54V336L238 195Z"]
    return ("""<rect x="87" y="37" width="346" height="326" rx="8" fill="#245587"/>
        <rect x="87" y="31" width="346" height="327" rx="8" fill="url(#mz-glass)"/>""" +
        ''.join(f'<path d="{d}" fill="url(#mz-blue)" stroke="#548dc6" stroke-width="2"/>' for d in banks) +
        ''.join(_label(x,y,'φ'+i) for i,x,y in zip("₁₂₃₄",(260,380,260,140),(95,202,307,202))) +
        _wire('M101 47L419 343M101 343L419 47','#2e629a',17) +
        """<g stroke="#ffac29" stroke-width="17" fill="none">
          <path data-mz="switch" d="M119 64L193 133"/><path data-mz="switch" d="M119 326L193 257"/>
        </g>
        <g fill="none" stroke="#375f86" stroke-width="4">
          <path d="M162 34V15H46V116H90M90 274H46V375H162V356M354 34V15H524V112
            c-42 0-42-18-21-18s21 32 0 32-21-18 21-18V164M524 226V375H354V356"/>
          <path d="M502 164H546M502 177H546M524 177V196
            c-31 0-31 10 0 10s31 10 0 10-31 10 0 10"/>
          <path d="M582 136V158c-30 0-30 18 0 18s30 18 0 18-30 18 0 18 30 18 0 18V254
            M564 254H600M571 263H593M578 272H586"/>
        </g>
        <path data-mz="read" d="M354 34V15H524V98M582 135V248" fill="none" stroke="#ffa428"
            stroke-width="5" stroke-dasharray="36 350" opacity="0"/>
        <circle data-mz="flash" cx="153" cy="95" r="60" opacity="0" fill="url(#mz-halo)"/>
        """ +
        ''.join(f'<g data-mz="exchange" transform="translate({x} {y})"><use href="#mz-mode"/>'
                f'<text y="{dy}" x="{dx}">γ{n}</text></g>'
                for n, x, y, dx,dy in zip("₁₂₃₄",(119,193,193,119),(64,133,257,326),(39,36,0,39),(0,7,43,13))))


def _logic():
    colors = ["#235887", "#f49a23", "#449ce1", "#357f94"]
    out = []
    # World lines in a fixed-parity four-Majorana encoding, up to overall phases.
    # B12² ~ Z, B12 B23 B12 ~ H. Show a separate circuit for the two-qubit gate.
    y = [82,128,174,220]
    for i, n in enumerate("₁₂₃₄"):
        out.append(_label(57,y[i]+7,"γ"+n))
    for x, w, title in [(92,168,'Z'),(291,255,'H')]:
        out += [_wire(f"M{x} 48V39h{w}v9","#83afce",2.5),
                f'<rect x="{x+w/2-24}" y="12" width="48" height="44" rx="8" fill="url(#mz-side)"/>',
                _label(x+w/2,42,title,"white")]
    lane = list(range(4))
    for i, pair in enumerate((0,0,0,1,0)):
        x = 86+94*i
        for k in [pair+1, *[a for a in range(4) if a not in (pair,pair+1)], pair]:
            j = pair*2+1-k if k in (pair,pair+1) else k
            d = f"M{x} {y[k]}C{x+49} {y[k]} {x+45} {y[j]} {x+94} {y[j]}"
            if k == pair:
                out.append(_wire(d, "#f7fbff", 16))
            out.append(_wire(d, colors[lane[k]], 7))
        lane[pair],lane[pair+1] = lane[pair+1],lane[pair]
    out += [f'<use data-mz="braid" href="#mz-mode" transform="translate(86 {v}) scale(.76)"/>' for v in y]
    out += [
        _wire("M55 254H585","#b5cee3"),
        _label(57,301,'q₁'), _label(57,357,'q₂'),
        _wire("M86 294H556M86 350H556M340 294V350","#26588d",4),
        '<circle cx="340" cy="294" r="9" fill="#26588d"/>',
        '<circle cx="340" cy="350" r="16" stroke="#26588d" fill="none" stroke-width="4"/>',
        _wire("M340 350V366","#26588d",4),
        _label(239,330,"CNOT"),
        '<circle data-mz="couple" cx="340" cy="322" r="65" fill="url(#mz-halo)" opacity="0"/>',
        '<path data-mz="pair" d="M86 294H556M86 350H556" fill="none" stroke="#ffac29" '
        'stroke-width="6" stroke-dasharray="46 470" opacity="0"/>'
    ]
    return ''.join(out)


def _chip():
    tile = """<g id="mz-tile">
      <rect x="-57" y="-57" width="114" height="119" rx="9" fill="#0f2644"/>
      <rect x="-56" y="-56" width="112" height="112" rx="9" fill="url(#mz-metal)"/>
      <rect x="-47" y="-47" width="94" height="94" rx="3" fill="url(#mz-al)" stroke="#1b578e" stroke-width="3"/>
      <path d="M-45-45L45 45M-45 45L45-45" stroke="#22446e" stroke-width="17"/>
      <path d="M-45-45L45 45M-45 45L45-45" stroke="#ffbb47" stroke-width="6"/>
      <circle r="8" fill="#fff1b6"/>
    </g>"""
    out = ['<defs>'+tile+'</defs><g transform="matrix(.992 .145 -.256 .847 111 18)">',
           '<rect x="0" y="17" width="500" height="318" rx="15" fill="#102e4b"/>',
           '<rect y="7" width="500" height="318" rx="15" fill="url(#mz-metal)"/>',
           '<rect width="500" height="318" rx="15" fill="url(#mz-base)" stroke="#507cad" stroke-width="2"/>',
           '<rect x="29" y="29" width="442" height="260" rx="4" fill="none" stroke="#5088b4" stroke-width="2"/>']
    for x in range(31,478,21):
        for y in (15,303):
            out.append(f'<use href="#mz-pad" x="{x}" y="{y}"/>')
    for y in range(33,289,21):
        for x in (15,485):
            out.append(f'<use href="#mz-pad" transform="translate({x} {y}) rotate(90)"/>')
    for side in ('', 'translate(500 318) rotate(180)'):
        out.append(f'<g transform="{side}">')
        for i in range(5):
            d = (f"M15 {54+i*21}h{25+i*4}l{25-i*4} {25-i*4}H115"
                 f"M{94+i*21} 15v69M{94+i*21} 303v-67"
                 f"M151 {58+i*16}H{215+i*5}l26 26H367"
                 f"M15 {180+i*21}h35l{25-i*4} {-25+i*4}H115")
            out.append(_wire(d, "#de9c46", 3))
        out.append(_wire("M182 114L227 159H250M182 204L227 159", "#f9c261", 4))
        out.append('</g>')
    out.append('<circle cx="250" cy="159" r="12" fill="url(#mz-gold)" stroke="#694a14" stroke-width="3"/>')
    signals = ("M15 96H48L65 113H142L159 90H225L251 116H358",
               "M485 222H452L435 205H358L341 228H275L249 202H142",
               "M485 54H450L441 63H358", "M15 264H50L59 255H142")
    for d in signals:
        out.append(_wire(d,"#ffeda8",5,'data-mz="pulse" stroke-dasharray="68 400"'))
    for x,y in ((142,94),(358,224),(358,94),(142,224)):
        out += [f'<use href="#mz-tile" x="{x}" y="{y}"/>',
                f'<circle data-mz="qubit" cx="{x}" cy="{y}" r="47" fill="url(#mz-halo)" opacity="0"/>']
    out += ['</g>']
    return ''.join(out)


def _system(zh):
    # Suspended control lines and thermal stages of a dilution refrigerator.
    out = ['<ellipse cx="234" cy="348" rx="139" ry="24" fill="#143559" opacity=".08"/>']
    for i, (cy, r) in enumerate([(44,153),(116,133),(186,115),(253,93),(321,78)]):
        ry = round(.212*r)
        if i:
            for dx in (-1,1):
                x = 234+dx*(r-16)
                out += [f'<rect x="{x-6}" y="{cy-72}" width="12" height="81" fill="url(#mz-metal)"/>',
                        f'<ellipse cx="{x}" cy="{cy-55}" rx="9" ry="4" fill="url(#mz-edge)"/>']
        out += [f'<path d="M{234-r} {cy}a{r} {ry} 0 0 0 {2*r} 0v12a{r} {ry} 0 0 1 {-2*r} 0Z" fill="url(#mz-edge)"/>',
                f'<ellipse cx="234" cy="{cy}" rx="{r}" ry="{ry}" fill="url(#mz-gold)" stroke="#eaae51"/>',
                f'<ellipse cx="234" cy="{cy}" rx="{r-12}" ry="{ry-4}" fill="none" stroke="#fff6c9" stroke-width="2"/>']
        for a in range(0,360,30):
            x=234+cos(a*pi/180)*(r-7)
            y=cy+sin(a*pi/180)*(ry-1.5)
            out.append(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="3.6" ry="1.75" fill="#9b5a1d"/>')
        if not i:
            for x in range(174,304,24):
                out += [f'<rect x="{x-6}" y="26" width="12" height="20" fill="url(#mz-metal)"/>',
                        f'<ellipse cx="{x}" cy="26" rx="6" ry="3" fill="#386596"/>']
        if i:
            for j in range(-3,4):
                x = 234 + j * (r-35)//3
                top = cy-44
                out += [_wire(f"M{x+6*j} {top} Q{x+6*j} {cy-20} {x} {cy+5}", "#2e5784", 5),
                        _wire(f"M{x+6*j-1} {top} Q{x+6*j-1} {cy-20} {x-1} {cy+5}", "#83c6f5", 2),
                        f'<rect x="{x-5}" y="{cy-7}" width="10" height="14" rx="2" fill="url(#mz-metal)"/>']
    out += ['<path d="M183 348L235 338L285 348V356L235 366L183 356Z" fill="#1e4469"/>',
            '<path d="M183 348L235 338L285 348L235 359Z" fill="url(#mz-blue)" stroke="#efb144" stroke-width="3"/>',
            '<circle data-mz="cold" cx="235" cy="348" r="46" fill="url(#mz-halo)"/>']
    labels = ('制备', '操控', '读出') if zh else ('Prepare', 'Operate', 'Read out')
    for i, (title,y) in enumerate(zip(labels,(83,185,287))):
        out += [_wire(f'M{383-i*32} {y}H450', "#6591b6", 2),
                f'<g data-mz="operation"><circle cx="{383-i*32}" cy="{y}" r="7" fill="#e98215"/>',
                _label(521,y+8,title), '</g>']
    for sign in (-1,1):
        path = f'M{234+sign*140} 65Q{234+sign*150} 225 {234+sign*62} 326L234 348'
        out.append(_wire(path, "#3f78ad", 4))
        out.append(_wire(path, "#ffab26", 6, 'data-mz="coldwave" stroke-dasharray="48 390"'))
    return ''.join(out)


def svg(zh: bool):
    scenes = [_heterostructure(), _junction(), _exchange(), _logic(), _chip(), _system(zh)]
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 390" text-anchor="middle" '
            'font-family="Segoe UI, Microsoft YaHei, sans-serif" font-size="24" font-weight="600" '
            'fill="#173e68" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
            '<defs>' + _defs() + '</defs>' +
            ''.join(f'<g data-mz="frame" opacity="{int(i == 0)}">{body}</g>' for i, body in enumerate(scenes)) +
            '</svg>')
