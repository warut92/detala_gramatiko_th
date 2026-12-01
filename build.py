#!/usr/bin/env python3
"""สร้างเว็บจาก eo/*.md และ th/*.md ลงใน docs/ (ดูสองภาษาคู่กัน หรือเลือกทีละภาษา)

ใช้: python build.py   (ไม่ต้องติดตั้งไลบรารีเพิ่ม)
"""
import html
import re
import sys
from itertools import zip_longest
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'docs'
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
warnings = []


def page_url(name):
    return 'index.html' if name == 'README.md' else name[:-3] + '.html'


# ---------- Markdown ----------
def inline(s, seen):
    """แปลงข้อความในบรรทัด; seen = id ที่ใช้ไปแล้วในหน้านี้ (กัน id ซ้ำข้ามสองภาษา)"""
    kept = []

    def keep(x):
        kept.append(x)
        return f'\x01{len(kept) - 1}\x02'

    def anchor(m):
        if m[1] in seen:
            return ''
        seen.add(m[1])
        return keep(f'<a id="{html.escape(m[1])}"></a>')

    def link(m):
        text, url = m[1], m[2]
        # ลิงก์เก่าของ lernu.net (xxx.php) -> ไฟล์ในโปรเจกต์
        old = re.fullmatch(r'(\w+)\.php', url)
        if old:
            url = next((p.name for p in (ROOT / 'eo').glob(f'*_{old[1]}.md')), url)
        local = re.fullmatch(r'([\w-]+\.md)(#.*)?', url)
        if local:
            url = page_url(local[1]) + (local[2] or '')
        ext = ' target="_blank" rel="noopener"' if '://' in url else ''
        return keep(f'<a href="{html.escape(url)}"{ext}>') + text + keep('</a>')

    def autolink(m):
        url = html.escape(m[1])
        return keep(f'<a href="{url}" target="_blank" rel="noopener">{url}</a>')

    s = re.sub(r'\\([\\`*_{}\[\]()#+\-.!|<>~])', lambda m: keep(html.escape(m[1])), s)
    s = re.sub(r'<a id="([^"]+)">\s*</a>', anchor, s)
    s = re.sub(r'<br\s*/?>', lambda m: keep('<br>'), s)
    s = re.sub(r'\[((?:[^\[\]]|\[[^\[\]]*\](?!\())*)\]\(([^()\s]+(?:\([^()\s]*\)[^()\s]*)*)\)', link, s)
    s = re.sub(r'(https?://[^\s<\x01\x02]+)', autolink, s)
    s = html.escape(s, quote=False)
    s = re.sub(r'\*\*(?!\s)(.+?)(?<!\s)\*\*', r'<strong>\1</strong>', s, flags=re.S)
    s = re.sub(r'(?<!\*)\*(?![\s*])([^*]+?)(?<!\s)\*(?!\*)', r'<em>\1</em>', s)
    return re.sub('\x01(\\d+)\x02', lambda m: kept[int(m[1])], s)


def parse(text):
    """แบ่งเป็นบล็อก; รายการแยกเป็นข้อ ๆ เพื่อจับคู่กับอีกภาษาได้ละเอียดขึ้น"""
    out = []
    for chunk in re.split(r'\n\s*\n', text.replace('\r\n', '\n').strip()):
        lines = chunk.strip('\n').split('\n')
        h = re.match(r'(#{1,6})\s+(.*)', lines[0])
        if h:
            out.append(('h', len(h[1]), h[2]))
            lines = lines[1:]
            if not lines:
                continue
        first = lines[0]
        if first.startswith('|'):
            out.append(('table', lines))
        elif re.match(r'\s*[-*+] ', first):
            items = []  # แต่ละข้อ = [(ระยะเยื้อง, ข้อความ), ...]
            base = len(first) - len(first.lstrip())
            for ln in lines:
                m = re.match(r'(\s*)[-*+] (.*)', ln)
                if m and (len(m[1]) <= base or not items):
                    items.append([(0, m[2])])
                elif m:
                    items[-1].append((len(m[1]), m[2]))
                else:
                    ind, t = items[-1][-1]
                    items[-1][-1] = (ind, t + '\n' + ln.strip())
            out.append(('list', items))
        elif first.startswith('>'):
            out.append(('quote', '\n'.join(re.sub(r'^>\s?', '', x) for x in lines)))
        elif any(x.startswith(':   ') for x in lines):
            out.append(('dl', lines))
        else:
            # รายการที่ต่อท้ายย่อหน้าโดยไม่มีบรรทัดว่างคั่น: แยกออกเป็นรายการ
            cut = next((i for i, x in enumerate(lines) if re.match(r'\s*[-*+] ', x)), len(lines))
            out.append(('p', '\n'.join(lines[:cut])))
            if cut < len(lines):
                out += parse('\n' + '\n'.join(lines[cut:]))
    return out


def render_item(item, seen):
    res, stack = '<li>' + inline(item[0][1], seen), [0]
    for ind, text in item[1:]:
        if ind > stack[-1]:
            res += '<ul><li>'
            stack.append(ind)
        else:
            while len(stack) > 2 and ind < stack[-1]:
                res += '</li></ul>'
                stack.pop()
            res += '</li><li>'
        res += inline(text, seen)
    return res + '</li></ul>' * (len(stack) - 1) + '</li>'


def render(b, seen):
    if b is None:
        return ''
    k = b[0]
    if k == 'h':
        return f'<h{b[1]}>{inline(b[2], seen)}</h{b[1]}>'
    if k == 'list':
        return '<ul>' + ''.join(render_item(i, seen) for i in b[1]) + '</ul>'
    if k == 'quote':
        return f'<p class="src">{inline(b[1], seen)}</p>'
    if k == 'dl':
        return '<dl>' + ''.join(
            f'<dd>{inline(x[4:], seen)}</dd>' if x.startswith(':   ')
            else f'<dt>{inline(x, seen)}</dt>' for x in b[1]) + '</dl>'
    if k == 'table':
        cells = [[c.strip() for c in re.sub(r'^\||\|$', '', r.strip()).split('|')] for r in b[1]]

        def tr(r, t):
            return '<tr>' + ''.join(f'<{t}>{inline(c, seen)}</{t}>' for c in r) + '</tr>'
        # หัวตารางว่าง "|  |  |" จะไม่แสดง
        head = f'<thead>{tr(cells[0], "th")}</thead>' if any(cells[0]) else ''
        body = ''.join(tr(r, 'td') for r in cells[2:])
        return f'<div class="scroll"><table>{head}<tbody>{body}</tbody></table></div>'
    body = inline(b[1], seen)
    return f'<p>{body}</p>' if body.strip() else ''


def rows(name, eo, th):
    """จับคู่บล็อก eo/th ทีละแถว"""
    if [b[0] for b in eo] != [b[0] for b in th]:
        warnings.append(f'{name}: โครงสร้างบล็อกไม่ตรงกัน (eo {len(eo)}, th {len(th)})')
    for a, b in zip_longest(eo, th):
        if a and b and a[0] == b[0] == 'list':
            if len(a[1]) == len(b[1]):
                for x, y in zip(a[1], b[1]):
                    yield 'item', ('list', [x]), ('list', [y])
                continue
            warnings.append(f'{name}: จำนวนข้อในรายการไม่เท่ากัน ({len(a[1])}/{len(b[1])})')
        c = a or b
        yield (f'h{c[1]}' if c[0] == 'h' else c[0]), a, b


# ---------- หน้าเว็บ ----------
ANCHOR = r'<a id="[^"]+"></a>'
PAGE = '''<!doctype html>
<html lang="th">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} – Detala gramatiko</title>
<script>
// เลือกภาษาก่อนวาดหน้า กันหน้าจอกะพริบ: ?lang= มาก่อนค่าที่จำไว้
(function () {{
  var m = (/[?&]lang=(eo|th|both)(?:&|$)/.exec(location.search) || [])[1];
  try {{ m = m || localStorage.getItem('lang'); }} catch (e) {{}}
  document.documentElement.setAttribute('data-lang', m === 'eo' || m === 'th' ? m : 'both');
}})();
</script>
<link rel="stylesheet" href="style.css">
</head>
<body>
<header class="top">
<button id="menu" type="button" aria-expanded="false" aria-controls="toc">☰ <span lang="eo">Enhavo</span><span lang="th">สารบัญ</span></button>
<a class="brand" href="index.html">Detala gramatiko</a>
<div id="langs" role="group" aria-label="Lingvo / ภาษา" hidden>
<button type="button" data-set="both" lang="th">สองภาษา</button>
<button type="button" data-set="eo" lang="eo">Esperanto</button>
<button type="button" data-set="th" lang="th">ไทย</button>
</div>
</header>
<nav id="toc" aria-label="สารบัญ">{nav}</nav>
<main>
<div class="cols"><div lang="eo">Esperanto</div><div lang="th">ภาษาไทย</div></div>
{body}
<nav class="pager" aria-label="หน้าก่อนและหน้าถัดไป">{prev}{next}</nav>
<footer><div lang="eo">Enhavo de Bertilo Wennergren (mallongigita el <a href="http://bertilow.com/pmeg/">PMEG</a>) © <a href="https://lernu.net/gramatiko">lernu.net</a></div>
<div lang="th">เนื้อหาโดย Bertilo Wennergren (ย่อจาก <a href="http://bertilow.com/pmeg/">PMEG</a>) © <a href="https://lernu.net/gramatiko">lernu.net</a> · <a href="https://warut92.github.io/detala_gramatiko_th/">แปลไทยโดย warut92</a></div></footer>
</main>
<script src="script.js"></script>
</body>
</html>
'''


def toc_of(lang):
    text = (ROOT / lang / 'README.md').read_text(encoding='utf-8')
    return [(len(i) // 2, t, f) for i, t, f in re.findall(r'^( *)- \[(.+)\]\(([\w-]+\.md)\)', text, re.M)]


def load(lang, name):
    p = ROOT / lang / name
    if not p.exists():
        warnings.append(f'{lang}/{name}: ไม่พบไฟล์')
        return []
    return parse(p.read_text(encoding='utf-8-sig'))


def main():
    toc = toc_of('eo')
    th_title = {f: t for _, t, f in toc_of('th')}
    order = ['README.md'] + [f for _, _, f in toc]
    titles = {f: (t, th_title.get(f, t)) for _, t, f in toc}
    titles['README.md'] = ('Enhavo', 'สารบัญ')
    names = {p.name for lang in ('eo', 'th') for p in (ROOT / lang).glob('*.md')}
    for n in sorted(names - set(order)):
        warnings.append(f'{n}: ไม่อยู่ในสารบัญ จึงไม่ถูกสร้าง')

    def pair(f):
        e, t = titles[f]
        return f'<span lang="eo">{html.escape(e)}</span><span lang="th">{html.escape(t)}</span>'

    for i, f in enumerate(order):
        seen, body, pending = set(), [], ''
        for kind, a, b in rows(f, load('eo', f), load('th', f)):
            # id ของฝั่ง eo เป็นหลัก ฝั่ง th ที่ซ้ำจะถูกตัดออก
            left, right = render(a, seen), render(b, seen)
            if kind == 'p' and not re.sub(r'<[^>]+>', '', left + right).strip():
                # แถวที่มีแต่ anchor: ยกไปไว้กับแถวถัดไป
                pending += re.sub(r'</?p>', '', left + right)
                continue
            # ย้าย anchor ออกนอกคอลัมน์ ให้ลิงก์ #id ใช้ได้แม้ซ่อนภาษาใดภาษาหนึ่ง
            pending += ''.join(re.findall(ANCHOR, left + right))
            left, right = re.sub(ANCHOR, '', left), re.sub(ANCHOR, '', right)
            body.append(f'{pending}<div class="row {kind}"><div lang="eo">{left}</div>'
                        f'<div lang="th">{right}</div></div>')
            pending = ''
        body.append(pending)

        nav = ''
        for depth, g in [(0, 'README.md')] + [(d, g) for d, _, g in toc]:
            cur = ' aria-current="page"' if g == f else ''
            nav += f'<a class="d{depth}" href="{page_url(g)}"{cur}>{pair(g)}</a>\n'
        prev = nxt = '<span></span>'
        if i:
            prev = f'<a rel="prev" href="{page_url(order[i - 1])}">← {pair(order[i - 1])}</a>'
        if i + 1 < len(order):
            nxt = f'<a rel="next" href="{page_url(order[i + 1])}">{pair(order[i + 1])} →</a>'
        page = PAGE.format(title=html.escape(' · '.join(titles[f])), nav=nav,
                           body='\n'.join(body), prev=prev, next=nxt)
        (OUT / page_url(f)).write_bytes(page.encode('utf-8'))

    print(f'สร้าง {len(order)} หน้าใน {OUT}')
    for w in warnings:
        print('คำเตือน:', w)


if __name__ == '__main__':
    main()
