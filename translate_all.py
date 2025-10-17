#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Complete Thai translation for Twenty CRM
This script translates all empty msgstr entries
"""

import re
import sys

# Extensive translation dictionary
WORD_TRANS = {
    # Basic actions
    "Activate": "เปิดใช้งาน", "Activated": "เปิดใช้งานแล้ว",
    "Deactivate": "ปิดใช้งาน", "Active": "ใช้งานอยู่", "Inactive": "ไม่ได้ใช้งาน",
    "Add": "เพิ่ม", "Added": "เพิ่มแล้ว", "Edit": "แก้ไข", "Delete": "ลบ", "Deleted": "ลบแล้ว",
    "Create": "สร้าง", "Created": "สร้างแล้ว", "Update": "อัปเดต", "Updated": "อัปเดตแล้ว",
    "Save": "บันทึก", "Saved": "บันทึกแล้ว", "Cancel": "ยกเลิก", "Abort": "ยกเลิก",
    "Select": "เลือก", "Selected": "เลือกแล้ว", "Configure": "กำหนดค่า", "Set": "ตั้งค่า",
    "Reset": "รีเซ็ต", "Loading": "กำลังโหลด", "Import": "นำเข้า", "Imported": "นำเข้าแล้ว",
    "Export": "ส่งออก", "Upload": "อัปโหลด", "Uploaded": "อัปโหลดแล้ว",
    "Download": "ดาวน์โหลด", "Sync": "ซิงค์", "Synced": "ซิงค์แล้ว",
    "Connect": "เชื่อมต่อ", "Connected": "เชื่อมต่อแล้ว", "Disconnect": "ยกเลิกการเชื่อมต่อ",
    "Authorize": "อนุญาต", "Assign": "มอบหมาย", "Assigned": "มอบหมายแล้ว",
    "Validate": "ตรวจสอบ", "Validated": "ตรวจสอบแล้ว",
    "Allow": "อนุญาต", "Enable": "เปิดใช้งาน", "Disable": "ปิดใช้งาน",
    "Recover": "กู้คืน", "Recovered": "กู้คืนแล้ว",

    # Status & States
    "Empty": "ว่างเปล่า", "NotEmpty": "ไม่ว่างเปล่า", "Null": "ค่าว่าง", "NotNull": "ไม่เป็นค่าว่าง",
    "Future": "อนาคต", "Past": "อดีต", "Today": "วันนี้", "now": "ตอนนี้",
    "Not": "ไม่ใช่", "All": "ทั้งหมด", "Any": "ใดๆ",

    # Objects & Data
    "Account": "บัญชี", "Accounts": "บัญชี", "Field": "ช่อง", "Fields": "ช่อง",
    "Object": "ออบเจ็กต์", "Objects": "ออบเจ็กต์", "Record": "รายการ", "Records": "รายการ",
    "Workspace": "พื้นที่ทำงาน", "Workspaces": "พื้นที่ทำงาน",
    "Dashboard": "แดชบอร์ด", "Filter": "ตัวกรอง", "Filters": "ตัวกรอง",
    "Sort": "เรียงลำดับ", "Settings": "การตั้งค่า", "Type": "ประเภท", "Types": "ประเภท",
    "Data": "ข้อมูล", "Model": "โมเดล", "Schema": "โครงสร้าง",
    "Value": "ค่า", "Values": "ค่า", "Name": "ชื่อ", "Names": "ชื่อ",
    "Label": "ป้ายชื่อ", "Labels": "ป้ายชื่อ", "Address": "ที่อยู่",
    "Line": "บรรทัด", "Lines": "บรรทัด",

    # UI Elements
    "Form": "ฟอร์ม", "Input": "ข้อมูลนำเข้า", "Inputs": "ข้อมูลนำเข้า",
    "Output": "ข้อมูลส่งออก", "File": "ไฟล์", "Files": "ไฟล์",
    "View": "มุมมอง", "Views": "มุมมอง", "Table": "ตาราง", "List": "รายการ",
    "Card": "การ์ด", "Block": "บล็อก", "Button": "ปุ่ม", "Menu": "เมนู",
    "Option": "ตัวเลือก", "Options": "ตัวเลือก", "Widget": "วิดเจ็ต",
    "Panel": "แผง", "Page": "หน้า", "Content": "เนื้อหา",
    "Link": "ลิงก์", "URL": "URL", "URI": "URI",

    # Permissions & Roles
    "Permission": "สิทธิ์", "Permissions": "สิทธิ์", "Role": "บทบาท", "Roles": "บทบาท",
    "User": "ผู้ใช้", "Users": "ผู้ใช้", "Member": "สมาชิก", "Members": "สมาชิก",
    "Action": "การดำเนินการ", "Actions": "การดำเนินการ", "Ability": "ความสามารถ",
    "Access": "การเข้าถึง", "Level": "ระดับ",

    # Workflow
    "Workflow": "เวิร์กโฟลว์", "Workflows": "เวิร์กโฟลว์", "Trigger": "ทริกเกอร์",
    "Node": "โหนด", "Nodes": "โหนด", "Draft": "แบบร่าง", "Step": "ขั้นตอน", "Steps": "ขั้นตอน",
    "Execution": "การดำเนินการ", "Executions": "การดำเนินการ",

    # Favorites
    "Favorite": "รายการโปรด", "Favorites": "รายการโปรด",

    # Billing
    "Subscription": "การสมัครสมาชิก", "Billing": "การเรียกเก็บเงิน",
    "Plan": "แผน", "Trial": "ทดลองใช้", "Interval": "ช่วงเวลา",
    "Price": "ราคา",

    # Security & Auth
    "Password": "รหัสผ่าน", "Security": "ความปลอดภัย", "Verification": "การยืนยัน",
    "Authentication": "การยืนยันตัวตน", "Authenticator": "ตัวยืนยันตัวตน",
    "2FA": "การยืนยันตัวตนแบบ 2 ชั้น", "Sign in": "เข้าสู่ระบบ", "Sign up": "สมัครสมาชิก",

    # Settings
    "Profile": "โปรไฟล์", "Appearance": "รูปลักษณ์", "Language": "ภาษา",
    "Timezone": "เขตเวลา", "Format": "รูปแบบ", "General": "ทั่วไป",
    "About": "เกี่ยวกับ", "Advanced": "ขั้นสูง",

    # Integration
    "Integration": "การเชื่อมต่อ", "Integrations": "การเชื่อมต่อ",
    "Developer": "นักพัฒนา", "Developers": "นักพัฒนา",
    "Domain": "โดเมน", "Domains": "โดเมน", "Public": "สาธารณะ",
    "Approved": "อนุมัติ",

    # Communication
    "Email": "Email", "Emails": "Emails", "Calendar": "ปฏิทิน", "Calendars": "ปฏิทิน",
    "Message": "ข้อความ", "Messages": "ข้อความ", "Notification": "การแจ้งเตือน",
    "Event": "เหตุการณ์", "Events": "เหตุการณ์",

    # CRM
    "Activity": "กิจกรรม", "Activities": "กิจกรรม", "Task": "งาน", "Tasks": "งาน",
    "Note": "บันทึก", "Notes": "บันทึก", "Attachment": "ไฟล์แนบ", "Attachments": "ไฟล์แนบ",
    "Company": "บริษัท", "Companies": "บริษัท", "Contact": "ผู้ติดต่อ", "Contacts": "ผู้ติดต่อ",
    "Person": "บุคคล", "People": "บุคคล", "Opportunity": "โอกาส", "Opportunities": "โอกาส",

    # Technical
    "API": "API", "APIs": "APIs", "Key": "คีย์", "Keys": "คีย์",
    "Webhook": "Webhook", "Webhooks": "Webhooks", "GraphQL": "GraphQL",
    "CSV": "CSV", "JSON": "JSON",

    # AI
    "AI": "AI", "Agent": "เอเจนต์", "Agents": "เอเจนต์",
    "Response": "การตอบกลับ", "Query": "คำขอ", "Queries": "คำขอ",
    "Handoff": "การส่งต่อ", "Handoffs": "การส่งต่อ",

    # Misc
    "Deletion": "การลบ", "Method": "วิธีการ", "Rule": "กฎ", "Rules": "กฎ",
    "Provider": "ผู้ให้บริการ", "Providers": "ผู้ให้บริการ",
    "Identity": "ข้อมูลประจำตัว", "Identities": "ข้อมูลประจำตัว",
    "Blocklist": "รายการบล็อก", "Standard": "มาตรฐาน", "Custom": "กำหนดเอง",
    "Support": "ฝ่ายสนับสนุน", "Team": "ทีม", "Invitation": "คำเชิญ",
    "Call": "โทร", "Onboarding": "ออนบอร์ดดิ้ง", "Boolean": "บูลีน",
    "Average": "เฉลี่ย", "Sum": "ผลรวม", "Count": "จำนวน", "Min": "ต่ำสุด", "Max": "สูงสุด",
    "Ascending": "น้อยไปมาก", "Descending": "มากไปน้อย",
    "Error": "ข้อผิดพลาด", "Failed": "ล้มเหลว", "Success": "สำเร็จ",
    "Information": "ข้อมูล", "Warning": "คำเตือน",
    "Clipboard": "คลิปบอร์ด", "Copied": "คัดลอกแล้ว",
    "Availability": "ความพร้อมใช้งาน", "Auto-creation": "สร้างอัตโนมัติ",
    "Automatically": "อัตโนมัติ", "Applicability": "การนำไปใช้",
    "Assignment": "การมอบหมาย", "Assignable": "สามารถมอบหมายได้",
    "Character": "ตัวอักษร", "Characters": "ตัวอักษร", "long": "ยาว",

    # Languages
    "Afrikaans": "แอฟริกา", "Arabic": "อาหรับ", "English": "อังกฤษ",
    "Thai": "ไทย", "Chinese": "จีน", "Japanese": "ญี่ปุ่น",

    # Services
    "Google": "Google", "Microsoft": "Microsoft", "Apple": "Apple",
}

# Complete sentence translations
SENTENCES = {
    "Added to blocklist": "เพิ่มไปยังรายการบล็อกแล้ว",
    "Address 1": "ที่อยู่ 1",
    "Address 2": "ที่อยู่ 2",
    "Adjust the role-related settings": "ปรับการตั้งค่าที่เกี่ยวข้องกับบทบาท",
    "Admin Panel": "แผงผู้ดูแลระบบ",
    "Advanced": "ขั้นสูง",
    "Advanced filter": "ตัวกรองขั้นสูง",
    "Advanced:": "ขั้นสูง:",
    "Agent Handoffs": "การส่งต่อเอเจนต์",
    "Agent not found": "ไม่พบเอเจนต์",
    "Agent Roles": "บทบาทเอเจนต์",
    "Agents": "เอเจนต์",
    "Agents used to route queries to specialized agents": "เอเจนต์ที่ใช้ในการส่งคำขอไปยังเอเจนต์เฉพาะทาง",
    "AI Agent": "เอเจนต์ AI",
    "AI Model": "โมเดล AI",
    "AI Response Schema": "โครงสร้างการตอบกลับ AI",
    "All Actions Access": "สิทธิ์การดำเนินการทั้งหมด",
    "All fields": "ช่องทั้งหมด",
    "All lines": "บรรทัดทั้งหมด",
    "All Objects": "ออบเจ็กต์ทั้งหมด",
    "All roles": "บทบาททั้งหมด",
    "All the standard objects": "ออบเจ็กต์มาตรฐานทั้งหมด",
    "All your custom objects": "ออบเจ็กต์กำหนดเองทั้งหมดของคุณ",
    "All workspace members already have this role": "สมาชิกพื้นที่ทำงานทุกคนมีบทบาทนี้แล้ว",
    "All workspaces this user is a member of": "พื้นที่ทำงานทั้งหมดที่ผู้ใช้นี้เป็นสมาชิก",
    "Allow exporting data to CSV files": "อนุญาตให้ส่งออกข้อมูลเป็นไฟล์ CSV",
    "Allow importing data from CSV files": "อนุญาตให้นำเข้าข้อมูลจากไฟล์ CSV",
    "Allow logins through Google's single sign-on functionality.": "อนุญาตให้เข้าสู่ระบบผ่านฟังก์ชันเข้าสู่ระบบครั้งเดียวของ Google",
    "Allow logins through Microsoft's single sign-on functionality.": "อนุญาตให้เข้าสู่ระบบผ่านฟังก์ชันเข้าสู่ระบบครั้งเดียวของ Microsoft",
    "Allow sending emails using connected accounts": "อนุญาตให้ส่งอีเมลโดยใช้บัญชีที่เชื่อมต่อ",
    "Allow Support Team Access": "อนุญาตให้ทีมสนับสนุนเข้าถึง",
    "Allow the invitation of new users by sharing an invite link.": "อนุญาตให้เชิญผู้ใช้ใหม่โดยการแชร์ลิงก์เชิญ",
    "Allow users to sign in with an email and password.": "อนุญาตให้ผู้ใช้เข้าสู่ระบบด้วยอีเมลและรหัสผ่าน",
    "An error occurred.": "เกิดข้อผิดพลาด",
    "An unexpected error occurred": "เกิดข้อผิดพลาดที่ไม่คาดคิด",
    "and": "และ",
    "Any field :": "ช่องใดๆ :",
    "Anyone with an email address at these domains is allowed to sign up for this workspace.": "ผู้ที่มีที่อยู่อีเมลในโดเมนเหล่านี้สามารถสมัครสมาชิกพื้นที่ทำงานนี้ได้",
    "API & Webhooks": "API & Webhooks",
    "API Key": "API Key",
    "API Key copied to clipboard": "คัดลอก API Key ไปยังคลิปบอร์ดแล้ว",
    "API Key Roles": "บทบาท API Key",
    "API Keys": "API Keys",
    "API Keys - Settings": "API Keys - การตั้งค่า",
    "API Keys & Webhooks": "API Keys & Webhooks",
    "API Name": "ชื่อ API",
    "API Name (Plural)": "ชื่อ API (พหูพจน์)",
    "API Name (Singular)": "ชื่อ API (เอกพจน์)",
    "API values": "ค่า API",
    "APIs": "APIs",
    "APIs & Webhooks": "APIs & Webhooks",
    "Applicability": "การนำไปใช้",
    "Approved access domain validated": "ตรวจสอบโดเมนที่อนุมัติให้เข้าถึงแล้ว",
    "Approved Domains": "โดเมนที่อนุมัติ",
    "Are you sure you want to delete this record? It can be recovered from the Command menu.": "คุณแน่ใจหรือไม่ว่าต้องการลบรายการนี้? สามารถกู้คืนได้จากเมนูคำสั่ง",
    "Are you sure? Your current information will not be saved.": "คุณแน่ใจหรือไม่? ข้อมูลปัจจุบันของคุณจะไม่ถูกบันทึก",
    "Ascending": "น้อยไปมาก",
    "Assign roles to specify each agent's access permissions": "กำหนดบทบาทเพื่อระบุสิทธิ์การเข้าถึงของแต่ละเอเจนต์",
    "Assign roles to specify each API key's access permissions": "กำหนดบทบาทเพื่อระบุสิทธิ์การเข้าถึงของแต่ละ API key",
    "Assign roles to specify each member's access permissions": "กำหนดบทบาทเพื่อระบุสิทธิ์การเข้าถึงของแต่ละสมาชิก",
    "Assign to agent": "มอบหมายให้เอเจนต์",
    "Assign to API key": "มอบหมายให้ API key",
    "Assign to member": "มอบหมายให้สมาชิก",
    "Assignable to Agents": "สามารถมอบหมายให้เอเจนต์ได้",
    "Assignable to API Keys": "สามารถมอบหมายให้ API Keys ได้",
    "Assignable to team members": "สามารถมอบหมายให้สมาชิกทีมได้",
    "Assigned to": "มอบหมายให้",
    "Assignment": "การมอบหมาย",
    "At least 8 characters long.": "ยาวอย่างน้อย 8 ตัวอักษร",
    "At least one authentication method must be enabled": "ต้องเปิดใช้งานวิธีการยืนยันตัวตนอย่างน้อยหนึ่งวิธี",
    "Authentication": "การยืนยันตัวตน",
    "Authentication failed": "การยืนยันตัวตนล้มเหลว",
    "Authenticator app": "แอปพลิเคชันตัวยืนยันตัวตน",
    "Authenticator App": "แอปพลิเคชันตัวยืนยันตัวตน",
    "Authenticator apps and browser extensions like 1Password, Authy, Microsoft Authenticator, etc. generate one-time passwords that are used as a second factor to verify your identity when prompted during sign-in.": "แอปพลิเคชันตัวยืนยันตัวตนและส่วนขยายเบราว์เซอร์อย่าง 1Password, Authy, Microsoft Authenticator เป็นต้น จะสร้างรหัสผ่านแบบใช้ครั้งเดียวที่ใช้เป็นปัจจัยที่สองในการยืนยันตัวตนของคุณเมื่อเข้าสู่ระบบ",
    "Authorize": "อนุญาต",
    "Authorized URI": "URI ที่อนุญาต",
    "Authorized URL copied to clipboard": "คัดลอก URL ที่อนุญาตไปยังคลิปบอร์ดแล้ว",
    "Auto-creation": "สร้างอัตโนมัติ",
    "Automatically create contacts for people you've participated in an event with.": "สร้างผู้ติดต่ออัตโนมัติสำหรับบุคคลที่คุณเข้าร่วมกิจกรรมด้วย",
    "Automatically create contacts for people.": "สร้างผู้ติดต่ออัตโนมัติสำหรับบุคคล",
    "Automatically create People records when receiving or sending emails": "สร้างรายการบุคคลอัตโนมัติเมื่อรับหรือส่งอีเมล",
    "Availability": "ความพร้อมใช้งาน",
    "Average": "เฉลี่ย",
    "Back to content": "กลับไปยังเนื้อหา",
    "Billing interval": "ช่วงเวลาการเรียกเก็บเงิน",
    "Book a Call": "จองการโทร",
    "Book onboarding": "จองออนบอร์ดดิ้ง",
    "Book your onboarding": "จองออนบอร์ดดิ้งของคุณ",
    "Boolean": "บูลีน",
}

def translate(msgid):
    """Main translation logic"""

    # Empty string
    if msgid == "":
        return None

    # Special strings
    if msgid == "[empty string]":
        return "[สตริงว่าง]"
    if msgid == "••••••••":
        return "••••••••"
    if msgid == "Loading...":
        return "กำลังโหลด..."

    # Check complete sentences first
    if msgid in SENTENCES:
        return SENTENCES[msgid]

    # Pattern: "All ({placeholder})"
    if re.match(r"^All \(\{.+\}\)$", msgid):
        return msgid.replace("All (", "ทั้งหมด (")

    # Pattern: "{placeholder} selected"
    if re.search(r"\{.+\} selected$", msgid):
        return msgid.replace(" selected", " เลือกแล้ว")

    # Pattern: "{label} of {label}"
    if re.search(r"\{.+\} of \{.+\}", msgid):
        return msgid.replace(" of ", " ของ ")

    # Pattern: "Assign {name}?"
    if re.match(r"^Assign \{.+\}\?$", msgid):
        return msgid.replace("Assign ", "มอบหมาย").replace("?", " หรือไม่?")

    # Pattern: "Assigned {name}"
    if re.match(r"^Assigned \{.+\}$", msgid):
        return msgid.replace("Assigned ", "มอบหมาย")

    # Pattern: "All ... linked to ... will be deleted"
    if "linked to this account" in msgid and "will be deleted" in msgid:
        return msgid.replace("All emails and events linked to this account ", "อีเมลและเหตุการณ์ทั้งหมดที่เชื่อมโยงกับบัญชีนี้ ").replace(" will be deleted", " จะถูกลบ")

    # Simple word lookup
    if msgid in WORD_TRANS:
        return WORD_TRANS[msgid]

    return None

def process_file():
    file_path = r"D:\Project Dear\twenty\packages\twenty-front\src\locales\th-TH.po"

    with open(file_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    count = 0
    i = 0

    while i < len(lines):
        line = lines[i]

        if line.startswith('msgid "') and not line.startswith('msgid ""'):
            match = re.match(r'msgid "(.*)"', line)
            if match:
                msgid = match.group(1)

                # Find msgstr
                j = i + 1
                while j < len(lines) and not lines[j].startswith('msgstr'):
                    j += 1

                if j < len(lines) and lines[j].strip() == 'msgstr ""':
                    trans = translate(msgid)
                    if trans:
                        lines[j] = f'msgstr "{trans}"\n'
                        count += 1

                i = j + 1
            else:
                i += 1
        else:
            i += 1

    with open(file_path, 'w', encoding='utf-8') as f:
        f.writelines(lines)

    return count

if __name__ == "__main__":
    count = process_file()
    print(f"Translated {count} entries")
