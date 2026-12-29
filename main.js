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

  // 5. site-visit form: "Send request" saves the enquiry in the Taqwa dashboard.
  //    WhatsApp and email open a ready-to-send message instead and need no server.
  var form = document.getElementById('visitForm');
  if (form) {
    var ENQUIRY_URL = 'https://app.taqwa-adltd.workers.dev/api/enquiry';
    var WA = '8801931877470', MAIL = 'taqwa.adltd@gmail.com';
    var err = document.getElementById('visitErr'), done = document.getElementById('visitOk');
    var fail = function (text) { err.textContent = text; err.hidden = false; };
    var sendToTeam = function (button) {
      if (!form.elements.consent.checked) { fail('Please tick the box so that we may contact you.'); form.elements.consent.focus(); return; }
      var body = { consent: true };
      ['name', 'phone', 'project', 'want', 'day', 'msg'].forEach(function (n) { body[n] = val(n); });
      body.company = val('leave_empty'); // only a robot fills this in
      button.disabled = true;
      fetch(ENQUIRY_URL, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body) })
        .then(function (r) { return r.json().then(function (a) { if (!r.ok) throw new Error(a.error); }); })
        .then(function () { form.reset(); done.textContent = 'Thank you. Your request has reached our team, and we will contact you.'; done.hidden = false; done.scrollIntoView({ block: 'nearest' }); })
        .catch(function (e) { fail(e instanceof TypeError || !e.message ? 'That did not go through. Please use WhatsApp or call us.' : e.message); })
        .then(function () { button.disabled = false; });
    };
    var val = function (n) { return (form.elements[n].value || '').trim(); };
    var build = function () {
      var lines = [
        'Hello Taqwa Architecture & Development Limited,',
        'I would like: ' + val('want'),
        'Project: ' + val('project'),
        'Name: ' + val('name'),
        'Phone: ' + val('phone')
      ];
      if (val('day')) lines.push('Preferred day and time: ' + val('day'));
      if (val('msg')) lines.push('Message: ' + val('msg'));
      return lines.join('\n');
    };
    form.elements.consent.addEventListener('change', function () { err.hidden = true; });
    form.addEventListener('click', function (e) {
      var b = e.target.closest('[data-send]');
      if (!b) return;
      var ok = true;
      ['name', 'phone'].forEach(function (n) {
        var bad = !val(n);
        form.elements[n].setAttribute('aria-invalid', bad ? 'true' : 'false');
        if (bad) ok = false;
      });
      err.hidden = ok; done.hidden = true;
      err.textContent = 'Please add your name and phone number.';
      if (!ok) { form.querySelector('[aria-invalid="true"]').focus(); return; }
      if (b.getAttribute('data-send') === 'team') { sendToTeam(b); return; }
      var text = build();
      if (b.getAttribute('data-send') === 'wa') {
        window.open('https://wa.me/' + WA + '?text=' + encodeURIComponent(text), '_blank', 'noopener');
      } else {
        window.location.href = 'mailto:' + MAIL + '?subject=' + encodeURIComponent(val('want') + ': ' + val('project')) + '&body=' + encodeURIComponent(text);
      }
    });
  }
})();
