(function () {
  'use strict';

  var MOBILE_QUERY = '(max-width: 640px)';
  var MARGIN = 12;
  var GAP = 10;
  var DESKTOP_WIDTH = 420;
  var TYPE_SPEED = 16;

  var popup = null;
  var content = null;
  var activeLink = null;
  var typeTimer = null;
  var openScrollY = 0;

  function clamp(v, min, max) {
    return Math.max(min, Math.min(max, v));
  }

  function build() {
    if (popup) return;
    popup = document.createElement('div');
    popup.className = 'text-popup';
    popup.setAttribute('role', 'status');
    content = document.createElement('p');
    content.className = 'text-popup-content';
    popup.appendChild(content);
    document.body.appendChild(popup);
  }

  function stopTyping() {
    if (typeTimer) {
      clearInterval(typeTimer);
      typeTimer = null;
    }
  }

  function type(text) {
    stopTyping();
    var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    if (reduce) {
      content.textContent = text;
      return;
    }
    content.textContent = '';
    var i = 0;
    typeTimer = setInterval(function () {
      i++;
      content.textContent = text.slice(0, i);
      if (i >= text.length) stopTyping();
    }, TYPE_SPEED);
  }

  function pickRect(link, x, y) {
    var rects = link.getClientRects();
    if (typeof x === 'number' && typeof y === 'number') {
      for (var i = 0; i < rects.length; i++) {
        var r = rects[i];
        if (x >= r.left && x <= r.right && y >= r.top && y <= r.bottom) return r;
      }
    }
    return rects.length ? rects[0] : link.getBoundingClientRect();
  }

  function place(link, tapX, tapY) {
    var r = pickRect(link, tapX, tapY);
    var vw = window.innerWidth;
    var vh = window.innerHeight;
    var spaceBelow = vh - r.bottom;
    var below = spaceBelow >= 200 || spaceBelow >= r.top;
    var mobile = window.matchMedia(MOBILE_QUERY).matches;
    var cx = typeof tapX === 'number' ? tapX : r.left + r.width / 2;
    var originX;

    if (below) {
      popup.style.top = (r.bottom + GAP) + 'px';
      popup.style.bottom = 'auto';
    } else {
      popup.style.top = 'auto';
      popup.style.bottom = (vh - r.top + GAP) + 'px';
    }

    if (mobile) {
      popup.style.left = MARGIN + 'px';
      popup.style.right = MARGIN + 'px';
      popup.style.width = 'auto';
      originX = clamp(cx - MARGIN, 0, vw - MARGIN * 2);
    } else {
      var w = Math.min(DESKTOP_WIDTH, vw - MARGIN * 2);
      var left = clamp(r.left, MARGIN, vw - w - MARGIN);
      popup.style.left = left + 'px';
      popup.style.right = 'auto';
      popup.style.width = w + 'px';
      originX = clamp(cx - left, 0, w);
    }

    popup.style.transformOrigin = originX + 'px ' + (below ? '0' : '100%');
  }

  function open(link, tapX, tapY) {
    build();
    var text = link.getAttribute('data-popup-text') || '';
    if (!text) return;

    popup.classList.remove('open');
    place(link, tapX, tapY);
    void popup.offsetWidth;
    popup.classList.add('open');

    if (activeLink) activeLink.removeAttribute('aria-expanded');
    activeLink = link;
    link.setAttribute('aria-expanded', 'true');
    openScrollY = window.scrollY;
    type(text);
  }

  function close() {
    if (!popup) return;
    popup.classList.remove('open');
    stopTyping();
    if (activeLink) {
      activeLink.removeAttribute('aria-expanded');
      activeLink = null;
    }
  }

  document.addEventListener('click', function (e) {
    var link = e.target.closest ? e.target.closest('.text-popup-link') : null;

    if (link) {
      e.preventDefault();
      if (activeLink === link && popup && popup.classList.contains('open')) {
        close();
      } else {
        open(link, e.clientX, e.clientY);
      }
      return;
    }

    if (popup && !popup.contains(e.target)) close();
  });

  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') close();
  });

  window.addEventListener('scroll', function () {
    if (activeLink && Math.abs(window.scrollY - openScrollY) > 40) close();
  }, { passive: true });

  window.addEventListener('resize', close);
})();