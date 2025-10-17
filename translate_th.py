#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script to translate Thai locale file for Twenty CRM
Translates empty msgstr entries from English to Thai
"""

import re
import sys

# Translation dictionary for common terms
TRANSLATIONS = {
    # Common UI terms
    "Account": "บัญชี",
    "Accounts": "บัญชี",
    "Action": "การดำเนินการ",
    "Actions": "การดำเนินการ",
    "Activate": "เปิดใช้งาน",
    "Active": "ใช้งานอยู่",
    "Add": "เพิ่ม",
    "Added": "เพิ่มแล้ว",
    "About": "เกี่ยวกับ",
    "Ability": "ความสามารถ",
    "Abort": "ยกเลิก",
    "API": "API",
    "API key": "API key",
    "API keys": "API keys",

    # Date/Time
    "Empty": "ว่างเปล่า",
    "Future": "อนาคต",
    "Loading": "กำลังโหลด",
    "Not": "ไม่ใช่",
    "NotEmpty": "ไม่ว่างเปล่า",
    "NotNull": "ไม่เป็นค่าว่าง",
    "Past": "อดีต",
    "Today": "วันนี้",
    "now": "ตอนนี้",

    # Common actions
    "Select": "เลือก",
    "Selected": "เลือกแล้ว",
    "Configure": "กำหนดค่า",
    "Type": "ประเภท",
    "Set": "ตั้งค่า",
    "Edit": "แก้ไข",
    "Delete": "ลบ",
    "Create": "สร้าง",
    "Update": "อัปเดต",
    "Save": "บันทึก",
    "Cancel": "ยกเลิก",

    # Objects
    "Field": "ช่อง",
    "Fields": "ช่อง",
    "Object": "ออบเจ็กต์",
    "Objects": "ออบเจ็กต์",
    "Record": "รายการ",
    "Records": "รายการ",
    "Workspace": "พื้นที่ทำงาน",
    "Dashboard": "แดชบอร์ด",
    "Filter": "ตัวกรอง",
    "Filters": "ตัวกรอง",
    "Sort": "เรียงลำดับ",
    "Settings": "การตั้งค่า",

    # Permissions
    "Permissions": "สิทธิ์",
    "Permission": "สิทธิ์",
    "Role": "บทบาท",
    "Roles": "บทบาท",
    "User": "ผู้ใช้",
    "Users": "ผู้ใช้",

    # Workflow
    "Workflow": "เวิร์กโฟลว์",
    "Trigger": "ทริกเกอร์",
    "Node": "โหนด",
    "Draft": "แบบร่าง",

    # Other
    "Form": "ฟอร์ม",
    "Input": "ข้อมูลนำเข้า",
    "Output": "ข้อมูลส่งออก",
    "File": "ไฟล์",
    "Files": "ไฟล์",
    "Upload": "อัปโหลด",
    "Download": "ดาวน์โหลด",
    "Import": "นำเข้า",
    "Export": "ส่งออก",
    "View": "มุมมอง",
    "Views": "มุมมอง",
    "Table": "ตาราง",
    "List": "รายการ",
    "Card": "การ์ด",
    "Block": "บล็อก",
    "Button": "ปุ่ม",
    "Menu": "เมนู",
    "Option": "ตัวเลือก",
    "Options": "ตัวเลือก",
    "Favorite": "รายการโปรด",
    "Favorites": "รายการโปรด",
    "Widget": "วิดเจ็ต",
    "Subscription": "การสมัครสมาชิก",
    "Billing": "การเรียกเก็บเงิน",
    "Plan": "แผน",
    "Domain": "โดเมน",
    "Domains": "โดเมน",
    "Email": "Email",
    "Password": "รหัสผ่าน",
    "Security": "ความปลอดภัย",
    "SSO": "SSO",
    "Verification": "การยืนยัน",
    "Profile": "โปรไฟล์",
    "Appearance": "รูปลักษณ์",
    "Language": "ภาษา",
    "Timezone": "เขตเวลา",
    "Format": "รูปแบบ",
    "General": "ทั่วไป",
    "Integration": "การเชื่อมต่อ",
    "Developers": "นักพัฒนา",
    "Webhooks": "Webhooks",
    "Calendar": "ปฏิทิน",
    "Calendars": "ปฏิทิน",
    "Connection": "การเชื่อมต่อ",
    "Connected": "เชื่อมต่อแล้ว",
    "Disconnect": "ยกเลิกการเชื่อมต่อ",
    "Sync": "ซิงค์",
    "Message": "ข้อความ",
    "Messages": "ข้อความ",
    "Notification": "การแจ้งเตือน",
    "Notifications": "การแจ้งเตือน",
    "Activity": "กิจกรรม",
    "Activities": "กิจกรรม",
    "Task": "งาน",
    "Tasks": "งาน",
    "Note": "บันทึก",
    "Notes": "บันทึก",
    "Attachment": "ไฟล์แนบ",
    "Attachments": "ไฟล์แนบ",
    "Company": "บริษัท",
    "Companies": "บริษัท",
    "Contact": "ผู้ติดต่อ",
    "Contacts": "ผู้ติดต่อ",
    "Person": "บุคคล",
    "People": "บุคคล",
    "Opportunity": "โอกาส",
    "Opportunities": "โอกาส",
}

def translate_simple(text):
    """Translate simple strings using the dictionary"""
    if text in TRANSLATIONS:
        return TRANSLATIONS[text]
    return None

def translate_with_placeholders(msgid):
    """Translate text with placeholders"""
    # Handle specific patterns

    # Pattern: ": Empty", ": Future", etc.
    if msgid.startswith(": "):
        word = msgid[2:]
        if word in TRANSLATIONS:
            return f": {TRANSLATIONS[word]}"

    # Pattern: "Add ..."
    if msgid.startswith("Add "):
        rest = msgid[4:]
        if rest in TRANSLATIONS:
            return f"เพิ่ม{TRANSLATIONS[rest]}"

    # Pattern: "... selected"
    if " selected" in msgid and "{" in msgid:
        return msgid.replace(" selected", " เลือกแล้ว")

    # Pattern: "... of ..."
    if " of " in msgid and "{" in msgid:
        return msgid.replace(" of ", " ของ ")

    # Pattern: "... - ..."
    if " - " in msgid and "{" in msgid:
        return msgid  # Keep as is (like price formats)

    # Pattern: "... file(s) failed to upload"
    if "file(s) failed to upload" in msgid:
        return msgid.replace(" file(s) failed to upload", " ไฟล์อัปโหลดไม่สำเร็จ")

    # Pattern: "... out of ... records imported"
    if "out of" in msgid and "records imported" in msgid:
        return msgid.replace(" out of ", " จาก ").replace(" records imported.", " รายการนำเข้าแล้ว")

    # Pattern: "... can ... records"
    if " can " in msgid and " records" in msgid:
        return msgid.replace(" can ", " สามารถ ").replace(" records", " รายการ")

    # Pattern: "... can't ... records"
    if " can't " in msgid and " records" in msgid:
        return msgid.replace(" can't ", " ไม่สามารถ ").replace(" records", " รายการ")

    # Pattern: "... will be assigned to the ... role"
    if "will be assigned to the" in msgid and "role" in msgid:
        return msgid.replace(" will be assigned to the ", " จะถูกกำหนดให้มีบทบาท ").replace(" role.", "")

    # Pattern: "... will be unassigned from the following role"
    if "will be unassigned from the following role" in msgid:
        return msgid.replace(" will be unassigned from the following role:", " จะถูกยกเลิกบทบาทต่อไปนี้:")

    return None

def main():
    file_path = r"D:\Project Dear\twenty\packages\twenty-front\src\locales\th-TH.po"

    with open(file_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    translated_count = 0
    i = 0

    while i < len(lines):
        line = lines[i]

        # Find msgid/msgstr pairs
        if line.startswith('msgid "') and not line.startswith('msgid ""'):
            msgid_line = line
            msgid = msgid_line[7:-2]  # Extract text between quotes

            # Look for corresponding msgstr
            j = i + 1
            while j < len(lines) and not lines[j].startswith('msgstr'):
                j += 1

            if j < len(lines) and lines[j] == 'msgstr ""\n':
                # Empty msgstr found - translate it
                translation = translate_simple(msgid)
                if not translation:
                    translation = translate_with_placeholders(msgid)

                if translation:
                    lines[j] = f'msgstr "{translation}"\n'
                    translated_count += 1

            i = j + 1
        else:
            i += 1

    # Write back
    with open(file_path, 'w', encoding='utf-8') as f:
        f.writelines(lines)

    print(f"Translated {translated_count} entries")

if __name__ == "__main__":
    main()
