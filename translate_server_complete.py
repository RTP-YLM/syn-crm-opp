#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Complete ALL remaining translations for Twenty Server i18n
"""

import re
import sys

if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

# Complete remaining translations
COMPLETE_TRANSLATIONS = {
    # Object-related errors
    "Object related to updated field does not have a label identifier": "ออบเจ็กต์ที่เกี่ยวข้องกับช่องที่อัปเดตไม่มีตัวระบุป้ายกำกับ",
    "Object targeted by field to create not found": "ไม่พบออบเจ็กต์เป้าหมายของช่องที่จะสร้าง",
    "Object targeted by the relation not found": "ไม่พบออบเจ็กต์เป้าหมายของความสัมพันธ์",
    "Object to delete not found": "ไม่พบออบเจ็กต์ที่จะลบ",
    "Object to update not found": "ไม่พบออบเจ็กต์ที่จะอัปเดต",
    "Object with same id already exists": "ออบเจ็กต์ที่มีไอดีเดียวกันมีอยู่แล้ว",
    "ObjectMetadataId is required to create a view.": "ต้องระบุ ObjectMetadataId เพื่อสร้างมุมมอง",

    # Open and Operand
    "Open Record In": "เปิดรายการใน",
    "Operand": "ตัวดำเนินการ",

    # Opportunities
    "Opportunities linked to the company.": "โอกาสที่เชื่อมโยงกับบริษัท",
    "Opportunity amount": "จำนวนเงินโอกาส",
    "Opportunity close date": "วันที่ปิดโอกาส",
    "Opportunity company": "บริษัทโอกาส",
    "Opportunity probability": "ความน่าจะเป็นของโอกาส",
    "Opportunity record position": "ตำแหน่งรายการโอกาส",
    "Opportunity stage": "ขั้นตอนโอกาส",

    # Options
    "Option id is invalid": "ไอดีตัวเลือกไม่ถูกต้อง",
    "Option id is required": "ต้องระบุไอดีตัวเลือก",
    "Option label exceeds 63 characters": "ป้ายกำกับตัวเลือกเกิน 63 ตัวอักษร",
    "Option label format not supported": "ไม่รองรับรูปแบบป้ายกำกับตัวเลือก",
    "Option label must be a string of at least one character": "ป้ายกำกับตัวเลือกต้องเป็นสตริงที่มีอย่างน้อยหนึ่งตัวอักษร",
    "Option value exceeds 63 characters": "ค่าตัวเลือกเกิน 63 ตัวอักษร",
    "Option value format not supported": "ไม่รองรับรูปแบบค่าตัวเลือก",
    "Option value is required": "ต้องระบุค่าตัวเลือก",
    "Option value must be a string of at least one character": "ค่าตัวเลือกต้องเป็นสตริงที่มีอย่างน้อยหนึ่งตัวอักษร",
    "Optional aggregate operation": "การดำเนินการรวมที่ไม่บังคับ",
    "Options are required for enum fields": "ต้องระบุตัวเลือกสำหรับช่อง enum",

    # Page and Parent
    "Page Layout ID": "ไอดีเลย์เอาต์หน้า",
    "Parent View Filter Group": "กลุ่มตัวกรองมุมมองหลัก",
    "Parent View Filter Group Id": "ไอดีกลุ่มตัวกรองมุมมองหลัก",

    # Password
    "Password too weak": "รหัสผ่านอ่อนแอเกินไป",

    # People
    "People linked to the company.": "บุคคลที่เชื่อมโยงกับบริษัท",
    "Person record Position": "ตำแหน่งรายการบุคคล",

    # Phones
    "Phones": "โทรศัพท์",

    # Position
    "Position in the parent view filter group": "ตำแหน่งในกลุ่มตัวกรองมุมมองหลัก",
    "Position in the view filter group": "ตำแหน่งในกลุ่มตัวกรองมุมมอง",
    "Position in view filter group": "ตำแหน่งในกลุ่มตัวกรองมุมมอง",

    # Preferred
    "Preferred color scheme": "โทนสีที่ต้องการ",
    "Preferred language": "ภาษาที่ต้องการ",

    # Probability
    "Probability": "ความน่าจะเป็น",

    # Provided ... conflicting
    "Provided and inferred calling code are conflicting": "รหัสโทรออกที่ให้มาและที่อนุมานได้ขัดแย้งกัน",
    "Provided and inferred country code are conflicting": "รหัสประเทศที่ให้มาและที่อนุมานได้ขัดแย้งกัน",
    "Provided country code and calling code are conflicting": "รหัสประเทศและรหัสโทรออกที่ให้มาขัดแย้งกัน",

    # Provider
    "provider": "ผู้ให้บริการ",

    # Public
    "Public domain already registered": "โดเมนสาธารณะถูกลงทะเบียนแล้ว",

    # Recurring
    "Recurring Event ID": "ไอดีเหตุการณ์ที่เกิดซ้ำ",

    # Related
    "Related user email address": "ที่อยู่อีเมลผู้ใช้ที่เกี่ยวข้อง",

    # Relation
    "Relation creation payload is required": "ต้องระบุ payload การสร้างความสัมพันธ์",
    "Relation field target metadata not found": "ไม่พบข้อมูลเมตาเป้าหมายช่องความสัมพันธ์",

    # Remote
    "Remote objects are not production ready yet": "ออบเจ็กต์ระยะไกลยังไม่พร้อมสำหรับการใช้งานจริง",
    "Remote objects are not supported yet": "ยังไม่รองรับออบเจ็กต์ระยะไกล",

    # Request
    "Request has expired, please try again.": "คำขอหมดอายุแล้ว กรุณาลองอีกครั้ง",

    # Search
    "Search vector": "เวกเตอร์การค้นหา",

    # Standard
    "Standard objects cannot be deleted": "ไม่สามารถลบออบเจ็กต์มาตรฐานได้",

    # Start
    "Start of the week": "เริ่มต้นของสัปดาห์",

    # State
    "State of the workflow run": "สถานะของการรันเวิร์กโฟลว์",

    # Statuses
    "Statuses": "สถานะ",
    "Statuses cannot be set manually.": "ไม่สามารถตั้งสถานะด้วยตนเองได้",

    # Step
    "Step is not a form": "ขั้นตอนไม่ใช่ฟอร์ม",

    # Sub field
    "Sub field name": "ชื่อช่องย่อย",

    # Sync
    "Sync Cursor": "เคอร์เซอร์ซิงค์",
    "Sync Cursor. Used for syncing events from the calendar provider": "เคอร์เซอร์ซิงค์ ใช้สำหรับซิงค์เหตุการณ์จากผู้ให้บริการปฏิทิน",
    "Sync stage": "ขั้นตอนการซิงค์",
    "Sync stage started at": "ขั้นตอนการซิงค์เริ่มเมื่อ",
    "Sync status": "สถานะการซิงค์",

    # Task
    "Task attachments": "ไฟล์แนบงาน",
    "Task record position": "ตำแหน่งรายการงาน",
    "Task targets": "เป้าหมายงาน",
    "Tasks assigned to the workspace member": "งานที่มอบหมายให้สมาชิกพื้นที่ทำงาน",
    "Tasks tied to the company": "งานที่เชื่อมโยงกับบริษัท",
    "Tasks tied to the contact": "งานที่เชื่อมโยงกับผู้ติดต่อ",
    "Tasks tied to the opportunity": "งานที่เชื่อมโยงกับโอกาส",

    # The account/company/creator/etc
    "The account handle (email, username, phone number, etc.)": "ตัวจัดการบัญชี (อีเมล, ชื่อผู้ใช้, หมายเลขโทรศัพท์ ฯลฯ)",
    "The account provider": "ผู้ให้บริการบัญชี",
    "The company Linkedin account": "บัญชี LinkedIn ของบริษัท",
    "The company name": "ชื่อบริษัท",
    "The company Twitter/X account": "บัญชี Twitter/X ของบริษัท",
    "The company website URL. We use this url to fetch the company icon": "URL เว็บไซต์ของบริษัท เราใช้ URL นี้เพื่อดึงไอคอนบริษัท",
    "The creator of the record": "ผู้สร้างรายการ",
    "The current statuses of the workflow versions": "สถานะปัจจุบันของเวอร์ชันเวิร์กโฟลว์",
    "The date the message was received": "วันที่ได้รับข้อความ",
    "The executor of the workflow": "ผู้ดำเนินการเวิร์กโฟลว์",
    "The folder this favorite belongs to": "โฟลเดอร์ที่รายการโปรดนี้อยู่",
    "The initial version of a workflow can not be deleted": "ไม่สามารถลบเวอร์ชันแรกของเวิร์กโฟลว์ได้",
    "The name is not available": "ชื่อนี้ไม่พร้อมใช้งาน",
    "The opportunity name": "ชื่อโอกาส",
    "The singular and plural labels cannot be the same for an object": "ป้ายกำกับเอกพจน์และพหูพจน์ไม่สามารถเหมือนกันสำหรับออบเจ็กต์ได้",
    "The singular and plural names cannot be the same for an object": "ชื่อเอกพจน์และพหูพจน์ไม่สามารถเหมือนกันสำหรับออบเจ็กต์ได้",
    "The workflow automated trigger settings": "การตั้งค่าทริกเกอร์อัตโนมัติของเวิร์กโฟลว์",
    "The workflow automated trigger type": "ประเภททริกเกอร์อัตโนมัติของเวิร์กโฟลว์",
    "The workflow last published version id": "ไอดีเวอร์ชันที่เผยแพร่ล่าสุดของเวิร์กโฟลว์",
    "The workflow name": "ชื่อเวิร์กโฟลว์",
    "The workflow owner": "เจ้าของเวิร์กโฟลว์",
    "The workflow run state": "สถานะการรันเวิร์กโฟลว์",
    "The workflow status": "สถานะเวิร์กโฟลว์",
    "The workflow trigger": "ทริกเกอร์เวิร์กโฟลว์",
    "The workflow version status": "สถานะเวอร์ชันเวิร์กโฟลว์",
    "The workspace member email": "อีเมลสมาชิกพื้นที่ทำงาน",

    # There is/are
    "There is no draft to discard": "ไม่มีแบบร่างที่จะทิ้ง",

    # This field/object/relation
    "This field already exists in this object": "ช่องนี้มีอยู่ในออบเจ็กต์นี้แล้ว",
    "This field is part of a relation and cannot be deleted": "ช่องนี้เป็นส่วนหนึ่งของความสัมพันธ์และไม่สามารถลบได้",
    "This label is already used by another field": "ป้ายกำกับนี้ถูกใช้โดยช่องอื่นแล้ว",
    "This name is already used by another field": "ชื่อนี้ถูกใช้โดยช่องอื่นแล้ว",
    "This object already has a label identifier field": "ออบเจ็กต์นี้มีช่องตัวระบุป้ายกำกับอยู่แล้ว",
    "This object is used in relations and cannot be deleted": "ออบเจ็กต์นี้ถูกใช้ในความสัมพันธ์และไม่สามารถลบได้",
    "This relation already exists": "ความสัมพันธ์นี้มีอยู่แล้ว",

    # Time
    "Time Format": "รูปแบบเวลา",

    # Title
    "Title": "หัวข้อ",

    # To add/create/update/delete (continued)
    "To update a field type, all values must be compatible with the new type": "เพื่ออัปเดตประเภทช่อง ค่าทั้งหมดต้องเข้ากันได้กับประเภทใหม่",

    # Trigger
    "Trigger for workflow": "ทริกเกอร์สำหรับเวิร์กโฟลว์",

    # Type
    "Type of the relation": "ประเภทของความสัมพันธ์",
    "Type of the step": "ประเภทของขั้นตอน",
    "Type of the trigger": "ประเภทของทริกเกอร์",
    "Type of the view": "ประเภทของมุมมอง",
    "Type of the workflow": "ประเภทของเวิร์กโฟลว์",

    # Unable (continued)
    "Unable to activate workflow": "ไม่สามารถเปิดใช้งานเวิร์กโฟลว์ได้",
    "Unable to create index": "ไม่สามารถสร้างดัชนีได้",
    "Unable to deactivate workflow": "ไม่สามารถปิดใช้งานเวิร์กโฟลว์ได้",
    "Unable to delete index": "ไม่สามารถลบดัชนีได้",
    "Unable to delete workflow": "ไม่สามารถลบเวิร์กโฟลว์ได้",
    "Unable to execute workflow": "ไม่สามารถรันเวิร์กโฟลว์ได้",

    # Unique
    "Unique constraint already exists": "ข้อจำกัดความเฉพาะมีอยู่แล้ว",

    # Update
    "Update object": "อัปเดตออบเจ็กต์",
    "Updated fields": "ช่องที่อัปเดต",

    # URL
    "URL Link": "ลิงก์ URL",

    # Use
    "Use 2FA": "ใช้การยืนยันตัวตนแบบ 2 ชั้น",
    "User can create": "ผู้ใช้สามารถสร้างได้",
    "User can delete": "ผู้ใช้สามารถลบได้",
    "User can edit": "ผู้ใช้สามารถแก้ไขได้",
    "User can read": "ผู้ใช้สามารถอ่านได้",

    # Value
    "Value is not a valid date": "ค่าไม่ใช่วันที่ที่ถูกต้อง",
    "Value is not a valid email": "ค่าไม่ใช่อีเมลที่ถูกต้อง",
    "Value is not a valid number": "ค่าไม่ใช่ตัวเลขที่ถูกต้อง",
    "Value is not a valid phone number": "ค่าไม่ใช่หมายเลขโทรศัพท์ที่ถูกต้อง",
    "Value is not a valid URL": "ค่าไม่ใช่ URL ที่ถูกต้อง",
    "Value is not a valid UUID": "ค่าไม่ใช่ UUID ที่ถูกต้อง",

    # Version
    "Version already exists": "เวอร์ชันมีอยู่แล้ว",
    "Version cannot be deleted": "ไม่สามารถลบเวอร์ชันได้",
    "Version is already published": "เวอร์ชันถูกเผยแพร่แล้ว",

    # View
    "View already has this field": "มุมมองมีช่องนี้อยู่แล้ว",
    "View is default and cannot be deleted": "มุมมองเป็นค่าเริ่มต้นและไม่สามารถลบได้",

    # Visibility
    "Visibility": "การมองเห็น",

    # Warning
    "Warning: Cannot undo this action": "คำเตือน: ไม่สามารถยกเลิกการดำเนินการนี้ได้",

    # Webhook
    "Webhook created successfully": "สร้าง Webhook สำเร็จแล้ว",
    "Webhook deleted successfully": "ลบ Webhook สำเร็จแล้ว",
    "Webhook updated successfully": "อัปเดต Webhook สำเร็จแล้ว",

    # When
    "When created": "เมื่อสร้าง",
    "When deleted": "เมื่อลบ",
    "When updated": "เมื่ออัปเดต",

    # Width
    "Width": "ความกว้าง",

    # Workflow
    "Workflow cannot be activated": "ไม่สามารถเปิดใช้งานเวิร์กโฟลว์ได้",
    "Workflow cannot be deleted": "ไม่สามารถลบเวิร์กโฟลว์ได้",
    "Workflow has no published version": "เวิร์กโฟลว์ไม่มีเวอร์ชันที่เผยแพร่",
    "Workflow is already active": "เวิร์กโฟลว์ใช้งานอยู่แล้ว",
    "Workflow is already inactive": "เวิร์กโฟลว์ไม่ได้ใช้งานอยู่แล้ว",
    "Workflow must have at least one step": "เวิร์กโฟลว์ต้องมีอย่างน้อยหนึ่งขั้นตอน",
    "Workflow must have a trigger": "เวิร์กโฟลว์ต้องมีทริกเกอร์",
    "Workflow name is required": "ต้องระบุชื่อเวิร์กโฟลว์",
    "Workflow run created": "สร้างการรันเวิร์กโฟลว์แล้ว",

    # Workspace
    "Workspace activation": "การเปิดใช้งานพื้นที่ทำงาน",
    "Workspace has been successfully deleted": "ลบพื้นที่ทำงานสำเร็จแล้ว",

    # X
    "X Link": "ลิงก์ X",

    # Year
    "Year": "ปี",

    # You are ... / You have ...
    "You are about to delete this workflow": "คุณกำลังจะลบเวิร์กโฟลว์นี้",
    "You have unsaved changes": "คุณมีการเปลี่ยนแปลงที่ยังไม่ได้บันทึก",

    # Zone
    "Zone": "โซน",
}

def translate_text(msgid):
    """Complete translation function"""
    if not msgid or msgid == "":
        return None

    # Direct lookup
    if msgid in COMPLETE_TRANSLATIONS:
        return COMPLETE_TRANSLATIONS[msgid]

    # Pattern matching
    # Pattern: "Name \"{...}\" ..."
    if msgid.startswith('Name "') and '" ' in msgid:
        if "cannot be the same on both side of the relation" in msgid:
            return re.sub(r'Name "([^"]+)"', r'ชื่อ "\1"', msgid).replace(" cannot be the same on both side of the relation", " ไม่สามารถเหมือนกันทั้งสองด้านของความสัมพันธ์")
        elif "is not available" in msgid:
            if "as it is already used by another field" in msgid:
                return re.sub(r'Name "([^"]+)"', r'ชื่อ "\1"', msgid).replace(" is not available as it is already used by another field", " ไม่พร้อมใช้งานเนื่องจากถูกใช้โดยช่องอื่นแล้ว")
            else:
                return re.sub(r'Name "([^"]+)"', r'ชื่อ "\1"', msgid).replace(" is not available", " ไม่พร้อมใช้งาน")

    # Pattern: "Option label/value \"{...}\" is beneath 1 character"
    if "Option label" in msgid and "is beneath 1 character" in msgid:
        return re.sub(r'Option label "([^"]+)"', r'ป้ายกำกับตัวเลือก "\1"', msgid).replace(" is beneath 1 character", " มีขนาดต่ำกว่า 1 ตัวอักษร")
    if "Option value" in msgid and "is beneath 1 character" in msgid:
        return re.sub(r'Option value "([^"]+)"', r'ค่าตัวเลือก "\1"', msgid).replace(" is beneath 1 character", " มีขนาดต่ำกว่า 1 ตัวอักษร")

    # Pattern: "Provided phone number is invalid {number}"
    if msgid.startswith("Provided phone number is invalid {") and msgid.endswith("}"):
        return msgid.replace("Provided phone number is invalid ", "หมายเลขโทรศัพท์ที่ให้มาไม่ถูกต้อง ")

    # Pattern: "String \"{name}\" is not valid: ..."
    if msgid.startswith('String "') and '" is not valid:' in msgid:
        return re.sub(r'String "([^"]+)"', r'สตริง "\1"', msgid).replace(" is not valid: must start with lowercase letter and contain only alphanumeric letters", " ไม่ถูกต้อง: ต้องเริ่มต้นด้วยตัวอักษรพิมพ์เล็กและมีเฉพาะตัวอักษรและตัวเลข")

    # Pattern: "Target object metadata not found for {connectFieldName}"
    if msgid.startswith("Target object metadata not found for {") and msgid.endswith("}"):
        return msgid.replace("Target object metadata not found for ", "ไม่พบข้อมูลเมตาออบเจ็กต์เป้าหมายสำหรับ ")

    return None

def process_file():
    """Process the th-TH.po file completely"""
    file_path = r"D:\Project Dear\twenty\packages\twenty-server\src\engine\core-modules\i18n\locales\th-TH.po"

    print("Reading file...")
    with open(file_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    print(f"Total lines: {len(lines)}")

    translated_count = 0
    i = 0

    while i < len(lines):
        line = lines[i]

        if line.startswith('msgid "') and not line.startswith('msgid ""'):
            msgid_match = re.match(r'msgid "(.*)"', line)
            if msgid_match:
                msgid = msgid_match.group(1)

                j = i + 1
                while j < len(lines) and not lines[j].startswith('msgstr'):
                    j += 1

                if j < len(lines) and lines[j].strip() == 'msgstr ""':
                    translation = translate_text(msgid)

                    if translation:
                        lines[j] = f'msgstr "{translation}"\n'
                        translated_count += 1
                        if translated_count % 10 == 0:
                            print(f"Translated {translated_count} entries...")

                i = j + 1
            else:
                i += 1
        else:
            i += 1

    print("Writing back to file...")
    with open(file_path, 'w', encoding='utf-8') as f:
        f.writelines(lines)

    print(f"Translation complete! Translated {translated_count} entries")
    return translated_count

if __name__ == "__main__":
    count = process_file()
    print(f"\nTotal translations added in this round: {count}")
