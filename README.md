# mcky.space — logo family

ตราประทับชุดเดียวสำหรับ 6 โปรเจกต์: `mcky.space`, `truck`, `data`, `portal`, `mem`, `vaultctl`
แรงบันดาลใจ: งาน typography ญี่ปุ่นบนพื้นดำ — สีแบนหนึ่งสีต่อแบรนด์ ตัวอักษรสีหมึกเจาะทะลุในตรา

เปิด **`index.html`** เพื่อดู brand sheet ทั้งหมด (มี lockup, mono, stamp, ขนาด favicon, สเปก)

## ระบบ

| องค์ประกอบ | ค่า |
| --- | --- |
| Tile | 64×64 · radius 14 · พื้น `#0B0A09` |
| Seal | 42×42 · หมุน −6° · radius 5 · ตัดมุมขวาบน 9 |
| Letterform | สี `#0B0A09` · เส้น 4.2 (mem 3.6) · butt cap, miter |
| Wordmark | Sora ExtraBold 800 · tracking −0.02em · ตัวพิมพ์เล็ก |
| Clear space | ≥ 8 หน่วยรอบตรา |

## สี

| แบรนด์ | สีตรา | Ink on seal |
| --- | --- | --- |
| mcky.space | `#C6E32B` lime | 13.6:1 |
| truck | `#F42C2F` red | 4.9:1 |
| data | `#D8468F` sakura | 4.9:1 |
| portal | `#4FA894` teal | 6.9:1 |
| mem | `#FAF8D0` paper | 18.3:1 |
| vaultctl | `#C0A062` brass | 8.0:1 |

พื้นหลังหลักคือดำ `#0B0A09` ตัวอักษรครีม `#FAF7EC` ใช้กับข้อความประกอบเท่านั้น
ตัวอักษรในตราเป็นสีหมึกเสมอ เพื่อให้อ่านได้บนทุกสีของตรา

## ไฟล์

```
svg/   <brand>-icon.svg          ไอคอน 64 (พื้นดำ)
       <brand>-mark.svg          ตราล้วน พื้นโปร่งใส
       <brand>-mono.svg          เวอร์ชันเส้น สีเดียว
       <brand>-stamp.svg         ตราทึบ สีเดียว (ทำตราประทับ/ฟอยล์)
       <brand>-lockup-dark.svg   ไอคอน + wordmark สำหรับพื้นมืด
       <brand>-lockup-light.svg  ไอคอน + wordmark สำหรับพื้นกระดาษ
       family.svg                โปสเตอร์ 3×2
png/   <brand>-icon-512 / -192 / -apple-180 / -favicon-32
       <brand>-lockup-dark / -light (2×)
       family.png (2160×1440), family-1080.png
```

## ใช้งานในโปรเจกต์

```sh
./install.sh --dry-run     # ดูว่าจะคัดลอกอะไรไปไหน
./install.sh --apply       # คัดลอกไอคอนเข้า public/ ของแต่ละโปรเจกต์
```

แต่ละโปรเจกต์มี path ต่างกัน (ดูใน `install.sh`) — สคริปต์ใช้ `cp -n` จึงไม่ทับไฟล์เดิม
แนะนำให้รัน `--dry-run` ก่อน แล้วค่อยอัปเดต manifest/`<link rel="icon">` เอง

## กติกา

- อย่าหมุนตราเป็นมุมอื่น หรือกลับด้าน
- อย่าใส่เงา ไล่สี หรือเส้นขอบเพิ่ม
- อย่าเปลี่ยนสีตราข้ามแบรนด์ — สีคือตัวระบุตัวตน
- อย่ายืด/บีบตรา; ใช้ `mark.svg` บนพื้นสว่าง และ `icon.svg` บนพื้นมืด
- ต่ำกว่า 24px ใช้เฉพาะไอคอน ไม่ต้องมี wordmark
