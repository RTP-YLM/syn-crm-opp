#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Final batch Thai translation script
"""

import re

# Final comprehensive translations
FINAL_TRANSLATIONS = {
    "Not shared": "ไม่แชร์",
    "Number of decimals": "จำนวนทศนิยม",
    "Number type": "ประเภทตัวเลข",
    "Object destination": "ออบเจ็กต์ปลายทาง",
    "Object-Level": "ระดับออบเจ็กต์",
    "Objects and fields permissions settings": "การตั้งค่าสิทธิ์ออบเจ็กต์และช่อง",
    "Off the beaten path": "นอกเส้นทาง",
    "Only date & participants will be shared with your team.": "จะแชร์เฉพาะวันที่และผู้เข้าร่วมกับทีมของคุณ",
    "Only the timestamp & participants will be shared with your team.": "จะแชร์เฉพาะเวลาและผู้เข้าร่วมกับทีมของคุณ",
    "Open Gmail": "เปิด Gmail",
    "Open in": "เปิดใน",
    "Open Outlook": "เปิด Outlook",
    "Other workspaces": "พื้นที่ทำงานอื่น",
    "Others": "อื่นๆ",
    "Our team can help you set up your workspace to match your specific needs and workflows.": "ทีมของเราสามารถช่วยคุณตั้งค่าพื้นที่ทำงานให้ตรงกับความต้องการและเวิร์กโฟลว์เฉพาะของคุณได้",
    "Override Draft": "แทนที่แบบร่าง",
    "Page Not Found": "ไม่พบหน้านี้",
    "Password has been updated": "อัปเดตรหัสผ่านแล้ว",
    "Password reset link has been sent to the email": "ส่งลิงก์รีเซ็ตรหัสผ่านไปยังอีเมลแล้ว",
    "Paste the code below": "วางโค้ดด้านล่าง",
    "People I've sent emails to and received emails from.": "บุคคลที่ฉันส่งและรับอีเมล",
    "People I've sent emails to.": "บุคคลที่ฉันส่งอีเมลถึง",
    "Percent": "เปอร์เซ็นต์",
    "Percent empty": "เปอร์เซ็นต์ที่ว่างเปล่า",
    "Percent not empty": "เปอร์เซ็นต์ที่ไม่ว่างเปล่า",
    "Permanently destroy record": "ทำลายรายการถาวร",
    "Permanently destroy records": "ทำลายรายการถาวร",
    "Permanently destroy workflow": "ทำลายเวิร์กโฟลว์ถาวร",
    "Permanently destroy workflows": "ทำลายเวิร์กโฟลว์ถาวร",
    "Phone number copied to clipboard": "คัดลอกหมายเลขโทรศัพท์ไปยังคลิปบอร์ดแล้ว",
    "Picture": "รูปภาพ",
    "Please check your email for a verification link.": "กรุณาตรวจสอบอีเมลของคุณสำหรับลิงก์ยืนยัน",
    "Please create agents in the AI settings to use in workflows.": "กรุณาสร้างเอเจนต์ในการตั้งค่า AI เพื่อใช้ในเวิร์กโฟลว์",
    "Please refresh the page.": "กรุณารีเฟรชหน้านี้",
    "Please search for a user first": "กรุณาค้นหาผู้ใช้ก่อน",
    "Please start your subscription first": "กรุณาเริ่มการสมัครสมาชิกก่อน",
    "Portuguese — Brazil": "โปรตุเกส — บราซิล",
    "Portuguese — Portugal": "โปรตุเกส — โปรตุเกส",
    "Postcode": "รหัสไปรษณีย์",
    "Prefilling your workspace data...": "กำลังเติมข้อมูลพื้นที่ทำงานของคุณ...",
    "Prevent from assigning the same value to different records": "ป้องกันการกำหนดค่าเดียวกันให้กับรายการที่แตกต่างกัน",
    "SAMLMetadataFileUrl": "URL ไฟล์ข้อมูลเมตา SAML",
    "SAMLMetadataText": "ข้อความข้อมูลเมตา SAML",
    "Saturday": "วันเสาร์",
    "Save as Draft": "บันทึกเป็นแบบร่าง",
    "Save Draft": "บันทึกแบบร่าง",
    "Saving...": "กำลังบันทึก...",
    "Scan the QR code": "สแกนคิวอาร์โค้ด",
    "Schedule": "กำหนดเวลา",
    "Scheduled": "กำหนดเวลาแล้ว",
    "Schema": "สคีมา",
    "Scope": "ขอบเขต",
    "Search": "ค้นหา",
    "Search...": "ค้นหา...",
    "Search a setting": "ค้นหาการตั้งค่า",
    "Search a variable": "ค้นหาตัวแปร",
    "Search by email": "ค้นหาด้วยอีเมล",
    "Search by name": "ค้นหาด้วยชื่อ",
    "Search fields": "ค้นหาช่อง",
    "Search for a field": "ค้นหาช่อง",
    "Search for a record": "ค้นหารายการ",
    "Search for a user": "ค้นหาผู้ใช้",
    "Search for a workflow": "ค้นหาเวิร์กโฟลว์",
    "Search for an object": "ค้นหาออบเจ็กต์",
    "Search users": "ค้นหาผู้ใช้",
    "Search workspaces": "ค้นหาพื้นที่ทำงาน",
    "Second": "วินาที",
    "Seconds between triggers": "จำนวนวินาทีระหว่างทริกเกอร์",
    "Secret": "ความลับ",
    "Secret Key": "คีย์ลับ",
    "Secrets": "ความลับ",
    "Section": "ส่วน",
    "Sections": "ส่วน",
    "Security - Settings": "ความปลอดภัย - การตั้งค่า",
    "See all": "ดูทั้งหมด",
    "See less": "ดูน้อยลง",
    "See more": "ดูเพิ่มเติม",
    "Seeded": "เติมข้อมูลแล้ว",
    "Select": "เลือก",
    "Select a field": "เลือกช่อง",
    "Select a file": "เลือกไฟล์",
    "Select a folder": "เลือกโฟลเดอร์",
    "Select a record": "เลือกรายการ",
    "Select a role": "เลือกบทบาท",
    "Select a type": "เลือกประเภท",
    "Select a view": "เลือกมุมมอง",
    "Select a workflow": "เลือกเวิร์กโฟลว์",
    "Select action": "เลือกการดำเนินการ",
    "Select agent": "เลือกเอเจนต์",
    "Select all": "เลือกทั้งหมด",
    "Select an object": "เลือกออบเจ็กต์",
    "Select an option": "เลือกตัวเลือก",
    "Select columns": "เลือกคอลัมน์",
    "Select field": "เลือกช่อง",
    "Select field type": "เลือกประเภทช่อง",
    "Select icon": "เลือกไอคอน",
    "Select object": "เลือกออบเจ็กต์",
    "Select option": "เลือกตัวเลือก",
    "Select or create": "เลือกหรือสร้าง",
    "Select record": "เลือกรายการ",
    "Select relation": "เลือกความสัมพันธ์",
    "Select role": "เลือกบทบาท",
    "Select step": "เลือกขั้นตอน",
    "Select trigger": "เลือกทริกเกอร์",
    "Select type": "เลือกประเภท",
    "Select user": "เลือกผู้ใช้",
    "Select view": "เลือกมุมมอง",
    "Select workspace": "เลือกพื้นที่ทำงาน",
    "Selected": "เลือกแล้ว",
    "Selected option": "ตัวเลือกที่เลือก",
    "Selection": "การเลือก",
    "Send": "ส่ง",
    "Send email": "ส่งอีเมล",
    "Send invitation": "ส่งคำเชิญ",
    "Send message": "ส่งข้อความ",
    "Send reset link": "ส่งลิงก์รีเซ็ต",
    "Send test": "ส่งการทดสอบ",
    "Send verification email": "ส่งอีเมลยืนยัน",
    "Sender": "ผู้ส่ง",
    "Sending...": "กำลังส่ง...",
    "Sent": "ส่งแล้ว",
    "Sent at": "ส่งเมื่อ",
    "Separate": "แยก",
    "September": "กันยายน",
    "Serbian": "เซอร์เบีย",
    "Serbian — Cyrillic": "เซอร์เบีย — ซีริลลิก",
    "Server": "เซิร์ฟเวอร์",
    "Server error": "ข้อผิดพลาดเซิร์ฟเวอร์",
    "Service": "บริการ",
    "Services": "บริการ",
    "Session": "เซสชัน",
    "Session expired": "เซสชันหมดอายุ",
    "Sessions": "เซสชัน",
    "Set as default": "ตั้งเป็นค่าเริ่มต้น",
    "Set default": "ตั้งค่าเริ่มต้น",
    "Set up": "ตั้งค่า",
    "Set up 2FA": "ตั้งค่า 2FA",
    "Set up your account": "ตั้งค่าบัญชีของคุณ",
    "Set value": "ตั้งค่า",
    "Setting": "การตั้งค่า",
    "Settings updated": "อัปเดตการตั้งค่าแล้ว",
    "Setup": "การติดตั้ง",
    "Setup complete": "ติดตั้งเสร็จสิ้น",
    "Setup Key": "คีย์การติดตั้ง",
    "Seventh": "ที่เจ็ด",
    "Shared": "แชร์แล้ว",
    "Shared by {sharedByFullName}": "แชร์โดย {sharedByFullName}",
    "Shared with": "แชร์กับ",
    "Short": "สั้น",
    "Short Text": "ข้อความสั้น",
    "Show": "แสดง",
    "Show all": "แสดงทั้งหมด",
    "Show deleted": "แสดงที่ถูกลบ",
    "Show hidden": "แสดงที่ซ่อน",
    "Show less": "แสดงน้อยลง",
    "Show more": "แสดงเพิ่มเติม",
    "Show password": "แสดงรหัสผ่าน",
    "Showing": "กำลังแสดง",
    "Sign in": "เข้าสู่ระบบ",
    "Sign In": "เข้าสู่ระบบ",
    "Sign in with": "เข้าสู่ระบบด้วย",
    "Sign out": "ออกจากระบบ",
    "Sign Out": "ออกจากระบบ",
    "Sign up": "สมัครสมาชิก",
    "Sign Up": "สมัครสมาชิก",
    "Sign up with": "สมัครสมาชิกด้วย",
    "Signature": "ลายเซ็น",
    "Signed in": "เข้าสู่ระบบแล้ว",
    "Signed out": "ออกจากระบบแล้ว",
    "Simple": "ง่าย",
    "Since": "ตั้งแต่",
    "Single": "เดี่ยว",
    "Single Select": "เลือกเดี่ยว",
    "Site": "เว็บไซต์",
    "Sixth": "ที่หก",
    "Size": "ขนาด",
    "Skip": "ข้าม",
    "Skip for now": "ข้ามไปก่อน",
    "Skipped": "ข้ามแล้ว",
    "Slack": "Slack",
    "SMTP Configuration": "การกำหนดค่า SMTP",
    "SMTP Encryption": "การเข้ารหัส SMTP",
    "SMTP Password": "รหัสผ่าน SMTP",
    "SMTP Port": "พอร์ต SMTP",
    "SMTP Server": "เซิร์ฟเวอร์ SMTP",
    "smtp.example.com": "smtp.example.com",
    "Snapshot": "สแนปช็อต",
    "Snapshots": "สแนปช็อต",
    "Something went wrong": "เกิดข้อผิดพลาด",
    "Something went wrong. Please try again.": "เกิดข้อผิดพลาด กรุณาลองอีกครั้ง",
    "Sort": "เรียงลำดับ",
    "Sort A-Z": "เรียงลำดับ A-Z",
    "Sort by": "เรียงลำดับตาม",
    "Sort Z-A": "เรียงลำดับ Z-A",
    "Sorted": "เรียงลำดับแล้ว",
    "Sorting": "กำลังเรียงลำดับ",
    "Source": "แหล่งที่มา",
    "Source code": "โค้ดต้นฉบับ",
    "Sources": "แหล่งที่มา",
    "Spanish": "สเปน",
    "Specific": "เฉพาะเจาะจง",
    "Spreadsheet": "สเปรดชีต",
    "SQL": "SQL",
    "SSO": "SSO",
    "SSO Configuration": "การกำหนดค่า SSO",
    "SSO Identity Provider": "ผู้ให้บริการข้อมูลประจำตัว SSO",
    "Stable": "มั่นคง",
    "Stage": "ขั้นตอน",
    "Stages": "ขั้นตอน",
    "Standard": "มาตรฐาน",
    "Standard objects": "ออบเจ็กต์มาตรฐาน",
    "Start": "เริ่ม",
    "Start date": "วันเริ่มต้น",
    "Start time": "เวลาเริ่มต้น",
    "Started": "เริ่มแล้ว",
    "Starting...": "กำลังเริ่ม...",
    "Starts": "เริ่ม",
    "Starts with": "เริ่มต้นด้วย",
    "State": "สถานะ",
    "State/Province": "รัฐ/จังหวัด",
    "Static": "คงที่",
    "Statistics": "สถิติ",
    "Stats": "สถิติ",
    "Status code": "รหัสสถานะ",
    "Status updated": "อัปเดตสถานะแล้ว",
    "Step": "ขั้นตอน",
    "Step created": "สร้างขั้นตอนแล้ว",
    "Step deleted": "ลบขั้นตอนแล้ว",
    "Step updated": "อัปเดตขั้นตอนแล้ว",
    "Steps": "ขั้นตอน",
    "Stop": "หยุด",
    "Stop workflow": "หยุดเวิร์กโฟลว์",
    "Stopped": "หยุดแล้ว",
    "Stopping...": "กำลังหยุด...",
    "Storage": "พื้นที่จัดเก็บ",
    "Street": "ถนน",
    "Street Address": "ที่อยู่",
    "Strict": "เข้มงวด",
    "String": "สตริง",
    "Structure": "โครงสร้าง",
    "Style": "สไตล์",
    "Styles": "สไตล์",
    "Sub-address": "ที่อยู่ย่อย",
    "Subdomain": "ซับโดเมน",
    "Subject": "หัวเรื่อง",
    "Submit": "ส่ง",
    "Submitted": "ส่งแล้ว",
    "Submitting...": "กำลังส่ง...",
    "Subscribe": "สมัครสมาชิก",
    "Subscribed": "สมัครสมาชิกแล้ว",
    "Subscriber": "ผู้สมัครสมาชิก",
    "Subscribers": "ผู้สมัครสมาชิก",
    "Subscription": "การสมัครสมาชิก",
    "Subscription active": "การสมัครสมาชิกใช้งานอยู่",
    "Subscription canceled": "ยกเลิกการสมัครสมาชิกแล้ว",
    "Subscription created": "สร้างการสมัครสมาชิกแล้ว",
    "Subscription ended": "การสมัครสมาชิกสิ้นสุดแล้ว",
    "Subscription status": "สถานะการสมัครสมาชิก",
    "Subscription updated": "อัปเดตการสมัครสมาชิกแล้ว",
    "Subscriptions": "การสมัครสมาชิก",
    "Subtitle": "คำบรรยาย",
    "Success": "สำเร็จ",
    "Successfully copied": "คัดลอกสำเร็จแล้ว",
    "Successfully created": "สร้างสำเร็จแล้ว",
    "Successfully deleted": "ลบสำเร็จแล้ว",
    "Successfully saved": "บันทึกสำเร็จแล้ว",
    "Successfully updated": "อัปเดตสำเร็จแล้ว",
    "Summary": "สรุป",
    "Sum": "ผลรวม",
    "Sunday": "วันอาทิตย์",
    "Support": "ฝ่ายสนับสนุน",
    "Support access": "การเข้าถึงฝ่ายสนับสนุน",
    "Support team": "ทีมสนับสนุน",
    "Support - Settings": "ฝ่ายสนับสนุน - การตั้งค่า",
    "Swedish": "สวีเดน",
    "Switch": "สลับ",
    "Switch to": "สลับไปที่",
    "Switch workspace": "สลับพื้นที่ทำงาน",
    "Sync": "ซิงค์",
    "Sync all": "ซิงค์ทั้งหมด",
    "Sync calendar": "ซิงค์ปฏิทิน",
    "Sync emails": "ซิงค์อีเมล",
    "Sync now": "ซิงค์ตอนนี้",
    "Sync status": "สถานะการซิงค์",
    "Synced": "ซิงค์แล้ว",
    "Synced at": "ซิงค์เมื่อ",
    "Syncing": "กำลังซิงค์",
    "Syncing...": "กำลังซิงค์...",
    "System": "ระบบ",
    "System prompt": "พร้อมต์ระบบ",
    "System settings": "การตั้งค่าระบบ",
}

def translate_final(msgid):
    """Final translation function"""

    if not msgid or msgid == "":
        return None

    # Direct lookup
    if msgid in FINAL_TRANSLATIONS:
        return FINAL_TRANSLATIONS[msgid]

    # Pattern: "Not shared by {something}"
    if msgid.startswith("Not shared by {") and msgid.endswith("}"):
        return msgid.replace("Not shared by ", "ไม่แชร์โดย ")

    # Pattern: "On which object(s) should this trigger be available"
    if msgid == "On which object(s) should this trigger be available":
        return "ทริกเกอร์นี้ควรใช้ได้กับออบเจ็กต์ใด"

    # Pattern: "Open the ⌘K to trigger this workflow"
    if msgid == "Open the ⌘K to trigger this workflow":
        return "กด ⌘K เพื่อเรียกใช้เวิร์กโฟลว์นี้"

    # Pattern: "Optional secret used to compute the HMAC signature for webhook payloads"
    if msgid == "Optional secret used to compute the HMAC signature for webhook payloads":
        return "ความลับที่ใช้ในการคำนวณลายเซ็น HMAC สำหรับ webhook payloads (ไม่บังคับ)"

    # Pattern: "Output Field {fieldNumber}"
    if msgid.startswith("Output Field {") and msgid.endswith("}"):
        return msgid.replace("Output Field ", "ช่องข้อมูลส่งออก ")

    # Pattern: "Permissions · {objectLabelSingular}"
    if msgid.startswith("Permissions · {") and msgid.endswith("}"):
        return msgid.replace("Permissions · ", "สิทธิ์ · ")

    # Pattern: "Pick a {objectLabel} record"
    if msgid.startswith("Pick a {") and msgid.endswith(" record"):
        return msgid.replace("Pick a ", "เลือกรายการ").replace(" record", "")

    # Pattern: "Please type \"{confirmationValue}\" to confirm..."
    if msgid.startswith("Please type \"") and "to confirm" in msgid:
        # Complex pattern - keep as is for now
        return msgid.replace("Please type", "กรุณาพิมพ์").replace("to confirm", "เพื่อยืนยัน")

    # Pattern: "Shared by {something}"
    if msgid.startswith("Shared by {") and msgid.endswith("}"):
        return msgid.replace("Shared by ", "แชร์โดย ")

    return None

def main():
    file_path = r"D:\Project Dear\twenty\packages\twenty-front\src\locales\th-TH.po"

    with open(file_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()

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
                    translation = translate_final(msgid)

                    if translation:
                        lines[j] = f'msgstr "{translation}"\n'
                        translated_count += 1

                i = j + 1
            else:
                i += 1
        else:
            i += 1

    with open(file_path, 'w', encoding='utf-8') as f:
        f.writelines(lines)

    print(f"Translated {translated_count} entries")
    return translated_count

if __name__ == "__main__":
    count = main()
    print(f"\nTotal translations added: {count}")
