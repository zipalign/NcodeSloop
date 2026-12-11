(function () {
  const root = document.documentElement;
  const storageKey = 'theme-session';
  const query = window.matchMedia ? window.matchMedia('(prefers-color-scheme: light)') : null;

  function getSystemTheme() {
    return query && query.matches ? 'light' : 'dark';
  }

  function getSessionTheme() {
    try {
      const saved = sessionStorage.getItem(storageKey);
      return saved === 'light' || saved === 'dark' ? saved : null;
    } catch (error) {
      return null;
    }
  }

  function saveSessionTheme(theme) {
    try {
      sessionStorage.setItem(storageKey, theme);
    } catch (error) {}
  }

  function applyTheme(theme) {
    root.setAttribute('data-theme', theme);

    const toggle = document.getElementById('theme-toggle');
    if (toggle) {
      toggle.setAttribute('aria-pressed', theme === 'light' ? 'true' : 'false');
    }
  }

  try {
    localStorage.removeItem('theme');
  } catch (error) {}

  applyTheme(getSessionTheme() || getSystemTheme());

  if (query) {
    const onSystemChange = function () {
      if (!getSessionTheme()) applyTheme(getSystemTheme());
    };

    if (query.addEventListener) {
      query.addEventListener('change', onSystemChange);
    } else if (query.addListener) {
      query.addListener(onSystemChange);
    }
  }

  document.addEventListener('DOMContentLoaded', function () {
    const toggle = document.getElementById('theme-toggle');

    applyTheme(root.getAttribute('data-theme') || 'dark');

    if (!toggle) return;

    toggle.addEventListener('click', function () {
      const current = root.getAttribute('data-theme') || 'dark';
      const next = current === 'light' ? 'dark' : 'light';

      applyTheme(next);
      saveSessionTheme(next);
    });
  });
})();