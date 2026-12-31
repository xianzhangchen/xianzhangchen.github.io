/* Apply a saved palette before the stylesheet paints. */
(function () {
  var allowed = ['edge', 'academic', 'github', 'teal-gold', 'slate-blue', 'ivory-navy', 'graphite-lilac'];
  var theme;
  try {
    if (window.localStorage.getItem('xz-mode') === 'dark') document.documentElement.dataset.mode = 'dark';
  } catch (error) {}
  try { theme = window.localStorage.getItem('academic-site-theme'); } catch (error) {}
  if (allowed.indexOf(theme) === -1) {
    theme = document.documentElement.getAttribute('data-default-theme');
    if (allowed.indexOf(theme) === -1) theme = 'edge';
  }
  document.documentElement.setAttribute('data-theme', theme);
})();
