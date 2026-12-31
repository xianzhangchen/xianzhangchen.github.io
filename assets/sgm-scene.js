/* y runs along the graphene constriction. Scan x across the throat, sweeping
   in both directions, and follow the same x coordinate on the response plot. */
(() => {
  const cache = new WeakMap();
  function prepare(svg) {
    const el = name => svg.querySelector('#sg-' + name);
    const profiles = [0, 1, 2].map(i => {
      const data = el('trace' + i).getAttribute('d').slice(1).split(' ');
      return data.map(pair => Number(pair.split(',')[1]));
    });
    const streams = [...el('flow').querySelectorAll('[stroke-dashoffset]')].map(node =>
      [node, Number(node.getAttribute('stroke-dashoffset'))]);
    const scene = { profiles, streams, spot: el('spot'), tip: el('tip'), d: el('d'),
      curve: el('curve'), ref: el('ref'), cursor: el('cursor'), point: el('point') };
    cache.set(svg, scene);
    return scene;
  }

  window.renderSGM = (svg, step, t) => {
    const s = cache.get(svg) || prepare(svg);
    if (s.step !== step) {
      s.d.textContent = 'd = ' + [20, 40, 100][step] + ' a₀';
      s.curve.setAttribute('href', '#sg-trace' + step);
      s.ref.setAttribute('opacity', step ? 1 : 0);
      s.step = step;
    }
    const x = -300 * Math.cos(2 * Math.PI * t);
    const v = x * 140 / 300;
    const a = x / 3;
    const j = (x + 300) / 5;
    const k = Math.min(Math.floor(j), 119);
    const points = s.profiles[step];
    const b = points[k] + (j - k) * (points[k + 1] - points[k]);
    s.cursor.setAttribute('d', 'M' + a + ' 0V66');
    s.point.setAttribute('cx', a);
    s.point.setAttribute('cy', b);
    s.tip.setAttribute('transform', 'translate(' + (320 + .47 * v) + ' ' + (212 + .54 * v) + ')');
    s.spot.setAttribute('transform', 'translate(0 ' + v + ') scale(' + [.71, 1.22, 2.12][step] + ')');
    for (const [node, base] of s.streams) node.setAttribute('stroke-dashoffset', base - t * 704);
  };
})();
