/* Zeitoun — shared behaviour for every page. */
(function () {
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var hdr = document.querySelector('header.site');
  function onScroll() {
    if (hdr) hdr.classList.toggle('stuck', window.scrollY > 8);
    var bar = document.getElementById('mbar');
    if (bar) bar.classList.toggle('show', window.scrollY > 320);
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  var burger = document.getElementById('burger'), mmenu = document.getElementById('mmenu');
  if (burger && mmenu) {
    burger.addEventListener('click', function () {
      var open = mmenu.classList.toggle('open');
      burger.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    Array.prototype.forEach.call(mmenu.querySelectorAll('a'), function (a) {
      a.addEventListener('click', function () { mmenu.classList.remove('open'); burger.setAttribute('aria-expanded', 'false'); });
    });
  }

  var rev = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window && !reduce) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.06 });
    Array.prototype.forEach.call(rev, function (el) { io.observe(el); });
  } else {
    Array.prototype.forEach.call(rev, function (el) { el.classList.add('in'); });
  }

  /* counters */
  function arabic(x) { return String(x).replace(/[0-9]/g, function (d) { return '٠١٢٣٤٥٦٧٨٩'[+d]; }); }
  function runCounter(el) {
    var target = parseFloat(el.getAttribute('data-count'));
    var final = el.getAttribute('data-final') || String(target);
    var done = false;
    function finish() { if (done) return; done = true; el.textContent = final; }
    if (reduce) { finish(); return; }
    var t0 = Date.now(), dur = 1300;
    var timer = setInterval(function () {
      var p = Math.min(1, (Date.now() - t0) / dur), eased = 1 - Math.pow(1 - p, 3), v = target * eased;
      if (p >= 1) { clearInterval(timer); finish(); return; }
      el.textContent = target % 1 ? arabic(v.toFixed(1)) : arabic(Math.round(v).toLocaleString('en-US'));
    }, 50);
    setTimeout(finish, dur + 250);
  }
  var nums = document.querySelectorAll('[data-count]');
  if ('IntersectionObserver' in window) {
    var io2 = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { runCounter(e.target); io2.unobserve(e.target); } });
    }, { threshold: 0.4 });
    Array.prototype.forEach.call(nums, function (el) { io2.observe(el); });
  } else {
    Array.prototype.forEach.call(nums, function (el) { runCounter(el); });
  }

  /* lightbox */
  var lb = document.getElementById('lb');
  if (lb) {
    var lbimg = document.getElementById('lbimg'), lbcap = document.getElementById('lbcap');
    var figs = Array.prototype.slice.call(document.querySelectorAll('.gal figure[data-full]'));
    var idx = 0, last = null;
    function show(i) {
      idx = (i + figs.length) % figs.length;
      var f = figs[idx];
      lbimg.src = f.getAttribute('data-full');
      lbimg.alt = f.querySelector('img') ? f.querySelector('img').alt : '';
      lbcap.textContent = f.getAttribute('data-cap') || '';
      lb.classList.add('open'); document.body.style.overflow = 'hidden';
    }
    function close() { lb.classList.remove('open'); document.body.style.overflow = ''; if (last) last.focus(); }
    figs.forEach(function (f, i) {
      f.addEventListener('click', function () { last = f; show(i); });
      f.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); last = f; show(i); } });
    });
    document.getElementById('lbx').addEventListener('click', close);
    document.getElementById('lbp').addEventListener('click', function () { show(idx + 1); });
    document.getElementById('lbn').addEventListener('click', function () { show(idx - 1); });
    lb.addEventListener('click', function (e) { if (e.target === lb) close(); });
    document.addEventListener('keydown', function (e) {
      if (!lb.classList.contains('open')) return;
      if (e.key === 'Escape') close();
      if (e.key === 'ArrowRight') show(idx - 1);
      if (e.key === 'ArrowLeft') show(idx + 1);
    });
  }

  /* reservation form */
  var form = document.getElementById('reserveform');
  var party = '٢', time = '٨:٣٠م';
  var pchips = document.getElementById('partychips'), tchips = document.getElementById('timechips');
  function chipSet(container, onPick, initial) {
    if (!container) return;
    container.addEventListener('click', function (e) {
      var c = e.target.closest('.chip'); if (!c) return;
      Array.prototype.forEach.call(container.querySelectorAll('.chip'), function (x) { x.classList.remove('on'); });
      c.classList.add('on'); onPick(c.textContent.trim());
    });
  }
  chipSet(pchips, function (v) { party = v; });
  chipSet(tchips, function (v) { time = v; });

  if (form) { var submit = form.querySelector("[data-preview-submit]"); if (submit) submit.disabled = false; }
  if (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var name = form.elements.namedItem("name").value.trim(), phone = form.phone.value.trim();
      if (name.length < 2 || !form.elements.date.value) {
        (name.length < 2 ? form.elements.namedItem("name") : form.elements.date).focus();
        (name.length < 2 ? form.elements.namedItem("name") : form.elements.date).style.borderColor = '#c0392b';
        return;
      }
      var lines = ['معاينة طلب ترابيزة · زيتون', 'الاسم: ' + name, 'الموبايل: ' + phone,
                   'عدد الأفراد: ' + party, 'التاريخ: ' + (form.date.value || '—'), 'الساعة: ' + time];
      if (form.notes.value.trim()) lines.push('ملاحظات: ' + form.notes.value.trim());
      var view = form.querySelector(".demo-preview");
      if (view) { view.textContent = lines.filter(function(line) { return !line.includes("رقم غير حقيقي"); }).join("\n"); view.hidden = false; view.focus(); }
    });
  }
})();
