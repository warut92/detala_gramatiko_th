# Detala lernu!-gramatiko

ไวยากรณ์ภาษาเอสเปรันโตฉบับละเอียดจาก [lernu.net/gramatiko](https://lernu.net/gramatiko) ในรูปแบบ Markdown
La detala gramatiko de [lernu.net/gramatiko](https://lernu.net/gramatiko) en Markdown-formo.

- [ภาษาไทย (th)](th/README.md)
- [Esperanto (eo)](eo/README.md)

เนื้อหาเขียนโดย Bertilo Wennergren (ย่อมาจาก [PMEG](http://bertilow.com/pmeg/)) © lernu.net

## หน้าเว็บสองภาษา / Dulingva retejo

เปิด [docs/index.html](docs/index.html) ในเบราว์เซอร์ เลือกดูที่ปุ่มมุมขวาบนได้: **สองภาษา** (เอสเปรันโตซ้าย ไทยขวา), **Esperanto** หรือ **ไทย** และส่งลิงก์แบบระบุภาษาได้ เช่น `05_substantivoj.html?lang=th`
เมื่อแก้ไฟล์ใน `eo/` หรือ `th/` ให้สร้างหน้าเว็บใหม่ด้วย `python build.py`

สร้าง PDF ด้วย `python build_pdf.py` (ต้องมี Chrome หรือ Edge) ได้สองไฟล์:

- [detala_gramatiko_th.pdf](detala_gramatiko_th.pdf): ฉบับภาษาไทย (สร้างเฉพาะฉบับนี้: `python build_pdf.py th`)
- [detala_gramatiko_eo_th.pdf](detala_gramatiko_eo_th.pdf): ฉบับสองภาษา (สร้างเฉพาะฉบับนี้: `python build_pdf.py eo_th`)
