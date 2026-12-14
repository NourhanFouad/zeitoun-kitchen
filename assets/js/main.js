(function () {
  var en = document.documentElement.lang === 'en';
  var hdr = document.getElementById('hdr');
  function onScroll() { if (window.scrollY > 40) hdr.classList.add('solid'); else hdr.classList.remove('solid'); }
  window.addEventListener('scroll', onScroll, { passive: true }); onScroll();

  var drawer = document.getElementById('drawer');
  var mb = document.getElementById('menubtn');
  if (mb) mb.addEventListener('click', function () { drawer.classList.toggle('open'); });
  drawer.querySelectorAll('a').forEach(function (a) { a.addEventListener('click', function () { drawer.classList.remove('open'); }); });

  var tabs = document.querySelectorAll('#tabs button');
  var groups = document.querySelectorAll('#menuGrid .mgroup');
  tabs.forEach(function (t) {
    t.addEventListener('click', function () {
      tabs.forEach(function (x) { x.classList.remove('on'); });
      t.classList.add('on');
      var cat = t.dataset.cat;
      groups.forEach(function (g) {
        g.style.display = (cat === 'all' || g.dataset.cat === cat) ? '' : 'none';
      });
    });
  });

  function single(groupId, btn) {
    document.querySelectorAll('#' + groupId + ' .chip').forEach(function (c) { c.classList.remove('on'); });
    btn.classList.add('on');
  }
  document.querySelectorAll('#party .chip').forEach(function (c) {
    c.addEventListener('click', function () { single('party', c); });
  });
  document.querySelectorAll('#times .chip').forEach(function (c) {
    c.addEventListener('click', function () { single('times', c); });
  });

  var date = document.getElementById('date');
  if (date) {
    var t = new Date();
    var iso = t.getFullYear() + '-' + String(t.getMonth() + 1).padStart(2, '0') + '-' + String(t.getDate()).padStart(2, '0');
    date.min = iso; date.value = iso;
  }

  var form = document.getElementById('resform');
  if (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var name = document.getElementById('rname').value.trim();
      var phone = document.getElementById('rphone').value.trim();
      if (name.length < 2 || phone.replace(/\D/g, '').length < 9) {
        var bad = name.length < 2 ? document.getElementById('rname') : document.getElementById('rphone');
        bad.style.borderColor = '#b4552f'; bad.focus(); return;
      }
      var party = (document.querySelector('#party .chip.on') || {}).dataset ? document.querySelector('#party .chip.on').dataset.v : '';
      var time = (document.querySelector('#times .chip.on') || {}).textContent;
      var lines = en ? [
        'Table request - Zeitoun',
        'Name: ' + name,
        'Phone: ' + phone,
        'Guests: ' + party,
        'Date: ' + date.value,
        'Time: ' + (time || '').trim()
      ] : [
        'حجز ترابيزة في زيتون',
        'الاسم: ' + name,
        'الموبايل: ' + phone,
        'عدد الأفراد: ' + party,
        'التاريخ: ' + date.value,
        'الوقت: ' + (time || '').trim()
      ];
      var notes = document.getElementById('rnotes').value.trim();
      if (notes) lines.push((en ? 'Notes: ' : 'ملاحظات: ') + notes);
      window.open('https://wa.me/201000000000?text=' + encodeURIComponent(lines.join('\n')), '_blank');
      form.querySelector('.submit').textContent = en ? 'Done - finish sending in WhatsApp' : 'تم — كمّل الإرسال في واتساب';
    });
  }

  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    document.querySelectorAll('.reveal').forEach(function (el) { io.observe(el); });
  } else {
    document.querySelectorAll('.reveal').forEach(function (el) { el.classList.add('in'); });
  }
})();
