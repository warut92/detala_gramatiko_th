# รายงานตรวจสอบศัพท์ไวยากรณ์ ภาษาไทย ↔ เอสเปรันโต

ใช้หน้า [ศัพท์ทางไวยากรณ์ (terminoj)](https://lernu.net/gramatiko/terminoj?hl=th) เป็นมาตรฐาน เทียบกับต้นฉบับเอสเปรันโตทั้ง 41 หัวข้อ

- ตรวจครั้งแรก: 2026-11-29
- **ตรวจซ้ำหลังดาวน์โหลดภาษาไทยใหม่: 2026-11-29** (มีหน้าที่เปลี่ยน 34 หน้า ประมาณ 190 บรรทัด)

## วิธีอ่านตำแหน่ง

- **หน้าเว็บ**: ลิงก์ไปยังหน้าภาษาไทยบน lernu.net (`?hl=th`) ถ้ามี `#…` ท้ายลิงก์ หน้าเว็บจะเลื่อนไปที่หัวข้อหรือศัพท์นั้นโดยตรง
- **ค้นหา**: ข้อความที่ใช้ค้นหาบนหน้าเว็บด้วย Ctrl+F ได้

## สรุปสถานะ

| กลุ่ม | ทั้งหมด | แก้แล้ว | ยังเหลือ |
|---|---|---|---|
| 1. แปลผิดความหมาย | 6 | 6 | 0 (เหลือลิงก์เสีย 1 จุดในข้อ 1.2) |
| 2. ปัญหาในหน้า terminoj | 13 | 6 | **7** |
| 3. ศัพท์ไม่ตรงกับ terminoj | 11 กลุ่ม | 10 | **1** (ชื่อบท 19) |
| 4. คำสะกดผิด | 5 | 5 | 0 |
| ลิงก์ที่ฉบับไทยไม่มี | 3 | 0 | **3** |
| ลิงก์เสียที่มีมาจากต้นฉบับ | 4 | 0 | **4** |

---

## จุดที่ยังต้องแก้

### A. หน้า terminoj (7 จุด)

หน้าเว็บ: https://lernu.net/gramatiko/terminoj?hl=th

| ศัพท์ (ลิงก์) | ค้นหา | ปัญหา | ข้อเสนอ |
|---|---|---|---|
| [finitivo](https://lernu.net/gramatiko/terminoj?hl=th#vl-finitivo) | `finitivo (กริยาหลัก)` | "กริยาหลัก" ซ้ำกับนิยามของ predikato ("กริยาหลักในประโยค") หน้า [22 คำกริยา](https://lernu.net/gramatiko/verboj?hl=th) ใช้ "รูปกริยาที่ใช้เป็นภาคแสดงได้" | **รูปกริยาที่ใช้เป็นภาคแสดงได้** |
| [finitivo](https://lernu.net/gramatiko/terminoj?hl=th#vl-finitivo) (ลิงก์) | ลิงก์ "ภาคแสดง" ในนิยาม | ชี้ไป `#vl-predikativo` (ผิดมาจากต้นฉบับทั้งสองภาษา) | ชี้ไป `#vl-predikato` |
| [adjekto](https://lernu.net/gramatiko/terminoj?hl=th#vl-adjekto) | `บทขยายภาค` | ในนิยามเรียกตัวเองว่า "บทขยายภาค" แต่ชื่อศัพท์คือ "ส่วนขยายภาคแสดง" | ใช้ "ส่วนขยายภาคแสดง" |
| [prepozicio](https://lernu.net/gramatiko/terminoj?hl=th#vl-prepozicio) | `แสดงสถานภาพของคำ` | ต้นฉบับคือ *frazrolo* | "แสดง**หน้าที่ในประโยค**ของส่วนที่ตามมา" |
| [indikativo](https://lernu.net/gramatiko/terminoj?hl=th#vl-indikativo) | `เป็นเป็นความจริง` | คำซ้ำ | "ที่เป็นความจริง" |
| [volitivo](https://lernu.net/gramatiko/terminoj?hl=th#vl-volitivo) | `การะกระทำ` | สะกดผิด และ "มิได้เป็นเกิดขึ้นจริง" | "การกระทำ…ที่มิได้เกิดขึ้นจริง แต่เป็นสิ่งที่ต้องการ" |
| [objekto](https://lernu.net/gramatiko/terminoj?hl=th#vl-objekto) | `เรียกกว่า` | สะกดผิด (ส่วน "หน้าที่ในประโยค" แก้แล้ว) | "เรียก**ว่า**" |

ยังไม่ได้ตรวจว่าแก้แล้วหรือไม่ (ต้องอ่านบริบท):
- [substantivo](https://lernu.net/gramatiko/terminoj?hl=th#vl-substantivo): นิยามตกคำว่า *ĉefvorto* ("เป็นคำหลักของส่วนประโยคที่ทำหน้าที่…")
- ย่อหน้าแรกตกคำว่า *pli-malpli* ("โดยประมาณ")

### B. ชื่อบท 19

| หน้าเว็บ | ค้นหา | ปัญหา | ข้อเสนอ |
|---|---|---|---|
| [19](https://lernu.net/gramatiko/nombraj_vortoj?hl=th) ชื่อหัวข้อ (ทั้งในเมนูและ[บทนำ](https://lernu.net/gramatiko/?hl=th)) | `คำศัพท์บอกจำนวน` | terminoj และเนื้อหาใช้ "คำบอกจำนวน" แล้ว ชื่อบทจึงไม่ตรงกัน | ถ้าต้องการให้ตรงกันทั้งหมด แก้เป็น "คำบอกจำนวน" (*nombraj vortoj* กว้างกว่า numeralo เล็กน้อย จึงอาจคงชื่อเดิมไว้ก็ได้) |

### C. ลิงก์ที่มีในต้นฉบับแต่ฉบับไทยไม่มี

- [4 ประเภทของคำและหน้าที่ในประโยค](https://lernu.net/gramatiko/vortospecoj?hl=th): ลิงก์ *verbo* → บท 22
- [9 คำนำหน้านามและคำกำหนดอื่น ๆ](https://lernu.net/gramatiko/difiniloj?hl=th): ลิงก์ *l'* → บท 10
- [26](https://lernu.net/gramatiko/nerekta_parolo?hl=th): ลิงก์ *ke-frazo* → บท 25#subjunkcio-ke
- [terminoj](https://lernu.net/gramatiko/terminoj?hl=th#vl-transitiva): ต้นฉบับมีลิงก์ *objekto* ในนิยาม netransitiva ส่วนฉบับไทยย้ายไปไว้ที่ transitiva (เล็กน้อย)

### D. ลิงก์เสียบนเว็บ (ผิดมาจากต้นฉบับ)

| หน้าเว็บ | ลิงก์ที่เสีย | ควรเป็น |
|---|---|---|
| [5 คำนาม](https://lernu.net/gramatiko/substantivoj?hl=th#substantivecaj-vortetoj) | `kvantaj_vortoj.php` | `/gramatiko/kvantaj_vortoj` |
| [6 คำคุณศัพท์](https://lernu.net/gramatiko/adjektivoj?hl=th) | `komparado.php` | `/gramatiko/komparado` |
| [6 คำคุณศัพท์](https://lernu.net/gramatiko/adjektivoj?hl=th) | `pronomoj.php` | `/gramatiko/pronomoj` |
| [19](https://lernu.net/gramatiko/nombraj_vortoj?hl=th) | ลิงก์ `ĝis` ที่มี HTML ปนอยู่ใน URL | `/gramatiko/direktaj_prepozicioj` |

### E. ข้อเสนอที่ยังไม่ได้ตัดสินใจ (ไม่บังคับ)

- **kombino / kunmetita vorto**: "คำผสม" ใน [28](https://lernu.net/gramatiko/vortfarado?hl=th) (27) และ [31](https://lernu.net/gramatiko/afiksecaj_elementoj?hl=th) (7) ส่วนหน้าอื่นใช้ "คำประสม" ถ้าตั้งใจแยกความหมาย ควรเพิ่มคำอธิบายใน terminoj
- **nerekta parolo**: ยังใช้ "คำพูดที่ไม่ได้คัดมาโดยตรง" (20 ครั้ง ใน [26](https://lernu.net/gramatiko/nerekta_parolo?hl=th), [25](https://lernu.net/gramatiko/subfrazoj?hl=th), บทนำ) อาจพิจารณาใช้ "คำพูดทางอ้อม"
- ตัวอย่างประโยคที่ยังไม่มีคำแปลภาษาไทย (ประมาณ 180 บรรทัด) พบมากใน [25](https://lernu.net/gramatiko/subfrazoj?hl=th), [16](https://lernu.net/gramatiko/komparado?hl=th), [22](https://lernu.net/gramatiko/verboj?hl=th), [19](https://lernu.net/gramatiko/nombraj_vortoj?hl=th), [13](https://lernu.net/gramatiko/tabelvortoj?hl=th), [11](https://lernu.net/gramatiko/pronomoj?hl=th)

---

## รายการที่แก้แล้ว (ยืนยันจากการดาวน์โหลดใหม่)

**แปลผิดความหมาย: แก้ครบ 6 จุด**
- 5 คำนาม: "ตัวลงท้าย -J สำหรับกรรมการก" → -N
- 5 คำนาม: "คำคุณศัพท์บอกปริมาณ" → กริยาวิเศษณ์บอกปริมาณ
- 12.3.4 De: "กริยากรรมการก" → กรรมวาจก
- 12.3.5 Da: แก้ "วลีเชิงเนื้อความ" → "ส่วนประโยคที่เป็นคำนาม" และแก้คำผิด "มัม", "แค่ใหน"
- 12.2 กรรมการก: "กริยาคำวิเศษณ์"
- 12.3 คำบุพบท: "กริยาในรูปไม่ผัน"

**terminoj: แก้แล้ว 6 จุด**
- objekto และ subjekto เปลี่ยนเป็น "หน้าที่ในประโยค"
- numeralo → คำบอกจำนวน
- participo → รูปกริยาบอกลักษณะและสถานะ
- epiteto → คำขยายโดยตรง
- subjunkcio → คำเชื่อมอนุประโยค
- นิยาม substantivo ใช้ชื่อศัพท์ตาม terminoj แล้ว

**ศัพท์ในเนื้อหา: ตอนนี้ใช้แบบเดียวกันทั้งหมด**

| ศัพท์ | ใช้ตอนนี้ | รูปเดิมที่หายไปหมดแล้ว |
|---|---|---|
| infinitivo | สภาวมาลา (72) | กริยารูปพื้นฐาน, กริยาในรูปไม่ผัน |
| participo | รูปกริยาบอกลักษณะและสถานะ | ลักษณะและสถานะของกริยา, คำแสดงสถานะกริยาลักษณะ |
| numeralo | คำบอกจำนวน (49) | ตัวเลข (ที่เหลือ 10 ที่หมายถึงสัญลักษณ์ตัวเลข ถูกต้องแล้ว), คำบอกตัวเลข, ตัวเลขแสดงลำดับที่ |
| epiteto | คำขยายโดยตรง | คำที่ขยายคำอื่นโดยตรง, ส่วนขยายคำ |
| adverbo | กริยาวิเศษณ์ | คำกริยาวิเศษณ์, คำวิเศษณ์ |
| predikativo | ส่วนขยายผ่านทางกริยา | ส่วนขยายผ่านกริยา, ตัวขยายผ่านทางกริยา, ส่วนเติมเต็ม |
| suplemento | ส่วนขยายที่ไม่ผ่านทางกริยา | ส่วนขยายที่ไม่ผ่านกริยา |
| subfrazo | อนุประโยค (146) | ประโยคย่อย |
| frazrolo | หน้าที่ในประโยค (32) | บทบาทในประโยค, ส่วนประกอบของประโยค (ชื่อบท 4), บทบาทของคำ |
| akuzativa N-finaĵo | ตัวลงท้าย -N | การลงท้ายด้วย (ตัวอักษร) N |
| difinilo | คำนำหน้านาม; ชื่อบท 9 = "คำนำหน้านามและคำกำหนดอื่น ๆ" | คำนำหน้าคำนาม |

**คำสะกดผิด: แก้ครบ**
- "หน้าทีประโยค" (ชื่อบท 24)
- "บุรุสรรพนาม"
- "คำบุพบทสถาน"
- "เป็นก็ทีมงาน" และ "ดังนั้นของให้" ในบทนำ
