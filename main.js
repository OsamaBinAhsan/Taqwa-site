// Monolith v2: three small behaviours, no dependencies.
// 1. Reveal sections as they scroll into view.
// 2. Update the elevation rail ("+36.00 PRACTICE") to match the section on screen.
// 3. Spawn the rising particles in the hero.

(function () {
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // 1. scroll reveal
  var revealEls = document.querySelectorAll('.rv');
  if ('IntersectionObserver' in window && !reduce) {
    var ro = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add('in'); ro.unobserve(e.target); }
      });
    }, { threshold: 0.12, rootMargin: '0px 0px -6% 0px' });
    revealEls.forEach(function (el) { ro.observe(el); });
  } else {
    revealEls.forEach(function (el) { el.classList.add('in'); });
  }

  // 2. elevation rail follows the section in the middle of the viewport
  var label = document.getElementById('railLabel');
  var sections = document.querySelectorAll('[data-level]');
  if ('IntersectionObserver' in window && label) {
    var current = null;
    var so = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (!e.isIntersecting || e.target === current) return;
        current = e.target;
        label.style.opacity = 0;
        window.setTimeout(function () {
          label.textContent = current.getAttribute('data-level');
          document.body.setAttribute('data-tone', current.getAttribute('data-tone') || 'light');
          label.style.opacity = 1;
        }, reduce ? 0 : 160);
      });
    }, { rootMargin: '-45% 0px -50% 0px' });
    sections.forEach(function (s) { so.observe(s); });
  }

  // 3. particles (deterministic spread so the pattern never looks random-clumped)
  var host = document.getElementById('particles');
  if (host && !reduce) {
    var frag = document.createDocumentFragment();
    for (var i = 0; i < 26; i++) {
      var p = document.createElement('i');
      var size = 3 + (i * 5) % 4;
      p.style.left = (40 + ((i * 37 + 11) % 60)) + '%';
      p.style.width = p.style.height = size + 'px';
      p.style.background = i % 3 ? '#2438FF' : '#141516';
      p.style.animationDuration = (10 + (i * 5) % 9) + 's';
      p.style.animationDelay = '-' + ((i * 3) % 14) + 's';
      frag.appendChild(p);
    }
    host.appendChild(frag);
  }

  // 4. pause control for the ambient motion (particles, scrolling ruler)
  var pb = document.getElementById('pause');
  if (pb) {
    pb.addEventListener('click', function () {
      var on = document.body.classList.toggle('paused');
      pb.setAttribute('aria-pressed', on ? 'true' : 'false');
      pb.textContent = on ? 'Play motion' : 'Pause motion';
    });
    if (reduce) pb.hidden = true;
  }
})();
