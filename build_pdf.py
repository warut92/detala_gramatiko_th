#!/usr/bin/env python3
"""รวมทุกบทเป็น PDF เล่มเดียว ขนาด A4

ใช้: python build_pdf.py            สร้างทั้งสองฉบับ
     python build_pdf.py th         เฉพาะฉบับภาษาไทย
     python build_pdf.py eo_th      เฉพาะฉบับสองภาษา (eo ซ้าย | th ขวา)
(ต้องมี Chrome หรือ Edge ในเครื่อง)
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import build

EDITIONS = {  # ฉบับ: (ชื่อเอกสาร, ชื่อฉบับบนปก, ชื่อหนังสือท้ายหน้า)
    'th': ('ไวยากรณ์ภาษาเอสเปรันโตฉบับละเอียด', 'ฉบับภาษาไทย', 'ไวยากรณ์ภาษาเอสเปรันโตฉบับละเอียด'),
    'eo_th': ('Detala gramatiko (eo–th)', 'Esperanto – ไทย', 'Detala gramatiko · ไวยากรณ์ภาษาเอสเปรันโตฉบับละเอียด'),
}
STAR = ('<svg viewBox="0 0 100 100" class="{0}" aria-hidden="true"><path fill="{1}" '
        'd="M50 2 61.2 36.6H97.6L68.2 58 79.4 92.6 50 71.2 20.6 92.6 31.8 58 2.4 36.6H38.8Z"/></svg>')


def css_str(t):
    return t.replace('\\', '\\\\').replace('"', '\\"')


def footer_css(book, chapters):
    """ท้ายหน้า: ชื่อหนังสือ (ซ้าย) · เลขหน้า (กลาง) · ชื่อบท (ขวา) — ใช้ named page หนึ่งชื่อต่อบท"""
    font = ('font: 7.5pt/1.4 "Garuda TH", "Segoe UI", "Noto Sans", "Liberation Sans", sans-serif; '
            'color: #6b7a71; vertical-align: top; padding-top: 4mm;')
    out = ['@page { size: A4; margin: 15mm 14mm 19mm;',
           f'  @bottom-left {{ content: "{css_str(book)}"; {font} text-align: left; width: 40%; }}',
           f'  @bottom-center {{ content: counter(page); {font} font-size: 8.5pt; color: #1d2521; }}',
           f'  @bottom-right {{ {font} text-align: right; width: 40%; }} }}']
    for i, t in enumerate(chapters):
        out.append(f'@page c{i} {{ @bottom-right {{ content: "{css_str(t)}"; }} }}')
    return '\n'.join(out) + '\n'


# ตารางหรือรายการ bullet ที่จะถูกตัดข้ามหน้า: จัดเป็น 2–3 คอลัมน์ให้อยู่หน้าเดียว หรือย้ายทั้งก้อนไปหน้าถัดไป
# วิธี: จำลองการแบ่งหน้าด้วย multi-column (1 คอลัมน์ = 1 หน้า) แล้วไล่ตรวจทีละกลุ่มตามลำดับ
FIT_JS = '''
(() => {
  const mm = 96 / 25.4, PW = (210 - 28) * mm, PH = (297 - 15 - 19) * mm;
  const bi = document.body.classList.contains('eo_th');
  const secs = [...document.querySelectorAll('body > section')];
  const sim = document.createElement('div');
  secs[0].before(sim); sim.append(...secs);
  sim.style.cssText = `width:${PW}px;height:${PH}px;columns:${PW}px;column-gap:0;column-fill:auto`;
  const st = document.createElement('style');
  st.textContent = 'section.new { break-before: column !important; }';
  document.head.append(st);
  const x0 = sim.getBoundingClientRect().left;
  const page = r => Math.floor((r.left - x0) / PW + 0.01);
  const span = g => {
    const rows = [...g.querySelectorAll(g.classList.contains('g-table') ? 'tr' : ':scope > .row')];
    const last = [...rows.at(-1).getClientRects()].at(-1);
    const h = rows.reduce((t, r) => t + [...r.getClientRects()].reduce((a, b) => a + b.height, 0), 0);
    return [page(rows[0].getClientRects()[0]), page(last), h, rows];
  };
  for (const g of document.querySelectorAll('.grp')) {
    const [p0, p1, h, rows] = span(g);
    if (p0 === p1) continue;
    let cols = 1;
    if (rows.length < 2) cols = 1;
    else if (g.classList.contains('g-table')) {
      const t = g.querySelector('table');
      if (!bi && t.getBoundingClientRect().width < PW * 0.48) cols = 2;
    } else {
      const tall = Math.max(...rows.map(r => r.getBoundingClientRect().height));
      if (!bi || tall < 40) cols = Math.min(3, Math.max(2, Math.ceil(h / (PH * 0.9))));
    }
    if (cols > 1) {
      g.classList.add('cols', 'cols' + cols);
      const [q0, q1] = span(g);
      if (q0 === p0 && q1 === p0) continue;            // ขึ้นคอลัมน์ใหม่แล้วอยู่หน้าเดียวกันได้
      if (h >= PH * 0.6) {                              // ยาว: คงคอลัมน์ไว้ ย้ายไปหน้าถัดไปถ้าพอดีหนึ่งหน้า
        if (h / cols < PH * 0.9) g.classList.add('keep');
        continue;
      }
      g.classList.remove('cols', 'cols' + cols);
    }
    if (h < PH * 0.6) g.classList.add('keep');          // สั้น: ย้ายไปหน้าถัดไปทั้งก้อน
  }
  sim.before(...secs); sim.remove(); st.remove();
})();
'''

CSS = '''
@font-face { font-family: "Garuda TH"; src: local("Garuda"); font-weight: 400; unicode-range: U+0E00-0E7F; }
@font-face { font-family: "Garuda TH"; src: local("Garuda Bold"), local("Garuda-Bold"); font-weight: 600 700; unicode-range: U+0E00-0E7F; }
@font-face { font-family: "Kinnari TH"; src: local("Kinnari"); font-weight: 400; unicode-range: U+0E00-0E7F; }
@font-face { font-family: "Kinnari TH"; src: local("Kinnari Bold"), local("Kinnari-Bold"); font-weight: 600 700; unicode-range: U+0E00-0E7F; }
* { box-sizing: border-box; }
body { margin: 0; color: #1d2521; font: 10.5pt/1.5 "Garuda TH", "Segoe UI", "Noto Sans", "Liberation Sans", sans-serif; }
[lang=th] { font-family: "Garuda TH", "Segoe UI", "Noto Sans", "Liberation Sans", sans-serif; line-height: 1.65; }
p, ul, dl, dd, h1, h2, h3, h4 { margin: 0; }
a { color: #0b7a3b; text-decoration: none; }
/* หน้าปก */
@page cover { margin: 0; @bottom-left { content: none; } @bottom-center { content: none; } @bottom-right { content: none; } }
.cover { page: cover; position: relative; width: 210mm; height: 297mm; overflow: hidden; background: #f7f9f4;
  -webkit-print-color-adjust: exact; print-color-adjust: exact; }
.cover .band { position: absolute; inset: 0 0 auto 0; height: 182mm; background: linear-gradient(160deg, #0d8a44 0%, #0b7a3b 45%, #06512a 100%);
  color: #fff; padding: 38mm 22mm 0; overflow: hidden; }
.cover .star { position: absolute; right: -38mm; top: 34mm; width: 175mm; height: 175mm; opacity: .13; }
.cover .rule { width: 26mm; height: 1.2mm; background: #b9e8c9; border-radius: 1mm; margin-bottom: 9mm; }
.cover .k { font-size: 11pt; letter-spacing: .32em; text-transform: uppercase; color: #c9efd6; margin-bottom: 7mm; }
.cover .k [lang=th] { letter-spacing: .05em; }
.cover .t { font: 700 46pt/1.1 "DejaVu Serif", "FreeSerif", Georgia, serif; letter-spacing: -.01em; }
.cover .tt { margin-top: 10mm; font: 700 25pt/1.45 "Kinnari TH", "DejaVu Serif", serif; color: #eefaf2; }
.cover .lower { position: absolute; inset: 182mm 0 0 0; padding: 16mm 22mm 0; }
.cover .ed { display: inline-flex; align-items: center; gap: 4mm; font: 600 15pt/1.4 "Garuda TH", "Segoe UI", "Noto Sans", sans-serif; color: #0b7a3b;
  border: .5mm solid #0b7a3b; border-radius: 20mm; padding: 2.5mm 7mm; }
.cover .ed svg { width: 5mm; height: 5mm; }
.cover .desc { margin-top: 10mm; max-width: 140mm; font-size: 11pt; line-height: 1.75; color: #3c4a42; }
.cover .c { position: absolute; left: 22mm; right: 22mm; bottom: 18mm; padding-top: 5mm; border-top: .3mm solid #cdd6cf;
  display: flex; justify-content: space-between; gap: 8mm; font-size: 9pt; color: #5d6b63; }
section.new { break-before: page; }
#index .row.item > div { padding-block: 0; line-height: 1.5; }
.row { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); orphans: 2; widows: 2; }
.row > div { padding: 3pt 10pt 3pt 0; min-width: 0; overflow-wrap: anywhere; }
.row > div + div { padding: 3pt 0 3pt 10pt; border-left: .5pt solid #cdd6cf; }
.row.item > div { padding-block: 1pt; }
.row.item, .row.p, .row.h1, .row.h2, .row.h3, .row.h4 { break-inside: avoid; }
.row.h1, .row.h2, .row.h3, .row.h4, .row.quote { break-after: avoid; }
.grp.keep, .grp.g-table { break-inside: avoid; }
.grp.cols { column-gap: 7mm; column-rule: .4pt solid #dde4de; }
.grp.cols2 { columns: 2; } .grp.cols3 { columns: 3; }
.grp.cols .row, .grp.cols tr { break-inside: avoid; }
.row.h2 > div { padding-top: 13pt; }
.row.h3 > div { padding-top: 9pt; }
h1, h2, h3, h4 { line-height: 1.4; font-family: "Kinnari TH", "Segoe UI", "Noto Sans", "Liberation Sans", sans-serif; }
h1 { font-size: 20pt; color: #0b7a3b; } h2 { font-size: 14.5pt; } h3 { font-size: 12pt; } h4 { font-size: 10.5pt; }
.src { font-size: 8.5pt; }
ul { padding-left: 1.2em; }
li ul { padding-left: .2em; list-style: none; color: #5d6b63; }
li ul ul { padding-left: 1em; }
dt { font-weight: 600; break-after: avoid; } dd { padding-left: 1.2em; }
table { border-collapse: collapse; font-size: 9.5pt; }
tr { break-inside: avoid; }
th, td { border: .5pt solid #cdd6cf; padding: 2pt 5pt; text-align: left; vertical-align: top; }
th { background: #eff4ef; }
/* ฉบับภาษาไทย: คอลัมน์เดียว */
.th { font-size: 11.5pt; }
.th .row { display: block; }
.th .row > div, .th .row.item > div { padding-right: 0; }
.th table { font-size: 10.5pt; }
.th .src { font-size: 9pt; }
'''


def find_browser():
    for n in ('google-chrome', 'chromium', 'chromium-browser', 'chrome', 'msedge'):
        if shutil.which(n):
            return shutil.which(n)
    for base in ('PROGRAMFILES', 'PROGRAMFILES(X86)', 'LOCALAPPDATA'):
        for tail in ('Google/Chrome/Application/chrome.exe', 'Microsoft/Edge/Application/msedge.exe'):
            p = Path(os.environ.get(base, '')) / tail
            if p.exists():
                return str(p)
    mac = Path('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome')
    if mac.exists():
        return str(mac)
    sys.exit('ไม่พบ Chrome หรือ Edge')


def chapter(name, stem, depth, edition):
    seen, body, pending = set(), [], ''
    eo, th = build.load('eo', name), build.load('th', name)
    for kind, a, b in build.rows(name, th if edition == 'th' else eo, th):
        left = '' if edition == 'th' else build.render(a, seen)
        right = build.render(b, seen)
        if kind == 'p' and not re.sub(r'<[^>]+>', '', left + right).strip():
            pending += re.sub(r'</?p>', '', left + right)
            continue
        first = '' if edition == 'th' else f'<div lang="eo">{left}</div>'
        body.append((kind, f'{pending}<div class="row {kind}">{first}<div lang="th">{right}</div></div>'))
        pending = ''
    # รวมรายการ bullet ที่ติดกัน และตารางแต่ละตาราง เป็นกลุ่ม .grp ให้ FIT_JS จัดคอลัมน์ตอนพิมพ์
    out, prev = [], None
    for kind, html in body:
        if prev in ('item', 'table') and (kind != prev or kind == 'table'):
            out.append('</div>')
        if kind in ('item', 'table') and (kind != prev or kind == 'table'):
            out.append(f'<div class="grp g-{kind}">')
        out.append(html)
        prev = kind
    if prev in ('item', 'table'):
        out.append('</div>')
    out = '\n'.join(out) + pending
    # ทุกบทอยู่ในไฟล์เดียว: เติมชื่อบทหน้า id และแปลงลิงก์ระหว่างหน้าเป็นลิงก์ในเล่ม
    out = re.sub(r'<a id="([^"]+)">', rf'<a id="{stem}--\1">', out)
    out = re.sub(r'href="#([^"]+)"', rf'href="#{stem}--\1"', out)
    out = re.sub(r'href="([\w-]+)\.html#([^"]+)"', r'href="#\1--\2"', out)
    out = re.sub(r'href="([\w-]+)\.html"', r'href="#\1"', out)
    cls = ' class="new"' if depth == 0 else ''
    return f'<section id="{stem}"{cls}>{out}</section>'


def book_html(edition):
    title, edname, book = EDITIONS[edition]
    toc = [(0, 'README.md')] + [(d, f) for d, _, f in build.toc_of('eo')]
    names = {f: (e, t) for (_, e, f), (_, t, _) in zip(build.toc_of('eo'), build.toc_of('th'))}
    names['README.md'] = ('Enhavo', 'สารบัญ')
    chapters, parts = [], []
    for d, f in toc:
        if d == 0:
            e, t = names[f]
            chapters.append(t if edition == 'th' else e + ' · ' + re.sub(r'^[\d.]+ ', '', t))
        html = chapter(f, build.page_url(f)[:-5], d, edition)
        parts.append(html.replace('<section ', f'<section style="page: c{len(chapters) - 1}" ', 1))
    star = STAR.format('star', '#fff')
    small = STAR.format('', '#0b7a3b')
    doc = f'''<!doctype html><html lang="th"><head><meta charset="utf-8"><title>{title}</title>
<style>{CSS}{footer_css(book, chapters)}</style></head><body class="{edition}">
<div class="cover">
<div class="band">{star}
<div class="rule"></div>
<div class="k">Esperanto · <span lang="th">เอสเปรันโต</span></div>
<div class="t">Detala<br>gramatiko</div>
<div class="tt" lang="th">ไวยากรณ์ภาษาเอสเปรันโต<br>ฉบับละเอียด</div>
</div>
<div class="lower">
<div class="ed">{small}<span lang="th">{edname}</span></div>
<div class="desc" lang="th">คู่มือไวยากรณ์ภาษาเอสเปรันโตอย่างละเอียด ครอบคลุมตั้งแต่ตัวอักษรและการออกเสียง ชนิดของคำ
ไปจนถึงโครงสร้างประโยคและการสร้างคำ พร้อมตัวอย่างประกอบ</div>
<div class="c"><span lang="th">เนื้อหาโดย Bertilo Wennergren (ย่อจาก PMEG)</span><span>© lernu.net</span></div>
</div>
</div>
{chr(10).join(parts)}
<script>{FIT_JS}</script></body></html>'''
    return doc


def make(edition, browser):
    doc = book_html(edition)
    pdf = build.ROOT / f'detala_gramatiko_{edition}.pdf'
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) if sys.version_info >= (3, 10) \
            else tempfile.TemporaryDirectory() as tmp:
        src, made = Path(tmp) / 'book.html', Path(tmp) / 'book.pdf'
        src.write_bytes(doc.encode('utf-8'))
        subprocess.run([browser, '--headless', '--disable-gpu', '--no-pdf-header-footer',
                        '--generate-pdf-document-outline', f'--user-data-dir={Path(tmp) / "profile"}',
                        f'--print-to-pdf={made}', src.as_uri()],
                       check=True, timeout=300, stderr=subprocess.DEVNULL)
        if not made.exists():
            sys.exit('เบราว์เซอร์สร้าง PDF ไม่สำเร็จ')
        try:
            shutil.copyfile(made, pdf)
        except PermissionError:
            sys.exit(f'เขียนทับไม่ได้ กรุณาปิดไฟล์ {pdf.name} ที่เปิดอยู่ก่อน')
    print(f'สร้าง {pdf} ({pdf.stat().st_size / 1e6:.1f} MB)')


def main():
    which = sys.argv[1:] or list(EDITIONS)
    for e in which:
        if e not in EDITIONS:
            sys.exit(f'ไม่รู้จักฉบับ {e} (เลือกได้: {", ".join(EDITIONS)})')
    browser = find_browser()
    for e in which:
        make(e, browser)
    for w in dict.fromkeys(build.warnings):
        print('คำเตือน:', w)


if __name__ == '__main__':
    main()
