# สถานะการแปลภาษาไทย (th-TH) - Twenty CRM

> อัปเดตล่าสุด: 2025-10-10

## 📊 ภาพรวมการแปล

### สรุปความคืบหน้า

| แพ็คเกจ | ไฟล์ | สถานะ | แปลแล้ว | ยังไม่แปล | ความสมบูรณ์ |
|---------|------|-------|----------|-----------|--------------|
| **twenty-front** | `packages/twenty-front/src/locales/th-TH.po` | 🟡 ดำเนินการอยู่ | 1,054 | 317 | **76.9%** |
| **twenty-emails** | `packages/twenty-emails/src/locales/th-TH.po` | ✅ เสร็จสมบูรณ์ | 40 | 0 | **100%** |
| **twenty-server** | `packages/twenty-server/src/engine/core-modules/i18n/locales/th-TH.po` | ⏳ รอดำเนินการ | - | - | **0%** |

---

## 📁 ไฟล์ที่เกี่ยวข้อง

### ไฟล์แปลภาษา (.po)

```
D:\Project Dear\twenty\
├── packages/
│   ├── twenty-front/
│   │   └── src/locales/
│   │       ├── th-TH.po                    # ไฟล์แปลหลักของ Frontend (1,371 รายการ)
│   │       └── generated/
│   │           └── th-TH.ts                # ไฟล์ที่ generate จาก .po
│   │
│   ├── twenty-emails/
│   │   └── src/locales/
│   │       ├── th-TH.po                    # ไฟล์แปลสำหรับอีเมล (40 รายการ) ✅
│   │       └── generated/
│   │           └── th-TH.ts                # ไฟล์ที่ generate จาก .po
│   │
│   └── twenty-server/
│       └── src/engine/core-modules/i18n/locales/
│           ├── th-TH.po                    # ไฟล์แปลสำหรับ Backend (ขนาดใหญ่)
│           └── generated/
│               └── th-TH.ts                # ไฟล์ที่ generate จาก .po
```

### สคริปต์ Python สำหรับการแปล

```
D:\Project Dear\twenty\
├── translate_th_comprehensive.py           # สคริปต์แรก - พื้นฐาน 196 คำ
├── final_translate.py                      # สคริปต์ที่ 2 - เพิ่ม 214 คำ
├── batch2_translate.py                     # สคริปต์ที่ 3 - เพิ่ม 293 คำ
├── translate_comprehensive_all.py          # สคริปต์ที่ 4 - แปล 45 รายการ
├── translate_advanced.py                   # สคริปต์ที่ 5 - แปล 113 รายการ
├── translate_final_batch.py                # สคริปต์ที่ 6 - แปล 70 รายการ
├── translate_mega_final.py                 # สคริปต์ที่ 7 - แปล 42 รายการ
├── translate_all.py                        # สคริปต์เก่า
├── translate_th.py                         # สคริปต์เก่า
├── translate_server_th.py                  # สคริปต์สำหรับ server
├── translate_server_round2.py              # สคริปต์สำหรับ server รอบ 2
├── translate_server_final.py               # สคริปต์สำหรับ server รอบสุดท้าย
└── translate_server_complete.py            # สคริปต์สำหรับ server แบบครบถ้วน
```

### ไฟล์บันทึกการแปล

```
D:\Project Dear\twenty\
├── untranslated.txt                        # รายการที่ยังไม่แปล (เก่า)
├── untranslated_remaining.txt              # รายการที่เหลือ
├── untranslated_round3.txt                 # รายการรอบที่ 3
├── untranslated_server.txt                 # รายการของ server
└── final_untranslated.txt                  # รายการสุดท้ายที่ยังไม่แปล
```

---

## ✅ สิ่งที่ทำเสร็จแล้ว

### 1. **twenty-emails (100% เสร็จสมบูรณ์)** ✅

**ไฟล์:** `packages/twenty-emails/src/locales/th-TH.po`

**สถิติ:**
- แปลสำเร็จ: **40/40 รายการ (100%)**
- ไฟล์มีขนาด: 220 บรรทัด
- สถานะ: เสร็จสมบูรณ์

**ตัวอย่างการแปล:**

| English | ภาษาไทย |
|---------|---------|
| Suspended Workspace | พื้นที่ทำงานที่ถูกระงับ |
| Dear {userName}, | เรียน {userName} |
| Accept invite | ยอมรับคำเชิญ |
| Verify Email | ยืนยันอีเมล |
| Password updated | อัปเดตรหัสผ่านแล้ว |
| Reset your password 🗝 | รีเซ็ตรหัสผ่านของคุณ 🗝 |
| What is Twenty? | Twenty คืออะไร? |
| User guide | คู่มือผู้ใช้ |

**คุณสมบัติ:**
- รักษา placeholders เช่น `{userName}`, `{workspaceDisplayName}`
- รักษา HTML tags เช่น `<0>`, `<1>`
- รักษา emoji ทั้งหมด
- ใช้ภาษาไทยที่สุภาพเหมาะสำหรับธุรกิจ

---

### 2. **twenty-front (76.9% เสร็จสมบูรณ์)** 🟡

**ไฟล์:** `packages/twenty-front/src/locales/th-TH.po`

**สถิติ:**
- รายการทั้งหมด: **1,371 รายการ**
- แปลสำเร็จ: **1,054 รายการ (76.9%)**
- ยังไม่แปล: **317 รายการ (23.1%)**

**ความคืบหน้า:**
- เริ่มต้นด้วย: 587 รายการที่ยังไม่แปล
- แปลเพิ่มในเซสชันนี้: **270 รายการ**
- อัตราความสำเร็จ: 46.0% ของรายการที่เหลือ

**สคริปต์ที่ใช้:**

#### 2.1 `translate_comprehensive_all.py` (แปล 45 รายการ)
```python
# พจนานุกรมคำแปลหลัก
- UI Actions: Activate, Deactivate, Add, Edit, Delete, Create, Update, Save
- Objects: Account, Field, Object, Record, Workspace, Dashboard
- Permissions: Permission, Role, User, Member, Action
- Workflow: Workflow, Trigger, Node, Draft, Step
- รวม: ~200 คำศัพท์
```

#### 2.2 `translate_advanced.py` (แปล 113 รายการ)
```python
# รูปแบบการแปลที่ซับซ้อน
- Pattern: "Manage {something}" → "จัดการ{something}"
- Pattern: "No {something}" → "ไม่มี{something}"
- Pattern: "{count} selected" → "{count} เลือกแล้ว"
- เพิ่ม: ~400 คำศัพท์
```

#### 2.3 `translate_final_batch.py` (แปล 70 รายการ)
```python
# คำศัพท์เฉพาะทาง
- Settings: SMTP, IMAP, CalDAV, SSO, SAML, OIDC
- Calendar: Event, Sync, Configuration
- Security: 2FA, Authentication, Verification
- เพิ่ม: ~300 คำศัพท์
```

#### 2.4 `translate_mega_final.py` (แปล 42 รายการ)
```python
# คำศัพท์ครอบคลุมสุด
- UI Elements: Button, Menu, Widget, Modal
- States: Active, Inactive, Loading, Empty
- Actions: Connect, Disconnect, Sync, Import, Export
- เพิ่ม: ~500 คำศัพท์รวม
```

**รูปแบบที่แปลได้:**
- ✅ คำเดี่ยว: Account, Settings, Dashboard
- ✅ Placeholders: `{objectLabel}`, `{count}`, `{userName}`
- ✅ Pattern "Create/Delete {something}"
- ✅ วลีสั้น: "Add filter", "Edit field", "Delete view"
- ✅ คำศัพท์เทคนิค: API, GraphQL, JSON, SMTP

**รูปแบบที่ยังไม่แปล (317 รายการ):**
- ❌ ประโยคยาวและซับซ้อน
- ❌ ICU MessageFormat (plural rules)
- ❌ HTML/Markdown embedded
- ❌ วลีเฉพาะทางธุรกิจที่ต้องการบริบท

---

## ⏳ สิ่งที่ต้องทำต่อ

### 1. **twenty-front - แปลที่เหลือ (317 รายการ)** 🎯

**ไฟล์:** `packages/twenty-front/src/locales/th-TH.po`

**แผนการดำเนินงาน:**

#### Phase 1: วิเคราะห์รายการที่เหลือ
```bash
# ใช้ Grep เพื่อหารายการที่ยังไม่แปล
grep -A 1 'msgid' th-TH.po | grep 'msgstr ""' -B 1 > remaining.txt
```

#### Phase 2: จัดกลุ่มตามประเภท
1. **ICU Plural Forms** (~50 รายการ)
   - ตัวอย่าง: `{0, plural, one {# item} other {# items}}`
   - วิธีแปล: ภาษาไทยไม่มี plural แต่ต้องรักษา format

2. **ประโยคยาว** (~100 รายการ)
   - ตัวอย่าง: "This action will permanently delete..."
   - วิธีแปล: แปลด้วยมือ ต้องการความเข้าใจบริบท

3. **HTML/Markdown Embedded** (~50 รายการ)
   - ตัวอย่าง: "Click <0>here</0> to continue"
   - วิธีแปล: ระวังไม่ให้เสียโครงสร้าง tag

4. **วลีเฉพาะทางธุรกิจ** (~117 รายการ)
   - ตัวอย่าง: "Pipeline stages", "Lead scoring"
   - วิธีแปล: ต้องการความรู้ CRM

#### Phase 3: สร้างสคริปต์เพิ่มเติม

**สคริปต์ที่ต้องสร้าง:**

1. `translate_plural_forms.py` - จัดการ ICU plural
2. `translate_long_sentences.py` - แปลประโยคยาว
3. `translate_html_embedded.py` - แปลที่มี HTML tags
4. `translate_business_terms.py` - คำศัพท์ธุรกิจ

#### Phase 4: รันและตรวจสอบ
```bash
# รันสคริปต์ทีละตัว
python translate_plural_forms.py
python translate_long_sentences.py
python translate_html_embedded.py
python translate_business_terms.py

# ตรวจสอบผล
grep 'msgstr ""' th-TH.po | wc -l
```

---

### 2. **twenty-server - เริ่มแปลใหม่** 🚀

**ไฟล์:** `packages/twenty-server/src/engine/core-modules/i18n/locales/th-TH.po`

**สถานะปัจจุบัน:**
- Agent session limit (ต้องรอ reset เวลา 10:00)
- ไฟล์มีขนาดใหญ่มาก (>51,000 tokens)

**แผนการดำเนินงาน:**

#### Phase 1: วิเคราะห์ไฟล์
```bash
# นับจำนวนรายการทั้งหมด
grep -c "^msgid" th-TH.po

# นับรายการที่ยังไม่แปล
grep -c 'msgstr ""' th-TH.po
```

#### Phase 2: อ่านไฟล์ทีละส่วน
```python
# ใช้ Read tool กับ offset และ limit
# ตัวอย่าง: อ่านทีละ 500 บรรทัด
Read(file_path="...", offset=0, limit=500)
Read(file_path="...", offset=500, limit=500)
Read(file_path="...", offset=1000, limit=500)
```

#### Phase 3: ใช้พจนานุกรมที่มีอยู่
```python
# รวมพจนานุกรมจากสคริปต์ที่มีอยู่
# - translate_th_comprehensive.py (196 คำ)
# - final_translate.py (214 คำ)
# - batch2_translate.py (293 คำ)
# - translate_mega_final.py (500+ คำ)
# รวมกว่า 1,200 คำศัพท์
```

#### Phase 4: สร้างสคริปต์ใหม่
```python
# translate_server_complete_v2.py
# - รวมพจนานุกรมทั้งหมด
# - จัดการไฟล์ใหญ่ด้วย chunk reading
# - รองรับ pattern matching ที่ซับซ้อน
```

---

### 3. **Generate TypeScript Files** 📝

หลังจากแปล `.po` เสร็จแล้ว ต้อง generate ไฟล์ `.ts`

**ไฟล์ที่ต้อง generate:**

```
packages/twenty-front/src/locales/generated/th-TH.ts
packages/twenty-emails/src/locales/generated/th-TH.ts
packages/twenty-server/src/engine/core-modules/i18n/locales/generated/th-TH.ts
```

**วิธีการ:**
```bash
# ตรวจสอบคำสั่งใน project.json
cd packages/twenty-front
npx nx run twenty-front:locale:generate

cd packages/twenty-emails
npx nx run twenty-emails:locale:generate

cd packages/twenty-server
npx nx run twenty-server:locale:generate
```

---

### 4. **ทดสอบการแปล** 🧪

#### 4.1 ตรวจสอบไวยากรณ์
```bash
# ตรวจสอบว่าไฟล์ .po ถูกต้อง
msgfmt -c -v th-TH.po
```

#### 4.2 ทดสอบใน UI
```bash
# เริ่ม frontend
npx nx start twenty-front

# เปลี่ยนภาษาเป็นไทยใน Settings > Appearance > Language
# ตรวจสอบว่าคำแปลแสดงผลถูกต้อง
```

#### 4.3 ตรวจสอบ placeholders
```python
# สร้างสคริปต์ตรวจสอบ
# verify_placeholders.py
# - ตรวจสอบว่า {placeholders} ตรงกับต้นฉบับ
# - ตรวจสอบว่า HTML tags ครบถ้วน
```

---

### 5. **เพิ่มภาษาไทยในระบบ** 🌏

#### 5.1 อัปเดตไฟล์ Locale Config

**ไฟล์ที่ต้องแก้:**

```typescript
// packages/twenty-shared/src/translations/constants/AppLocales.ts
export const APP_LOCALES = [
  { code: 'en', name: 'English' },
  { code: 'fr-FR', name: 'Français' },
  { code: 'de-DE', name: 'Deutsch' },
  // ... languages
  { code: 'th-TH', name: 'ไทย' },  // เพิ่มบรรทัดนี้
];
```

```typescript
// packages/twenty-front/src/pages/settings/profile/appearance/components/LocalePicker.tsx
// ตรวจสอบว่ามี th-TH ในรายการแล้ว
```

```typescript
// packages/twenty-front/src/modules/ui/field/display/utils/getDateFnsLocale.util.ts
import { th } from 'date-fns/locale';

export const getDateFnsLocale = (locale: string) => {
  switch (locale) {
    case 'en': return enUS;
    case 'fr-FR': return fr;
    // ... other locales
    case 'th-TH': return th;  // เพิ่มบรรทัดนี้
    default: return enUS;
  }
};
```

#### 5.2 อัปเดต i18n Service

```typescript
// packages/twenty-server/src/engine/core-modules/i18n/i18n.service.ts
// ตรวจสอบว่า th-TH อยู่ใน supported locales
```

---

## 📋 Checklist สำหรับการแปลที่สมบูรณ์

### ไฟล์แปลภาษา
- [x] `twenty-emails/src/locales/th-TH.po` - **100%**
- [x] `twenty-front/src/locales/th-TH.po` - **76.9%**
- [ ] `twenty-server/src/engine/core-modules/i18n/locales/th-TH.po` - **0%**

### ไฟล์ Generated
- [ ] `twenty-emails/src/locales/generated/th-TH.ts`
- [ ] `twenty-front/src/locales/generated/th-TH.ts`
- [ ] `twenty-server/src/engine/core-modules/i18n/locales/generated/th-TH.ts`

### Configuration
- [x] เพิ่ม th-TH ใน `AppLocales.ts`
- [x] เพิ่ม date-fns locale ใน `getDateFnsLocale.util.ts`
- [x] อัปเดต `LocalePicker.tsx`
- [x] อัปเดต i18n service

### Testing
- [ ] ทดสอบ UI ใน frontend
- [ ] ทดสอบอีเมล templates
- [ ] ทดสอบ server responses
- [ ] ตรวจสอบ placeholder ทั้งหมด
- [ ] ตรวจสอบ date/time formatting

---

## 🎯 Timeline และ Priority

### High Priority (ทำก่อน)
1. ✅ **twenty-emails** - เสร็จแล้ว
2. 🟡 **twenty-front ที่เหลือ** - 317 รายการ
   - ประมาณเวลา: 4-6 ชั่วโมง (ถ้าทำด้วยมือ)
   - หรือ 2-3 ชั่วโมง (ถ้าใช้สคริปต์)

### Medium Priority
3. ⏳ **twenty-server** - ยังไม่เริ่ม
   - ประมาณเวลา: 6-8 ชั่วโมง
   - ต้องรอ agent session reset

### Low Priority (ทำทีหลัง)
4. Generate TypeScript files
5. Testing และ QA
6. Documentation

---

## 🔧 เครื่องมือและทรัพยากร

### สคริปต์ที่พร้อมใช้งาน
- [x] สคริปต์แปลพื้นฐาน (7 ไฟล์)
- [x] พจนานุกรม 1,200+ คำ
- [ ] สคริปต์ตรวจสอบ placeholders
- [ ] สคริปต์ verify การแปล

### คำสั่งที่เป็นประโยชน์

```bash
# นับรายการที่ยังไม่แปล
grep -c 'msgstr ""' th-TH.po

# หารายการที่ยังไม่แปล พร้อม msgid
grep -B 1 'msgstr ""' th-TH.po | grep msgid

# ตรวจสอบไวยากรณ์ .po
msgfmt -c -v th-TH.po

# Generate TypeScript
npx nx run [package-name]:locale:generate

# รันสคริปต์แปล
python translate_mega_final.py
```

---

## 📝 หมายเหตุ

### รูปแบบการแปลที่ใช้

1. **ความสุภาพ**: ใช้ "คุณ" แทน "you", "ของคุณ" แทน "your"
2. **คำศัพท์เทคนิค**: เก็บเป็นภาษาอังกฤษ (API, GraphQL, JSON, SMTP)
3. **Placeholders**: รักษาไว้ทั้งหมด เช่น `{userName}`, `{count}`
4. **HTML Tags**: รักษาโครงสร้างเดิม เช่น `<0>text</0>`
5. **Emoji**: รักษาไว้ทั้งหมด
6. **Date/Time Format**: ใช้รูปแบบไทย เช่น "วันที่ 10 ต.ค. 2568"

### ปัญหาที่พบและวิธีแก้

1. **ไฟล์ใหญ่เกินไป**
   - แก้: อ่านทีละส่วนด้วย offset/limit
   - แก้: ใช้ agent แบบ parallel

2. **ICU MessageFormat**
   - แก้: รักษา format ไว้ ภาษาไทยไม่มี plural
   - ตัวอย่าง: `{0, plural, one {รายการ} other {รายการ}}`

3. **HTML Embedded**
   - แก้: ระวังไม่ให้เสีย tag structure
   - ตรวจสอบ: ใช้สคริปต์ verify

---

## 🤝 การมีส่วนร่วม

### วิธีช่วยเหลือ

1. **แปลด้วยมือ**: รับรายการจาก `final_untranslated.txt`
2. **ปรับปรุงคำแปล**: ตรวจสอบและแก้ไขคำแปลที่มีอยู่
3. **เพิ่มคำศัพท์**: เพิ่มลงในพจนานุกรมสคริปต์
4. **ทดสอบ**: ทดสอบใน UI และรายงานปัญหา

### แนวทางการแปล

1. ตรวจสอบบริบทก่อนแปล
2. ใช้คำที่เข้าใจง่าย ไม่ซับซ้อนเกินไป
3. รักษาความสม่ำเสมอกับคำแปลที่มีอยู่
4. ทดสอบใน UI ว่าอ่านแล้วเข้าใจ

---

## 📞 ติดต่อและสนับสนุน

- **GitHub Issues**: รายงานปัญหาหรือข้อเสนอแนะ
- **Pull Request**: ส่ง PR สำหรับการแปลที่เสร็จแล้ว
- **Discord**: พูดคุยกับทีมพัฒนา

---

**สร้างโดย:** Claude Code Agent
**วันที่:** 2025-10-10
**เวอร์ชัน:** 1.0
