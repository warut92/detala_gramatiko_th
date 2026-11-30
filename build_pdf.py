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

EDITIONS = {  # ฉบับ: (ชื่อเอกสาร, ชื่อรองบนปก)
    'th': ('ไวยากรณ์ภาษาเอสเปรันโตฉบับละเอียด', '<span lang="th">ฉบับภาษาไทย</span>'),
    'eo_th': ('Detala gramatiko (eo–th)', 'Esperanto – <span lang="th">ไทย</span>'),
}

CSS = '''
@page { size: A4; margin: 15mm 14mm 17mm;
  @bottom-center { content: counter(page); font: 9pt "Segoe UI", "Noto Sans", "Liberation Sans", sans-serif; color: #5d6b63; } }
@page :first { @bottom-center { content: ""; } }
* { box-sizing: border-box; }
body { margin: 0; color: #1d2521; font: 9.5pt/1.5 "Segoe UI", "Noto Sans", "Liberation Sans", sans-serif; }
[lang=th] { font-family: "Sarabun", "Noto Sans Thai", "Leelawadee UI", Thonburi, "Segoe UI", "Noto Sans", "Liberation Sans", sans-serif; line-height: 1.65; }
p, ul, dl, dd, h1, h2, h3, h4 { margin: 0; }
a { color: #0b7a3b; text-decoration: none; }
.cover { height: 250mm; display: flex; flex-direction: column; justify-content: center; }
.cover .t { font-size: 34pt; font-weight: 700; color: #0b7a3b; line-height: 1.3; }
.cover .s { font-size: 20pt; line-height: 1.6; }
.cover .c { margin-top: 18mm; color: #5d6b63; }
section.new { break-before: page; }
#index .row.item > div { padding-block: 0; line-height: 1.5; }
.row { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); orphans: 2; widows: 2; }
.row > div { padding: 3pt 10pt 3pt 0; min-width: 0; overflow-wrap: anywhere; }
.row > div + div { padding: 3pt 0 3pt 10pt; border-left: .5pt solid #cdd6cf; }
.row.item > div { padding-block: 1pt; }
.row.item, .row.p, .row.h1, .row.h2, .row.h3, .row.h4 { break-inside: avoid; }
.row.h1, .row.h2, .row.h3, .row.h4, .row.quote { break-after: avoid; }
.row.h2 > div { padding-top: 13pt; }
.row.h3 > div { padding-top: 9pt; }
h1, h2, h3, h4 { line-height: 1.4; }
h1 { font-size: 18pt; color: #0b7a3b; } h2 { font-size: 13pt; } h3 { font-size: 11pt; } h4 { font-size: 9.5pt; }
.src { font-size: 7.5pt; }
ul { padding-left: 1.2em; }
li ul { padding-left: .2em; list-style: none; color: #5d6b63; }
li ul ul { padding-left: 1em; }
dt { font-weight: 600; break-after: avoid; } dd { padding-left: 1.2em; }
table { border-collapse: collapse; font-size: 8.5pt; }
tr { break-inside: avoid; }
th, td { border: .5pt solid #cdd6cf; padding: 2pt 5pt; text-align: left; vertical-align: top; }
th { background: #eff4ef; }
/* ฉบับภาษาไทย: คอลัมน์เดียว */
.th { font-size: 10.5pt; }
.th .row { display: block; }
.th .row > div, .th .row.item > div { padding-right: 0; }
.th table { font-size: 9.5pt; }
.th .src { font-size: 8pt; }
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
        body.append(f'{pending}<div class="row {kind}">{first}<div lang="th">{right}</div></div>')
        pending = ''
    out = '\n'.join(body) + pending
    # ทุกบทอยู่ในไฟล์เดียว: เติมชื่อบทหน้า id และแปลงลิงก์ระหว่างหน้าเป็นลิงก์ในเล่ม
    out = re.sub(r'<a id="([^"]+)">', rf'<a id="{stem}--\1">', out)
    out = re.sub(r'href="#([^"]+)"', rf'href="#{stem}--\1"', out)
    out = re.sub(r'href="([\w-]+)\.html#([^"]+)"', r'href="#\1--\2"', out)
    out = re.sub(r'href="([\w-]+)\.html"', r'href="#\1"', out)
    cls = ' class="new"' if depth == 0 else ''
    return f'<section id="{stem}"{cls}>{out}</section>'


def make(edition, browser):
    title, sub = EDITIONS[edition]
    toc = [(0, 'README.md')] + [(d, f) for d, _, f in build.toc_of('eo')]
    parts = [chapter(f, build.page_url(f)[:-5], d, edition) for d, f in toc]
    doc = f'''<!doctype html><html lang="th"><head><meta charset="utf-8"><title>{title}</title>
<style>{CSS}</style></head><body class="{edition}">
<div class="cover"><div class="t">Detala gramatiko</div>
<div class="s" lang="th">ไวยากรณ์ภาษาเอสเปรันโตฉบับละเอียด</div>
<div class="s">{sub}</div>
<div class="c" lang="th">เนื้อหาโดย Bertilo Wennergren (ย่อจาก PMEG) © lernu.net</div></div>
{chr(10).join(parts)}</body></html>'''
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
