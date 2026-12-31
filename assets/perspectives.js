/* One clock per visible figure. The static SVGs remain readable without JS. */
(() => {
  const zh = document.documentElement.lang.startsWith('zh');
  const close = zh ? '关闭' : 'Close';
  const reduce = matchMedia('(prefers-reduced-motion: reduce)');
  const dialog = document.createElement('dialog');
  const canZoom = typeof dialog.showModal === 'function';
  const players = new Map();
  const update = () => players.forEach(player => player.update());
  let restore;
  if (canZoom) {
    dialog.className = 'viewer';
    document.body.append(dialog);
    dialog.addEventListener('click', e => {
      if (e.target === dialog) dialog.close();
    });
    dialog.addEventListener('close', () => {
      restore();
      dialog.replaceChildren();
      update();
    });
  }

  function open(title, content, onClose) {
    restore = onClose;
    dialog.setAttribute('aria-label', title);
    dialog.replaceChildren(content);
    dialog.showModal();
    update();
  }

  // Reuse the original element so SVG fragment references, player state
  // and keyboard focus survive opening and closing the enlarged view.
  function expandFilm(film, button) {
    if (dialog.open) return dialog.close();
    const marker = document.createElement('div');
    marker.className = 'film-placeholder';
    marker.style.height = film.offsetHeight + 'px';
    film.replaceWith(marker);
    const label = button.title;
    button.title = close;
    button.setAttribute('aria-label', close);
    open(film.getAttribute('aria-label'), film, () => {
      marker.replaceWith(film);
      button.title = label;
      button.setAttribute('aria-label', label);
      button.focus({ preventScroll: true });
    });
    button.focus({ preventScroll: true });
  }

  function setup(film) {
    const render = window['render' + film.dataset.scene];
    if (!render) return;
    const art = film.querySelector('.film-art');
    const svg = art.querySelector('svg');
    const toggle = film.querySelector('.film-play');
    const zoom = film.querySelector('.film-expand');
    const notes = [...film.querySelectorAll('.film-note')];
    const buttons = [...film.querySelectorAll('.film-step')];
    const duration = 4800;
    let paused = reduce.matches;
    let frame = 0, prev = 0, shown = -1;
    let step = 0, phase = paused ? .31 : .07;
    const player = { visible: !('IntersectionObserver' in window), update };
    players.set(film, player);
    film.querySelector('.film-bar').hidden = false;
    for (const note of notes) note.hidden = false;

    function paint() {
      if (step !== shown) {
        buttons.forEach((button, i) => {
          button.setAttribute('aria-current', String(step === i));
          button.style.setProperty('--played', i < step ? 1 : 0);
          notes[i].setAttribute('aria-hidden', String(step !== i));
        });
        shown = step;
      }
      buttons[step].style.setProperty('--played', phase);
      render(svg, step, phase);
    }

    function tick(now) {
      frame = requestAnimationFrame(tick);
      if (!prev) prev = now;
      if (now - prev < 32) return;
      phase += Math.min(100, now - prev) / duration;
      prev = now;
      if (phase >= 1) {
        phase -= 1;
        step = (step + 1) % notes.length;
      }
      paint();
    }

    function update() {
      const active = !document.hidden && !paused && (dialog.open ? dialog.contains(film) : player.visible);
      if (active && !frame) frame = requestAnimationFrame(tick);
      if (!active && frame) {
        cancelAnimationFrame(frame);
        prev = frame = 0;
      }
      film.classList.toggle('film-paused', paused);
      toggle.title = paused ? (zh ? '播放' : 'Play') : (zh ? '暂停' : 'Pause');
      toggle.setAttribute('aria-label', toggle.title);
    }
    function seek(index) {
      step = (index + notes.length) % notes.length;
      phase = paused ? .31 : .07;
      paint();
    }
    toggle.addEventListener('click', () => {
      paused = !paused;
      update();
    });
    buttons.forEach((button, i) => button.addEventListener('click', () => seek(i)));
    film.addEventListener('keydown', e => {
      if (e.key !== 'ArrowLeft' && e.key !== 'ArrowRight') return;
      e.preventDefault();
      seek(step + (e.key === 'ArrowRight' ? 1 : -1));
      if (buttons.includes(e.target)) buttons[step].focus({ preventScroll: true });
    });
    if (canZoom) {
      const expand = () => expandFilm(film, zoom);
      art.addEventListener('click', expand);
      zoom.addEventListener('click', expand);
      art.classList.add('film-zoomable');
    } else zoom.hidden = true;
    reduce.addEventListener('change', e => {
      if (e.matches) {
        paused = true;
        update();
      }
    });
    paint();
    update();
  }

  document.querySelectorAll('[data-scene]').forEach(setup);
  if ('IntersectionObserver' in window) {
    const observer = new IntersectionObserver(entries => {
      for (const entry of entries) {
        const player = players.get(entry.target);
        player.visible = entry.isIntersecting;
        player.update();
      }
    });
    players.forEach((_, film) => observer.observe(film));
  }
  document.addEventListener('visibilitychange', update);

  // Keep each image link usable offline, in a new tab and without JavaScript.
  if (!canZoom) return;
  document.querySelectorAll('[data-zoom]').forEach(link => {
    link.setAttribute('aria-haspopup', 'dialog');
    link.addEventListener('click', e => {
      if (e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
      e.preventDefault();
      const work = link.closest('.work');
      const name = work.querySelector('h3').textContent;
      const title = link.classList.contains('work-figure') ? name : name + ' · ' + link.textContent.replace(' ↗', '');
      const sheet = document.createElement('figure');
      sheet.className = 'print-figure';
      const bar = document.createElement('figcaption');
      const quit = document.createElement('button');
      quit.type = 'button';
      quit.setAttribute('aria-label', close);
      quit.textContent = '×';
      quit.addEventListener('click', () => dialog.close());
      bar.append(title, quit);
      const original = document.createElement('a');
      original.href = link.href;
      original.title = zh ? '查看原图' : 'View full resolution';
      original.target = '_blank';
      original.rel = 'noopener';
      const illustration = link.querySelector('svg');
      if (illustration) {
        original.append(illustration.cloneNode(true));
      } else {
        const img = new Image();
        img.src = link.href;
        img.alt = link.dataset.alt;
        original.append(img);
      }
      sheet.append(bar, original);
      open(title, sheet, () => link.focus({ preventScroll: true }));
    });
  });
})();
