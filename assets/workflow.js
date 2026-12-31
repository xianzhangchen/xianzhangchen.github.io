/* The two routes share three opening steps and return to a new observation. */
(() => {
  'use strict';
  const story = document.querySelector('.story');
  if (!story) return;
  const view = story.querySelector('.transport');
  const play = story.querySelector('.play');
  const motion = matchMedia('(prefers-reduced-motion: reduce)');
  const narration = story.querySelector('.narration');
  const buttons = [...story.querySelectorAll('[data-step]')];
  const more = story.querySelector('.more-research');
  const morePath = more.getAttribute('href');
  const language = document.querySelector('.lang[data-pair="1"]');
  const trunk = ['observe', 'model', 'predict'];
  const cycle = [...trunk, 'measure', 'experiment', 'discovery', ...trunk, 'control', 'prototype', 'limit'];
  const selected = cycle.indexOf(new URLSearchParams(location.search).get('step'));
  let index = 0, timer, inView = true, auto = selected < 0 && !motion.matches;

  const tip = story.querySelector('.probe-control');
  const head = story.querySelector('.probe-move');
  const label = story.querySelector('.probe-label');
  const scan = story.querySelector('.scan-line');
  const lines = [...story.querySelectorAll('[data-channel]')];
  let position = 0, drag = null, frame;

  function syncLinks() {
    const step = cycle[index];
    if (morePath !== '#cases') more.href = morePath + (auto ? '' : '?step=' + step);
    if (language) {
      const dest = new URL(language.href);
      if (auto) dest.searchParams.delete('step');
      else dest.searchParams.set('step', step);
      language.href = dest.href;
    }
  }

  // Match the projection in scripts/device.py. This is a qualitative illustration.
  function moveTip(value) {
    const x = Math.max(-100, Math.min(100, Math.round(value)));
    if (position === x) return;
    position = x;
    const translation = 'translate(' + x * .91 + ' ' + -x * .265 + ')';
    head.setAttribute('transform', translation);
    tip.setAttribute('transform', translation);
    tip.setAttribute('aria-valuenow', String(x));
    label.style.translate = x * .91 + 'px ' + -x * .265 + 'px';
    scan.setAttribute('transform', 'translate(' + x * .78 + ' 0)');
    for (const line of lines) {
      const i = Number(line.dataset.channel);
      const bend = (i >= 0 ? 1 : -1) * (43 - Math.abs(i) * 6);
      let path = 'M';
      for (let u = -175; u <= 175; u += 10) {
        const v = i * 16 + bend * Math.exp(-(((u - x) / 75) ** 2));
        path += (380 + .91 * u + .52 * v).toFixed(1) + ',' +
                (217 - .265 * u + .463 * v).toFixed(1) + ' ';
      }
      line.setAttribute('d', path);
    }
  }

  function sweep() {
    const start = performance.now(), phase = Math.asin(-position / 100);
    let last = 0;
    function animate(now) {
      if (now - last > 40) {
        moveTip(-100 * Math.sin(phase + (now - start) * Math.PI / 3100));
        last = now;
      }
      frame = requestAnimationFrame(animate);
    }
    frame = requestAnimationFrame(animate);
  }

  function schedule() {
    syncLinks();
    clearTimeout(timer);
    cancelAnimationFrame(frame);
    const active = auto && inView && !document.hidden;
    story.classList.toggle('playing', auto);
    story.classList.toggle('animating', active);
    play.title = auto ? play.dataset.pause : play.dataset.play;
    play.setAttribute('aria-label', play.title);
    narration.setAttribute('aria-live', auto ? 'off' : 'polite');
    if (active) {
      timer = setTimeout(() => go(index + 1), 7400);
      if (!motion.matches && ['measure', 'experiment'].includes(cycle[index])) sweep();
    }
  }

  function go(next) {
    index = (next + cycle.length) % cycle.length;
    const key = cycle[index];
    moveTip(0);
    story.dataset.stage = key;
    for (const node of buttons) node.setAttribute('aria-pressed', String(node.dataset.step === key));
    for (const caption of story.querySelectorAll('[data-caption]')) caption.hidden = caption.dataset.caption !== key;
    for (const detail of story.querySelectorAll('[data-detail]')) detail.hidden = detail.dataset.detail !== key;
    for (const wire of story.querySelectorAll('[data-link]')) wire.classList.toggle('active', wire.dataset.link === key);
    schedule();
  }

  function manual(i) {
    auto = false;
    go(i);
  }

  function pause() {
    auto = false;
    schedule();
  }

  tip.addEventListener('pointerdown', event => {
    if (!event.isPrimary || event.button !== 0) return;
    const scale = tip.getScreenCTM().a;
    if (!scale) return;
    pause();
    drag = { pointer: event.pointerId, origin: event.clientX, start: position, scale };
    tip.setPointerCapture(event.pointerId);
  });
  tip.addEventListener('pointermove', event => {
    if (drag && event.pointerId === drag.pointer) {
      moveTip(drag.start + (event.clientX - drag.origin) / (.91 * drag.scale));
    }
  });
  tip.addEventListener('lostpointercapture', () => { drag = null; });
  tip.addEventListener('focus', pause);
  tip.addEventListener('keydown', event => {
    const values = {ArrowLeft: position - 10, ArrowRight: position + 10,
      ArrowUp: position + 10, ArrowDown: position - 10, Home: -100, End: 100};
    if (Object.hasOwn(values, event.key)) {
      event.preventDefault();
      event.stopPropagation();
      pause();
      moveTip(values[event.key]);
    }
  });

  buttons.forEach(node => node.addEventListener('click', () => {
    const stage = node.dataset.step;
    manual(cycle.indexOf(stage, index >= 6 && trunk.includes(stage) ? 6 : 0));
    if (view.getBoundingClientRect().top < 65) {
      view.scrollIntoView({block: 'center', behavior: motion.matches ? 'instant' : 'smooth'});
    }
  }));
  story.querySelector('.prev').addEventListener('click', () => manual(index - 1));
  story.querySelector('.next').addEventListener('click', () => manual(index + 1));
  play.addEventListener('click', () => {
    auto = !auto;
    schedule();
  });
  view.addEventListener('keydown', event => {
    if (event.key === 'ArrowLeft' || event.key === 'ArrowRight') {
      event.preventDefault();
      manual(index + (event.key === 'ArrowLeft' ? -1 : 1));
    }
  });
  document.addEventListener('visibilitychange', schedule);
  window.addEventListener('hashchange', syncLinks);
  motion.addEventListener('change', pause);
  if ('IntersectionObserver' in window) {
    new IntersectionObserver(([entry]) => {
      if (entry.isIntersecting !== inView) {
        inView = entry.isIntersecting;
        schedule();
      }
    }).observe(view);
  }
  tip.setAttribute('tabindex', '0');
  story.querySelector('.player').hidden = false;
  story.classList.add('interactive');
  go(selected < 0 ? 0 : selected);
})();
