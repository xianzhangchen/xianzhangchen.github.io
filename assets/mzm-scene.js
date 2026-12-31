// Six scenes, each seekable in normalized time. The page owns the animation clock.
(() => {
  const cache = new WeakMap();
  const attr = (node, name, value) => node.setAttribute(name, value);
  const move = (node, x, y, scale = 1) =>
    attr(node, "transform", "translate(" + x + " " + y + ") scale(" + scale + ")");
  const alpha = (node, value) => attr(node, "opacity", value);
  function ease(t, start, end) {
    const u = Math.max(0, Math.min(1, (t - start) / (end - start)));
    return u * u * (3 - 2 * u);
  }

  function layers(el, t) {
    const extent = Math.sin(Math.PI * ease(t, 0, .72)) ** 2;
    el.slab.forEach((node, i) => move(node, 0, (2.6 - i) * extent * 9));
    attr(el.leads[0], "d", "M364 " + (123 - 30.6*extent) + "L419 51H449M554 " +
      (173 - 21.6*extent) + "L595 132V117M526 " + (220 - 3.6*extent) + "L577 271V300");
    el.bias.forEach((node, i) => alpha(node, Math.exp(-((i + .7 - t * 7) ** 2))));
  }

  function junction(el, t) {
    const bend = ease(t, .39, .75);
    const edge = 194 + 32 * bend;
    const mid = edge - 94 * bend;
    const path = (x, y, dx, dy) => "M" + x + " " + y + "L" + dx + " " + dy;
    attr(el.bank[0], "d", "M54 " + (edge-23) + "V51Q54 43 62 43H578Q586 43 586 51V" +
      (edge-23) + "L320 " + (mid-23) + "Z");
    attr(el.bank[1], "d", "M54 " + (edge+23) + "V306Q54 314 62 314H578Q586 314 586 306V" +
      (edge+23) + "L320 " + (mid+23) + "Z");
    attr(el.lane[0], "d", path(54, edge, 320, mid) + "L586 " + edge);
    const span = 35 + 52 * ease(t, 0, .37) - 21 * ease(t, .71, .94);
    [179,461].forEach((x, i) => {
      const a = x - span, b = x + span;
      const y = x => mid + Math.abs(320 - x) * (edge - mid) / 266;
      const d = path(a, y(a), b, y(b));
      attr(el.active[i], "d", d);
      attr(el.trace[i], "d", d);
      move(el.zero[2*i], a, y(a));
      move(el.zero[2*i+1], b, y(b));
    });
  }

  function exchange(el, t) {
    // The free upper-right arm holds γ₂ while γ₃ crosses to the other side.
    const first = ease(t, .03, .24);
    const second = ease(t, .24, .45);
    const third = ease(t, .45, .66);
    const fuse = ease(t, .67, .79);
    const outer = 141 - 37 * fuse;
    const inner = 67 + 37 * fuse;
    const arm = (x, y) => [260 + x, 195 + y * 148/159];
    const a = arm(-outer, -outer);
    const b = arm(67 * (2 * first - 2 * third - 1), -67 * (1 - 2 * third));
    if (first < 1) b[1] = 195 - Math.abs(b[0]-260) * 148/159;
    const c = arm(-Math.abs(1 - 2 * second) * inner, (1 - 2 * second) * inner);
    const d = arm(-141, 141);
    // Switch the connected segments at the junction, leaving the outer modes fixed.
    const hub = "L260 195L";
    const top = first < .5 ? "L" + b :
      second < .5 ? hub + b : "L" + c;
    const bottom = second < .5 ? "L" + c : third < .5 ? hub + b : "L" + b;
    attr(el.switch[0], "d", "M" + a + top);
    alpha(el.switch[0], 1 - ease(fuse, .2, 1));
    attr(el.switch[1], "d", "M" + d + bottom);
    [a,b,c,d].forEach(([x,y], i) => {
      move(el.exchange[i], x, y);
      alpha(el.exchange[i], i === 0 || i === 2 ? 1 - ease(fuse, .2, 1) : 1);
    });
    alpha(el.flash[0], Math.exp(-(((t-.8)*14) ** 2)));
    alpha(el.read[0], ease(t, .75, .81));
    attr(el.read[0], "stroke-dashoffset", 36 - 384 * ease(t,.76,1));
  }

  function logic(el, t) {
    const x = Math.min(4.999999, 5 * ease(t, .02, .74));
    const part = Math.floor(x), u = x - part;
    const order = [0,1,2,3];
    for (const [i, k] of [0,0,0,1,0].entries()) {
      if (i < part) {
        [order[k],order[k+1]] = [order[k+1],order[k]];
        continue;
      }
      // Parameterize the same cubic curves as the world lines.
      const dx = 147*u*(1-u)**2 + 135*u*u*(1-u) + 94*u**3;
      order.forEach((index, lane) => {
        const delta = lane === k ? 1 : lane === k+1 ? -1 : 0;
        move(el.braid[index], 86 + 94*part + dx, 82 + 46*(lane+delta*ease(u,0,1)), .76);
      });
      break;
    }
    alpha(el.couple[0], .84 * Math.exp(-(((t-.856)*29)**2)));
    alpha(el.pair[0], ease(t, .71, .74));
    attr(el.pair[0], "stroke-dashoffset", 46 - 516*ease(t,.73,.98));
  }

  function chip(el, t) {
    el.pulse.forEach((node, i) => {
      const phase = (t * 1.8 + (i > 1 ? .5 : 0)) % 1;
      attr(node, "stroke-dashoffset", 68 - phase * (i > 1 ? 200 : 430));
      alpha(el.qubit[i], Math.sin(Math.PI * phase) ** 2);
    });
  }

  function cryostat(el, t) {
    el.operation.forEach((node, i) => alpha(node, .44+.56*Math.exp(-(((i+.5-t*3)*1.7)**2))));
    alpha(el.cold[0], Math.exp(-(((t-.51)*6)**2)));
    el.coldwave.forEach((node, i) => {
      const p = i ? 1-ease(t,.56,.95) : ease(t,.04,.44);
      attr(node, "stroke-dashoffset", 48 - 411*p);
      alpha(node, Math.min(1, p*12, (1-p)*12));
    });
  }

  const draw = [layers, junction, exchange, logic, chip, cryostat];
  window.renderMZM = function(svg, step, t) {
    let el = cache.get(svg);
    if (!el) {
      el = Object.create(null);
      for (const node of svg.querySelectorAll("[data-mz]")) {
        const name = node.getAttribute("data-mz");
        (el[name] ||= []).push(node);
      }
      cache.set(svg, el);
    }
    // A paused scene starts at t=0, so only cross-fade at the end.
    const blend = ease(t, .965, 1);
    const next = (step + 1) % draw.length;
    draw[step](el,t);
    if (blend > 0) draw[next](el,0);
    el.frame.forEach((node, i) => alpha(node, i === step ? 1-blend : i === next ? blend : 0));
  };
})();
