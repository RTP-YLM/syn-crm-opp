#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Comprehensive Thai translation script for Twenty CRM
"""

import re

# Comprehensive translation mappings
TRANSLATIONS = {
    # UI Actions & States
    "Activate": "เปิดใช้งาน",
    "Activated": "เปิดใช้งานแล้ว",
    "Deactivate": "ปิดใช้งาน",
    "Active": "ใช้งานอยู่",
    "Inactive": "ไม่ได้ใช้งาน",
    "Add": "เพิ่ม",
    "Added": "เพิ่มแล้ว",
    "Edit": "แก้ไข",
    "Delete": "ลบ",
    "Deleted": "ลบแล้ว",
    "Create": "สร้าง",
    "Created": "สร้างแล้ว",
    "Update": "อัปเดต",
    "Updated": "อัปเดตแล้ว",
    "Save": "บันทึก",
    "Saved": "บันทึกแล้ว",
    "Cancel": "ยกเลิก",
    "Canceled": "ยกเลิกแล้ว",
    "Abort": "ยกเลิก",
    "Select": "เลือก",
    "Selected": "เลือกแล้ว",
    "Configure": "กำหนดค่า",
    "Set": "ตั้งค่า",
    "Reset": "รีเซ็ต",
    "Loading": "กำลังโหลด",
    "Importing": "กำลังนำเข้า",
    "Imported": "นำเข้าแล้ว",
    "Uploading": "กำลังอัปโหลด",
    "Upload": "อัปโหลด",
    "Uploaded": "อัปโหลดแล้ว",
    "Download": "ดาวน์โหลด",
    "Downloaded": "ดาวน์โหลดแล้ว",
    "Import": "นำเข้า",
    "Export": "ส่งออก",
    "Sync": "ซิงค์",
    "Synced": "ซิงค์แล้ว",
    "Connect": "เชื่อมต่อ",
    "Connected": "เชื่อมต่อแล้ว",
    "Disconnect": "ยกเลิกการเชื่อมต่อ",
    "Disconnected": "ยกเลิกการเชื่อมต่อแล้ว",

    # Status & States
    "Empty": "ว่างเปล่า",
    "Not Empty": "ไม่ว่างเปล่า",
    "NotEmpty": "ไม่ว่างเปล่า",
    "Null": "ค่าว่าง",
    "NotNull": "ไม่เป็นค่าว่าง",
    "Future": "อนาคต",
    "Past": "อดีต",
    "Today": "วันนี้",
    "now": "ตอนนี้",
    "Not": "ไม่ใช่",
    "Loading...": "กำลังโหลด...",

    # Objects & Data
    "Account": "บัญชี",
    "Accounts": "บัญชี",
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
    "Type": "ประเภท",
    "Types": "ประเภท",

    # Forms & UI Elements
    "Form": "ฟอร์ม",
    "Input": "ข้อมูลนำเข้า",
    "Inputs": "ข้อมูลนำเข้า",
    "Output": "ข้อมูลส่งออก",
    "File": "ไฟล์",
    "Files": "ไฟล์",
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
    "Widget": "วิดเจ็ต",

    # Permissions & Roles
    "Permission": "สิทธิ์",
    "Permissions": "สิทธิ์",
    "Role": "บทบาท",
    "Roles": "บทบาท",
    "User": "ผู้ใช้",
    "Users": "ผู้ใช้",
    "Member": "สมาชิก",
    "Members": "สมาชิก",
    "Action": "การดำเนินการ",
    "Actions": "การดำเนินการ",
    "Ability": "ความสามารถ",

    # Workflow
    "Workflow": "เวิร์กโฟลว์",
    "Workflows": "เวิร์กโฟลว์",
    "Trigger": "ทริกเกอร์",
    "Node": "โหนด",
    "Draft": "แบบร่าง",
    "Step": "ขั้นตอน",
    "Steps": "ขั้นตอน",

    # Favorites & Navigation
    "Favorite": "รายการโปรด",
    "Favorites": "รายการโปรด",

    # Billing & Subscription
    "Subscription": "การสมัครสมาชิก",
    "Billing": "การเรียกเก็บเงิน",
    "Plan": "แผน",
    "Trial": "ทดลองใช้",

    # Security & Auth
    "Password": "รหัสผ่าน",
    "Security": "ความปลอดภัย",
    "Verification": "การยืนยัน",
    "2FA": "การยืนยันตัวตนแบบ 2 ชั้น",

    # Settings & Config
    "Profile": "โปรไฟล์",
    "Appearance": "รูปลักษณ์",
    "Language": "ภาษา",
    "Timezone": "เขตเวลา",
    "Format": "รูปแบบ",
    "General": "ทั่วไป",
    "About": "เกี่ยวกับ",

    # Integration & Development
    "Integration": "การเชื่อมต่อ",
    "Developers": "นักพัฒนา",
    "Domain": "โดเมน",
    "Domains": "โดเมน",

    # Communication
    "Calendar": "ปฏิทิน",
    "Calendars": "ปฏิทิน",
    "Connection": "การเชื่อมต่อ",
    "Message": "ข้อความ",
    "Messages": "ข้อความ",
    "Notification": "การแจ้งเตือน",
    "Notifications": "การแจ้งเตือน",

    # CRM Objects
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

    # Misc
    "Deletion": "การลบ",
    "Method": "วิธีการ",
    "Rule": "กฎ",
    "Public": "สาธารณะ",
    "Approved": "อนุมัติ",
    "Access": "การเข้าถึง",
    "Provider": "ผู้ให้บริการ",
    "Identity": "ข้อมูลประจำตัว",
    "Blocklist": "รายการบล็อก",
    "Handoff": "การส่งต่อ",
    "Execution": "การดำเนินการ",
    "Executions": "การดำเนินการ",
}

def translate_text(msgid):
    """Main translation function"""

    # Empty or special strings
    if msgid == "":
        return None
    if msgid == "[empty string]":
        return "[สตริงว่าง]"
    if msgid == "••••••••":
        return "••••••••"  # Keep password mask as is

    # Pattern: ": <word>"
    if msgid.startswith(": "):
        word = msgid[2:]
        if word == "Loading...":
            return ": กำลังโหลด..."
        trans = TRANSLATIONS.get(word)
        return f": {trans}" if trans else None

    # Pattern: "· {placeholder}"
    if msgid.startswith("· {") and msgid.endswith("}"):
        return msgid  # Keep placeholder format

    # Plural patterns (keep ICU format)
    if "{0, plural," in msgid or "plural" in msgid:
        return msgid  # These need special handling

    # Step patterns
    match = re.match(r"^(\d+)\.\s+(.+)$", msgid)
    if match:
        num, rest = match.groups()
        if rest == "Type":
            return f"{num}. ประเภท"
        elif rest == "Configure":
            return f"{num}. กำหนดค่า"
        elif rest.startswith("Select"):
            rest_trans = rest.replace("Select a field type", "เลือกประเภทช่อง")
            rest_trans = rest_trans.replace("Select an object", "เลือกออบเจ็กต์")
            return f"{num}. {rest_trans}"
        elif rest.startswith("Configure"):
            rest_trans = rest.replace("Configure field", "กำหนดค่าช่อง")
            return f"{num}. {rest_trans}"
        elif rest.startswith("Set"):
            # Handle "Set {objectLabelPlural} permissions"
            return msgid.replace("Set ", "ตั้งค่า ").replace(" permissions", " สิทธิ์")

    # Number + text patterns (like "10,000 workflow node executions")
    if "workflow node executions" in msgid:
        return msgid.replace(" workflow node executions", " ครั้งการรันโหนดเวิร์กโฟลว์")

    # Time format patterns
    if msgid.startswith("12h (") or msgid.startswith("24h ("):
        return msgid  # Keep time format as is

    # Sentences and phrases
    sentences = {
        "2FA Method has been deleted successfully.": "ลบวิธีการยืนยันตัวตนแบบ 2 ชั้นสำเร็จแล้ว",
        "2FA Method Reset": "รีเซ็ตวิธีการยืนยันตัวตนแบบ 2 ชั้น",
        "A draft already exists": "มีแบบร่างอยู่แล้ว",
        "A draft already exists for this workflow. Are you sure you want to erase it?": "มีแบบร่างสำหรับเวิร์กโฟลว์นี้อยู่แล้ว คุณแน่ใจหรือไม่ว่าต้องการลบทิ้ง?",
        "A role must be selected for the API key": "ต้องเลือกบทบาทสำหรับ API key",
        "A shared environment where you will be able to manage your customer relations with your team.": "สภาพแวดล้อมการทำงานร่วมกันที่คุณสามารถจัดการความสัมพันธ์กับลูกค้าร่วมกับทีมของคุณได้",
        "A verification email has been sent to": "ส่งอีเมลยืนยันไปยัง",
        "Ability to edit all settings": "สามารถแก้ไขการตั้งค่าทั้งหมดได้",
        "Ability to interact with this object's fields.": "สามารถโต้ตอบกับช่องของออบเจ็กต์นี้ได้",
        "About my subscription": "เกี่ยวกับการสมัครสมาชิกของฉัน",
        "About this user": "เกี่ยวกับผู้ใช้นี้",
        "About this workspace": "เกี่ยวกับพื้นที่ทำงานนี้",
        "Account - Settings": "บัญชี - การตั้งค่า",
        "Account Deletion": "การลบบัญชี",
        "Active API keys created by you or your team.": "API keys ที่ใช้งานอยู่ซึ่งสร้างโดยคุณหรือทีมของคุณ",
        "Add a Trigger": "เพิ่มทริกเกอร์",
        "Add account": "เพิ่มบัญชี",
        "Add Approved Access Domain": "เพิ่มโดเมนที่อนุมัติให้เข้าถึง",
        "Add Block": "เพิ่มบล็อก",
        "Add Field": "เพิ่มช่อง",
        "Add file": "เพิ่มไฟล์",
        "Add filter": "เพิ่มตัวกรอง",
        "Add first filter": "เพิ่มตัวกรองแรก",
        "Add Handoff": "เพิ่มการส่งต่อ",
        "Add inputs to your form": "เพิ่มข้อมูลนำเข้าลงในฟอร์มของคุณ",
        "Add new": "เพิ่มใหม่",
        "Add New": "เพิ่มใหม่",
        "Add node": "เพิ่มโหนด",
        "Add Node": "เพิ่มโหนด",
        "Add object": "เพิ่มออบเจ็กต์",
        "Add object permission": "เพิ่มสิทธิ์ออบเจ็กต์",
        "Add option": "เพิ่มตัวเลือก",
        "Add or remove users": "เพิ่มหรือลบผู้ใช้",
        "Add Output Field": "เพิ่มช่องข้อมูลส่งออก",
        "Add Public Domain": "เพิ่มโดเมนสาธารณะ",
        "Add rule": "เพิ่มกฎ",
        "Add SSO Identity Provider": "เพิ่มผู้ให้บริการข้อมูลประจำตัว SSO",
        "Add to blocklist": "เพิ่มไปยังรายการบล็อก",
        "Add to Favorite": "เพิ่มไปยังรายการโปรด",
        "Add to favorites": "เพิ่มไปยังรายการโปรด",
        "Add view": "เพิ่มมุมมอง",
        "Add Widget": "เพิ่มวิดเจ็ต",
    }

    if msgid in sentences:
        return sentences[msgid]

    # Pattern: "Add your first {objectLabel}"
    if msgid.startswith("Add your first {") and msgid.endswith("}"):
        return msgid.replace("Add your first ", "เพิ่ม").replace(" แรกของคุณ", "")

    # Pattern: "Added {beautifiedCreatedAt}"
    if msgid.startswith("Added {") and msgid.endswith("}"):
        return msgid.replace("Added ", "เพิ่มเมื่อ ")

    # Pattern: "{count} selected"
    if " selected" in msgid and "{" in msgid:
        return msgid.replace(" selected", " เลือกแล้ว")

    # Pattern: "{label} of {label}"
    if " of " in msgid and "{" in msgid:
        return msgid.replace(" of ", " ของ ")

    # Pattern: "can/can't ... records"
    if " can " in msgid and " records" in msgid:
        return msgid.replace(" can ", " สามารถ ").replace(" records", " รายการ")
    if " can't " in msgid and " records" in msgid:
        return msgid.replace(" can't ", " ไม่สามารถ ").replace(" records", " รายการ")

    # Pattern: "will be assigned"
    if "will be assigned to the" in msgid:
        return msgid.replace(" will be assigned to the ", " จะถูกกำหนดให้มีบทบาท ").replace(' role.', '')

    # Pattern: "will be unassigned"
    if "will be unassigned from the following role:" in msgid:
        return msgid.replace(" will be unassigned from the following role:", " จะถูกยกเลิกบทบาทต่อไปนี้:")

    # Pattern: "file(s) failed to upload"
    if "file(s) failed to upload" in msgid:
        return msgid.replace(" file(s) failed to upload", " ไฟล์อัปโหลดไม่สำเร็จ")

    # Pattern: "out of ... records imported"
    if "out of" in msgid and "records imported" in msgid:
        return msgid.replace(" out of ", " จาก ").replace(" records imported.", " รายการนำเข้าแล้ว")

    # Pattern: "Actions users can perform on this object"
    if msgid == "Actions users can perform on this object":
        return "การดำเนินการที่ผู้ใช้สามารถทำกับออบเจ็กต์นี้ได้"

    # Pattern: "Actions permissions"
    if msgid == "Actions permissions":
        return "สิทธิ์การดำเนินการ"

    # Pattern: "Activate Workflow"
    if msgid == "Activate Workflow":
        return "เปิดใช้งานเวิร์กโฟลว์"

    # Pattern: "ACS Url copied to clipboard"
    if msgid == "ACS Url copied to clipboard":
        return "คัดลอก ACS Url ไปยังคลิปบอร์ดแล้ว"

    # Simple word lookup
    if msgid in TRANSLATIONS:
        return TRANSLATIONS[msgid]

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
            # Extract msgid text
            msgid_match = re.match(r'msgid "(.*)"', line)
            if msgid_match:
                msgid = msgid_match.group(1)

                # Look for corresponding msgstr
                j = i + 1
                while j < len(lines) and not lines[j].startswith('msgstr'):
                    j += 1

                if j < len(lines) and lines[j].strip() == 'msgstr ""':
                    # Empty msgstr found - translate it
                    translation = translate_text(msgid)

                    if translation:
                        lines[j] = f'msgstr "{translation}"\n'
                        translated_count += 1

                i = j + 1
            else:
                i += 1
        else:
            i += 1

    # Write back
    with open(file_path, 'w', encoding='utf-8') as f:
        f.writelines(lines)

    print(f"Translated {translated_count} entries")
    return translated_count

if __name__ == "__main__":
    count = main()
    print(f"\nTotal translations added: {count}")
