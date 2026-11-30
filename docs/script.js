(function () {
  var menu = document.getElementById('menu');
  var toc = document.getElementById('toc');

  // เลื่อนสารบัญไปยังบทที่กำลังอ่าน
  function showCurrent() {
    var cur = toc.querySelector('[aria-current]');
    if (cur) toc.scrollTop = cur.offsetTop - toc.clientHeight / 3;
  }
  function set(open) {
    toc.classList.toggle('open', open);
    menu.setAttribute('aria-expanded', String(open));
    if (open) showCurrent();
  }

  menu.addEventListener('click', function () { set(!toc.classList.contains('open')); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') set(false); });
  document.addEventListener('click', function (e) {
    if (!toc.contains(e.target) && !menu.contains(e.target)) set(false);
  });

  // เลือกภาษา: สองภาษา / eo / th
  var root = document.documentElement;
  var langs = document.getElementById('langs');
  var fullTitle = document.title;
  var halves = /^(.*) · (.*) – (.*)$/.exec(fullTitle);

  function withLang(url, m) {
    var p = /^([^?#]*)(?:\?[^#]*)?(#.*)?$/.exec(url);
    return p[1] + (m === 'both' ? '' : '?lang=' + m) + (p[2] || '');
  }
  function show(m) {
    root.setAttribute('data-lang', m);
    root.lang = m === 'eo' ? 'eo' : 'th';
    document.title = !halves || m === 'both' ? fullTitle : halves[m === 'eo' ? 1 : 2] + ' – ' + halves[3];
    langs.querySelectorAll('button').forEach(function (b) {
      b.setAttribute('aria-pressed', String(b.dataset.set === m));
    });
    // ส่งภาษาต่อไปหน้าอื่นผ่านลิงก์ด้วย เผื่อเบราว์เซอร์ไม่จำค่าเมื่อเปิดจากไฟล์
    document.querySelectorAll('a[href]').forEach(function (a) {
      var h = a.getAttribute('href');
      if (/^[\w-]+\.html(?:[?#]|$)/.test(h)) a.setAttribute('href', withLang(h, m));
    });
  }
  function choose(m) {
    // จำแถวที่กำลังอ่าน แล้วเลื่อนกลับมาที่เดิมหลังความสูงของหน้าเปลี่ยน
    var row = null, limit = 100;
    if (window.scrollY > 0) {
      row = Array.prototype.find.call(document.querySelectorAll('.row'), function (r) {
        return r.getBoundingClientRect().bottom > limit;
      });
    }
    var before = row && row.getBoundingClientRect().top;
    show(m);
    if (row) window.scrollBy(0, row.getBoundingClientRect().top - before);
    try { localStorage.setItem('lang', m); } catch (e) {}
    try { history.replaceState(null, '', withLang(location.href, m)); } catch (e) {}
  }

  langs.addEventListener('click', function (e) {
    var b = e.target.closest('button');
    if (b) choose(b.dataset.set);
  });
  langs.hidden = false;
  show(root.getAttribute('data-lang'));
  showCurrent();
})();
