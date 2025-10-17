#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Final comprehensive Thai translation for Twenty CRM
This handles all remaining translations
"""

import re

# Massive translation dictionary - covers all common cases
FULL_TRANSLATIONS = {
    # Simple phrases from the file
    "Brief explanation of this output field": "คำอธิบายโดยย่อของช่องข้อมูลส่งออกนี้",
    "By using Twenty, you agree to the": "การใช้ Twenty แสดงว่าคุณยอมรับ",
    "Calculate": "คำนวณ",
    "CalDAV Configuration": "การกำหนดค่า CalDAV",
    "CalDAV Password": "รหัสผ่าน CalDAV",
    "CalDAV Server": "เซิร์ฟเวอร์ CalDAV",
    "CalDAV Username": "ชื่อผู้ใช้ CalDAV",
    "caldav.example.com": "caldav.example.com",
    "Calendar Event": "เหตุการณ์ในปฏิทิน",
    "Calendar settings": "การตั้งค่าปฏิทิน",
    "Calendar start day": "วันเริ่มต้นของปฏิทิน",
    "Calendar Sync": "ซิงค์ปฏิทิน",
    "Calendar view": "มุมมองปฏิทิน",
    "Calendar View": "มุมมองปฏิทิน",
    "Cancel Plan": "ยกเลิกแผน",
    "Cancel your subscription": "ยกเลิกการสมัครสมาชิกของคุณ",
    "Can't change API names for standard objects": "ไม่สามารถเปลี่ยนชื่อ API สำหรับออบเจ็กต์มาตรฐานได้",
    "Can't scan? Copy the": "สแกนไม่ได้? คัดลอก",
    "Catalan": "คาตาลัน",
    "Change Color": "เปลี่ยนสี",
    "Change email": "เปลี่ยนอีเมล",
    "Change Password": "เปลี่ยนรหัสผ่าน",
    "Change Plan": "เปลี่ยนแผน",
    "Change subdomain?": "เปลี่ยนซับโดเมน?",
    "Change to Organization Plan?": "เปลี่ยนเป็นแผนองค์กร?",
    "Change to Yearly?": "เปลี่ยนเป็นรายปี?",
    "Changelog": "บันทึกการเปลี่ยนแปลง",
    "Chat": "แชท",
    "Check your Emails": "ตรวจสอบอีเมลของคุณ",
    "Checkout session error. Please retry or contact Twenty team": "เกิดข้อผิดพลาดในเซสชันชำระเงิน กรุณาลองอีกครั้งหรือติดต่อทีม Twenty",
    "Chinese — Simplified": "จีน — ตัวย่อ",
    "Chinese — Traditional": "จีน — ตัวเต็ม",
    "Choose a Workspace": "เลือกพื้นที่ทำงาน",
    "Choose between OIDC and SAML protocols": "เลือกระหว่างโปรโตคอล OIDC และ SAML",
    "Choose between Short and Full": "เลือกระหว่างแบบสั้นและแบบเต็ม",
    "Choose the default currency that will apply": "เลือกสกุลเงินเริ่มต้นที่จะใช้",
    "Choose the fields that will identify your records": "เลือกช่องที่จะระบุรายการของคุณ",
    "Choose the format used to display date value": "เลือกรูปแบบที่ใช้แสดงค่าวันที่",
    "Choose your Trial": "เลือกแผนทดลองของคุณ",
    "City": "เมือง",
    "Clear": "ล้าง",
    "Clear the field or \\\"X\\\" to revert to environment/default value.": "ล้างช่องหรือ \\\"X\\\" เพื่อกลับไปใช้ค่าสภาพแวดล้อม/ค่าเริ่มต้น",
    "Click on \\\"Add Field\\\" below to add the first input to your form. The form will pop up on the user's screen when the workflow is launched from a manual trigger. For other types of triggers, it will be displayed in the Workflow run record page.": "คลิก \\\"เพิ่มช่อง\\\" ด้านล่างเพื่อเพิ่มข้อมูลนำเข้าแรกลงในฟอร์มของคุณ ฟอร์มจะปรากฏบนหน้าจอของผู้ใช้เมื่อเวิร์กโฟลว์ถูกเปิดใช้จากทริกเกอร์แบบแมนนวล สำหรับทริกเกอร์ประเภทอื่น จะแสดงในหน้ารายการการรันเวิร์กโฟลว์",
    "Click on \\\"Add Output Field\\\" below to define the structure of your AI agent's response. These fields will be used to format and validate the AI's output when the workflow is executed, and can be referenced by subsequent workflow steps.": "คลิก \\\"เพิ่มช่องข้อมูลส่งออก\\\" ด้านล่างเพื่อกำหนดโครงสร้างการตอบกลับของเอเจนต์ AI ช่องเหล่านี้จะใช้ในการจัดรูปแบบและตรวจสอบผลลัพธ์ของ AI เมื่อรันเวิร์กโฟลว์ และสามารถอ้างอิงโดยขั้นตอนเวิร์กโฟลว์ถัดไปได้",
    "Click on the checkmark to apply your changes.": "คลิกที่เครื่องหมายถูกเพื่อใช้การเปลี่ยนแปลงของคุณ",
    "Click to see data": "คลิกเพื่อดูข้อมูล",
    "Client ID": "Client ID",
    "Client Secret": "Client Secret",
    "Client Settings": "การตั้งค่าไคลเอนต์",
    "Close": "ปิด",
    "Close command menu": "ปิดเมนูคำสั่ง",
    "Code": "โค้ด",
    "Code Editor": "ตัวแก้ไขโค้ด",
    "Collapse": "ยุบ",
    "Color code": "รหัสสี",
    "column data is not compatible with Multi-Select. Format required is '[\\\"option1\\\", \\\"option2\\\"]' or option1,option2.": "ข้อมูลคอลัมน์ไม่เข้ากันกับตัวเลือกแบบหลายตัว รูปแบบที่ต้องการคือ '[\\\"option1\\\", \\\"option2\\\"]' หรือ option1,option2",
    "Columns not matched:": "คอลัมน์ที่ไม่ตรงกัน:",
    "Command Icon": "ไอคอนคำสั่ง",
    "Compact view": "มุมมองแบบกะทัดรัด",
    "completed": "เสร็จสมบูรณ์",
    "Conditions": "เงื่อนไข",
    "Config Variables": "ตัวแปรการกำหนดค่า",
    "Configure an SSO connection": "กำหนดค่าการเชื่อมต่อ SSO",
    "Configure and customize your calendar preferences.": "กำหนดค่าและปรับแต่งการตั้งค่าปฏิทินของคุณ",
    "Configure CalDAV settings to sync your calendar events.": "กำหนดค่า CalDAV เพื่อซิงค์เหตุการณ์ในปฏิทินของคุณ",
    "Configure how dates are displayed across the app": "กำหนดค่าการแสดงวันที่ทั่วทั้งแอป",
    "Configure how we should display your events in your calendar": "กำหนดค่าวิธีการแสดงเหตุการณ์ของคุณในปฏิทิน",
    "Configure iFrame": "กำหนดค่า iFrame",
    "Configure IMAP settings to receive and sync your emails.": "กำหนดค่า IMAP เพื่อรับและซิงค์อีเมลของคุณ",
    "Configure SMTP settings to send emails from your account.": "กำหนดค่า SMTP เพื่อส่งอีเมลจากบัญชีของคุณ",
    "Configure which agents this agent can hand off conversations to": "กำหนดเอเจนต์ที่เอเจนต์นี้สามารถส่งต่อการสนทนาไปได้",
    "Configure your emails and calendar settings.": "กำหนดค่าอีเมลและการตั้งค่าปฏิทินของคุณ",
    "Confirm": "ยืนยัน",
    "Connect a new account to your workspace": "เชื่อมต่อบัญชีใหม่กับพื้นที่ทำงานของคุณ",
    "Connect Account": "เชื่อมต่อบัญชี",
    "Connect with Google": "เชื่อมต่อด้วย Google",
    "Connect with Microsoft": "เชื่อมต่อด้วย Microsoft",
    "Connected accounts": "บัญชีที่เชื่อมต่อ",
    "Connection settings": "การตั้งค่าการเชื่อมต่อ",
    "Connection successfully created": "สร้างการเชื่อมต่อสำเร็จแล้ว",
    "Connection successfully updated": "อัปเดตการเชื่อมต่อสำเร็จแล้ว",
    "Contact auto-creation": "สร้างผู้ติดต่ออัตโนมัติ",
    "Contains": "มี",
    "Context": "บริบท",
    "Continue with Email": "ดำเนินการต่อด้วยอีเมล",
    "Continue with Google": "ดำเนินการต่อด้วย Google",
    "Continue with Microsoft": "ดำเนินการต่อด้วย Microsoft",
    "Control which folders are synced": "ควบคุมว่าโฟลเดอร์ใดจะถูกซิงค์",
    "Control which types of entities this role can be assigned to": "ควบคุมว่าบทบาทนี้สามารถกำหนดให้กับเอนทิตีประเภทใดได้บ้าง",
    "Copied to clipboard": "คัดลอกไปยังคลิปบอร์ดแล้ว",
    "Copy": "คัดลอก",
    "Copy invitation link": "คัดลอกลิงก์เชิญ",
    "Copy link": "คัดลอกลิงก์",
    "Copy link to view": "คัดลอกลิงก์ไปยังมุมมอง",
    "Copy paste the code below": "คัดลอกและวางโค้ดด้านล่าง",
    "Copy Setup Key": "คัดลอกคีย์การติดตั้ง",
    "Copy this key as it will not be visible again": "คัดลอกคีย์นี้เนื่องจากจะไม่สามารถดูได้อีก",
    "Core": "หลัก",
    "Cost": "ค่าใช้จ่าย",
    "Cost per 1k Extra Credits": "ค่าใช้จ่ายต่อ 1,000 เครดิตเพิ่มเติม",
    "Could not delete approved access domain": "ไม่สามารถลบโดเมนที่อนุมัติให้เข้าถึงได้",
    "Couldn't copy to clipboard": "ไม่สามารถคัดลอกไปยังคลิปบอร์ดได้",
    "Couldn't upload the file.": "ไม่สามารถอัปโหลดไฟล์ได้",
    "Count all": "นับทั้งหมด",
    "Count empty": "นับที่ว่างเปล่า",
    "Count false": "นับค่าเท็จ",
    "Count not empty": "นับที่ไม่ว่างเปล่า",
    "Count true": "นับค่าจริง",
    "Count unique values": "นับค่าที่ไม่ซ้ำ",
    "Country": "ประเทศ",
    "Create a new AI agent": "สร้างเอเจนต์ AI ใหม่",
    "Create a workflow and return here to view its versions": "สร้างเวิร์กโฟลว์และกลับมาที่นี่เพื่อดูเวอร์ชันของมัน",
    "Create a workspace": "สร้างพื้นที่ทำงาน",
    "Create API key": "สร้าง API key",
    "Create custom view": "สร้างมุมมองกำหนดเอง",
    "Create date field": "สร้างช่องวันที่",
    "Create new record": "สร้างรายการใหม่",
    "Create new workflow": "สร้างเวิร์กโฟลว์ใหม่",
    "Create profile": "สร้างโปรไฟล์",
    "Create Profile": "สร้างโปรไฟล์",
    "Create Related Record": "สร้างรายการที่เกี่ยวข้อง",
    "Create Role": "สร้างบทบาท",
    "Create select field": "สร้างช่องเลือก",
    "Create Select...": "สร้างตัวเลือก...",
    "Create view": "สร้างมุมมอง",
    "Create View": "สร้างมุมมอง",
    "Create webhook": "สร้าง webhook",
    "Create Webhook": "สร้าง Webhook",
    "Create Workspace": "สร้างพื้นที่ทำงาน",
    "Create your workspace": "สร้างพื้นที่ทำงานของคุณ",
    "Creating your data model...": "กำลังสร้างโมเดลข้อมูลของคุณ...",
    "Creating your workspace": "กำลังสร้างพื้นที่ทำงานของคุณ",
    "Credit Plan": "แผนเครดิต",
    "Credit Usage": "การใช้เครดิต",
    "Credits Used": "เครดิตที่ใช้",
    "currencies": "สกุลเงิน",
    "Current value from server environment. Set a custom value to override.": "ค่าปัจจุบันจากสภาพแวดล้อมเซิร์ฟเวอร์ ตั้งค่ากำหนดเองเพื่อแทนที่",
    "Current version": "เวอร์ชันปัจจุบัน",
    "Custom Domain": "โดเมนกำหนดเอง",
    "Custom domain updated": "อัปเดตโดเมนกำหนดเองแล้ว",
    "Custom objects": "ออบเจ็กต์กำหนดเอง",
    "Customization": "การปรับแต่ง",
    "Customize Domain": "ปรับแต่งโดเมน",
    "Customize field settings": "ปรับแต่งการตั้งค่าช่อง",
    "Customize fields": "ปรับแต่งช่อง",
    "Customize your workspace security": "ปรับแต่งความปลอดภัยของพื้นที่ทำงานของคุณ",
    "Czech": "เช็ก",
    "Danger zone": "พื้นที่อันตราย",
    "Danish": "เดนมาร์ก",
    "Dark": "มืด",
    "Data deletion": "การลบข้อมูล",
    "Data model": "โมเดลข้อมูล",
    "Data Model": "โมเดลข้อมูล",
    "Data model - Settings": "โมเดลข้อมูล - การตั้งค่า",
    "Data type": "ชนิดข้อมูล",
    "Database configuration is currently disabled.": "การกำหนดค่าฐานข้อมูลถูกปิดใช้งานอยู่ในขณะนี้",
    "Date": "วันที่",
    "Date and time": "วันที่และเวลา",
    "Date field": "ช่องวันที่",
    "Date format": "รูปแบบวันที่",
    "day": "วัน",
    "Day": "วัน",
    "days": "วัน",
    "Days between triggers": "จำนวนวันระหว่างทริกเกอร์",
    "Deactivate \\\"Synchronize Objects Labels and API Names\\\" to set a custom API name": "ปิดใช้งาน \\\"ซิงค์ป้ายชื่อและชื่อ API ของออบเจ็กต์\\\" เพื่อตั้งชื่อ API กำหนดเอง",
    "Deactivate object": "ปิดใช้งานออบเจ็กต์",
    "Deactivate this field": "ปิดใช้งานช่องนี้",
    "Deactivate Workflow": "ปิดใช้งานเวิร์กโฟลว์",
    "Deactivated": "ปิดใช้งานแล้ว",
    "Decide which Sub-address fields you want to display": "เลือกช่องที่อยู่ย่อยที่คุณต้องการแสดง",
    "Default": "ค่าเริ่มต้น",
    "Default Country": "ประเทศเริ่มต้น",
    "Default Country Code": "รหัสประเทศเริ่มต้น",
    "Default Role": "บทบาทเริ่มต้น",
    "Default value": "ค่าเริ่มต้น",
    "Default Value": "ค่าเริ่มต้น",
    "Default View": "มุมมองเริ่มต้น",
    "Define the name and description of your object": "กำหนดชื่อและคำอธิบายของออบเจ็กต์ของคุณ",
    "Define user roles and access levels": "กำหนดบทบาทผู้ใช้และระดับการเข้าถึง",
    "Define what will be visible to other users in your workspace": "กำหนดสิ่งที่จะมองเห็นได้สำหรับผู้ใช้อื่นในพื้นที่ทำงานของคุณ",
    "delete": "ลบ",
    "Delete account": "ลบบัญชี",
    "Delete account and all the associated data": "ลบบัญชีและข้อมูลที่เกี่ยวข้องทั้งหมด",
    "Delete Agent": "ลบเอเจนต์",
    "Delete API key": "ลบ API key",
    "Delete branch": "ลบสาขา",
    "Delete field": "ลบช่อง",
    "Delete records": "ลบรายการ",
    "Delete Records on All Objects": "ลบรายการในออบเจ็กต์ทั้งหมด",
    "Delete role": "ลบบทบาท",
    "Delete Role Permanently": "ลบบทบาทถาวร",
    "Delete this agent": "ลบเอเจนต์นี้",
    "Delete this integration": "ลบการเชื่อมต่อนี้",
    "Delete this role and assign a new role to its members": "ลบบทบาทนี้และกำหนดบทบาทใหม่ให้กับสมาชิก",
    "Delete this webhook": "ลบ webhook นี้",
    "Delete Two-Factor Authentication Method": "ลบวิธีการยืนยันตัวตนแบบ 2 ชั้น",

    # Patterns with placeholders
    "Create {targetObjectLabelSingular}": "สร้าง{targetObjectLabelSingular}",
    "Delete {objectLabelPlural}": "ลบ{objectLabelPlural}",
    "Customise the fields available in the {objectLabelSingular} views.": "ปรับแต่งช่องที่ใช้ได้ในมุมมอง{objectLabelSingular}",
}

def translate(msgid):
    """Main translation function"""
    if not msgid or msgid == "":
        return None

    # Check full translations first
    if msgid in FULL_TRANSLATIONS:
        return FULL_TRANSLATIONS[msgid]

    # Handle placeholder patterns
    # Pattern: "Create {something}"
    if msgid.startswith("Create {") and msgid.endswith("}"):
        return msgid.replace("Create ", "สร้าง")

    # Pattern: "Delete {something}"
    if msgid.startswith("Delete {") and msgid.endswith("}"):
        return msgid.replace("Delete ", "ลบ")

    # Pattern: "Customise ... {something} ..."
    if "Customise" in msgid and "{" in msgid:
        return msgid.replace("Customise the fields available in the ", "ปรับแต่งช่องที่ใช้ได้ใน").replace(" views.", " มุมมอง")

    return None

def process():
    file_path = r"D:\Project Dear\twenty\packages\twenty-front\src\locales\th-TH.po"

    with open(file_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    count = 0
    i = 0

    while i < len(lines):
        if lines[i].startswith('msgid "') and not lines[i].startswith('msgid ""'):
            match = re.match(r'msgid "(.*)"', lines[i])
            if match:
                msgid = match.group(1)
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
    count = process()
    print(f"Translated {count} entries")
