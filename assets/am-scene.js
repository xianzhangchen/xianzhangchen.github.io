// The parent player owns the clock. Seeking or switching languages must
// not depend on animation frames drawn before the current one.
(() => {
  const scenes = new WeakMap();

  function bind(svg) {
    const el = id => svg.querySelector('#am-' + id);
    const valley = name => ({
      spectrum: el(name + '-spectrum'),
      crossing: el(name + '-crossing'),
      label: el(name + '-label'),
      flow: el(name + '-flow'),
      trains: svg.querySelectorAll('[data-am-train="' + name + '"]'),
    });
    const scene = {
      alpha: valley('alpha'), beta: valley('beta'),
      far: el('beta-far'), near: el('beta-near'),
      gate: el('gate-control'), symbols: [el('ground'), el('positive'), el('negative')],
      count: el('count'), bias: el('bias'),
    };
    scenes.set(svg, scene);
    return scene;
  }

  function select(valley, enabled) {
    valley.spectrum.setAttribute('opacity', enabled ? 1 : .31);
    valley.label.setAttribute('opacity', enabled ? 1 : .56);
    valley.crossing.setAttribute('opacity', enabled ? 1 : 0);
    valley.flow.setAttribute('opacity', enabled ? 1 : 0);
  }

  window.renderAM = function (svg, step, t) {
    const s = scenes.get(svg) || bind(svg);
    if (step !== s.step) {
      s.step = step;
      s.gate.setAttribute('color', ['#466380', '#bd5b08', '#155faf'][step]);
      s.symbols.forEach((symbol, i) => symbol.setAttribute('opacity', i === step ? 1 : 0));
      s.count.textContent = step === 0 ? '2' : '';
      select(s.alpha, step !== 1);
      select(s.beta, step !== 2);
      // Separate the counterpropagating modes for legibility. The sole
      // surviving chiral mode is drawn directly on the ribbon perimeter.
      s.far.setAttribute('transform', 'translate(0 ' + (step === 1 ? -22 : 0) + ')');
      s.near.setAttribute('transform', 'translate(0 ' + (step === 1 ? 22 : 0) + ')');
      s.bias.setAttribute('stroke', step === 1 ? '#fff098' : '#a0dfff');
    }
    // Each local +x axis points along that edge's propagation direction.
    // Five periods per scene bring the packets back into register at t=1.
    const shift = 'translate(' + (98 * ((t * 5) % 1)).toFixed(2) + ' 0)';
    for (const valley of [s.alpha, s.beta]) {
      for (const train of valley.trains) train.setAttribute('transform', shift);
    }
    const pulse = Math.cos(6 * Math.PI * t);
    s.bias.setAttribute('opacity', step === 0 ? 0 : (.46 + .31 * pulse).toFixed(3));
  };
})();
