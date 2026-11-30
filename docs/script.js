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
  showCurrent();
})();
