#!/usr/bin/env python3
"""
สคริปต์สำหรับแปลส่วนที่เหลืออยู่ใน twenty-front
รวมถึง ICU Plural Forms, ประโยคยาว, และ HTML embedded
"""

import re
import os

def translate_complex_patterns():
    """พจนานุกรมสำหรับรูปแบบที่ซับซ้อน"""
    
    # พจนานุกรมหลักที่รวบรวมจากสคริปต์ก่อนหน้า
    main_dict = {
        # Settings & Configurations
        "Don't auto-create contacts.": "ไม่สร้างผู้ติดต่อโดยอัตโนมัติ",
        "Don't create contacts from/to Gmail, Outlook emails": "ไม่สร้างผู้ติดต่อจาก/ถึง อีเมล Gmail, Outlook",
        "Don't sync emails from team@ support@ noreply@...": "ไม่ซิงค์อีเมลจาก team@ support@ noreply@...",
        "Format e.g. d-MMM-y (qqq''yy)": "รูปแบบ เช่น d-MMM-y (qqq''yy)",
        "If you've lost this key, you can regenerate it, but be aware that any script using this key will need to be updated. Please type \"{confirmationValue}\" to confirm.": 
            "หากคุณสูญเสียคีย์นี้ คุณสามารถสร้างใหม่ได้ แต่โปรดทราบว่าสคริปต์ใดๆ ที่ใช้คีย์นี้จะต้องได้รับการอัปเดต กรุณาพิมพ์ \"{confirmationValue}\" เพื่อยืนยัน",
        "Insert a JSON input, then press \"Run\" to test your function.": "แทรกข้อมูล JSON จากนั้นกด \"Run\" เพื่อทดสอบฟังก์ชันของคุณ",
        "Login token missing. Two Factor Authentication setup can not be initiated.": "ไม่พบโทเค็นการเข้าสู่ระบบ ไม่สามารถเริ่มการตั้งค่าการยืนยันตัวตนแบบ 2 ชั้นได้",
        "Member of": "สมาชิกของ",
        "Merge preview": "ดูตัวอย่างการผสาน",
        "Merge records": "ผสานรายการ",
        "Message not found": "ไม่พบข้อความ",
        "Message Sync": "การซิงค์ข้อความ",
        "Metadata file generation failed": "การสร้างไฟล์ข้อมูลเมตาล้มเหลว",
        "Monitor the execution of your calendar events sync job": "ติดตามการทำงานของงานซิงค์ปฏิทินของคุณ",
        "Monitor the execution of your emails sync job": "ติดตามการทำงานของงานซิงค์อีเมลของคุณ",
        "monthly": "รายเดือน",
        
        # UI Elements & Actions
        "More options": "ตัวเลือกเพิ่มเติม",
        "Move left": "ย้ายไปทางซ้าย",
        "Move right": "ย้ายไปทางขวา",
        "must be a number": "ต้องเป็นตัวเลข",
        "must be an array of valid emails": "ต้องเป็นอาร์เรย์ของอีเมลที่ถูกต้อง",
        "Name can not be empty": "ชื่อไม่สามารถว่างเป็นได้",
        "Name of your API key": "ชื่อของคีย์ API ของคุณ",
        "Name of your workspace": "ชื่อพื้นที่ทำงานของคุณ",
        
        # Validation & Messages
        "required": "จำเป็นต้องกรอก",
        "optional": "ไม่จำเป็นต้องกรอก",
        "invalid": "ไม่ถูกต้อง",
        "successful": "สำเร็จ",
        "failed": "ล้มเหลว",
        "loading": "กำลังโหลด",
        "processing": "กำลังประมวลผล",
        "completed": "เสร็จสมบูรณ์",
        "cancelled": "ถูกยกเลิก",
        "pending": "รอดำเนินการ",
        
        # Common Phrases
        "Are you sure?": "คุณแน่ใจหรือไม่?",
        "This action cannot be undone.": "การกระทำนี้ไม่สามารถเรียกคืนได้",
        "Do you want to continue?": "คุณต้องการดำเนินการต่อหรือไม่?",
        "Something went wrong.": "เกิดข้อผิดพลาดบางอย่าง",
        "Please try again later.": "โปรดลองใหม่ในภายหลัง",
        "Access denied": "การเข้าถึงถูกปฏิเสธ",
        "Permission denied": "สิทธิ์ถูกปฏิเสธ",
        "Unauthorized access": "การเข้าถึงที่ไม่ได้รับอนุญาต",
        
        # Technical Terms
        "API key": "คีย์ API",
        "configuration": "การกำหนดค่า",
        "authentication": "การยืนยันตัวตน",
        "authorization": "การอนุญาต",
        "verification": "การยืนยัน",
        "encrypted": "เข้ารหัสแล้ว",
        "decrypted": "ถอดรหัสแล้ว",
        "signed": "ที่ลงนามแล้ว",
        "expired": "หมดอายุ",
        "active": "ใช้งานอยู่",
        "inactive": "ไม่ใช้งาน",
        
        # Date & Time
        "yesterday": "เมื่อวานนี้",
        "today": "วันนี้",
        "tomorrow": "พรุ่งนี้",
        "this week": "สัปดาห์นี้",
        "last week": "สัปดาห์ที่แล้ว",
        "next week": "สัปดาห์หน้า",
        "this month": "เดือนนี้",
        "last month": "เดือนที่แล้ว",
        "next month": "เดือนหน้า",
        "this year": "ปีนี้",
        "last year": "ปีที่แล้ว",
        "next year": "ปีหน้า",
        
        # Numbers & Quantities
        "zero": "ศูนย์",
        "one": "หนึ่ง",
        "two": "สอง",
        "few": "ไม่กี่",
        "many": "จำนวนมาก",
        "all": "ทั้งหมด",
        "none": "ไม่มี",
        "some": "บางส่วน",
        "most": "ส่วนใหญ่",
        
        # Actions & Verbs
        "continue": "ดำเนินการต่อ",
        "cancel": "ยกเลิก",
        "confirm": "ยืนยัน",
        "reject": "ปฏิเสธ",
        "accept": "ยอมรับ",
        "decline": "ปฏิเสธ",
        "approve": "อนุมัติ",
        "deny": "ปฏิเสธ",
        "enable": "เปิดใช้งาน",
        "disable": "ปิดใช้งาน",
        "activate": "เปิดใช้งาน",
        "deactivate": "ปิดใช้งาน",
        "reset": "รีเซ็ต",
        "restore": "คืนค่า",
        "backup": "สำรองข้อมูล",
        "export": "ส่งออก",
        "import": "นำเข้า",
        
        # Settings & Preferences
        "preferences": "ความชอบ",
        "settings": "การตั้งค่า",
        "profile": "โปรไฟล์",
        "account": "บัญชี",
        "workspace": "พื้นที่ทำงาน",
        "organization": "องค์กร",
        "company": "บริษัท",
        "team": "ทีม",
        "department": "แผนก",
        "division": "ส่วน",
        
        # Status & States
        "saved": "บันทึกแล้ว",
        "updated": "อัปเดตแล้ว",
        "deleted": "ลบแล้ว",
        "created": "สร้างแล้ว",
        "modified": "แก้ไขแล้ว",
        "changed": "เปลี่ยนแปลงแล้ว",
        "synchronized": "ซิงค์แล้ว",
        "uploaded": "อัปโหลดแล้ว",
        "downloaded": "ดาวน์โหลดแล้ว",
        "copied": "คัดลอกแล้ว",
        "pasted": "วางแล้ว",
        
        # Error Messages
        "Network error": "ข้อผิดพลาดเครือข่าย",
        "Server error": "ข้อผิดพลาดเซิร์ฟเวอร์",
        "Connection error": "ข้อผิดพลาดการเชื่อมต่อ",
        "Timeout error": "ข้อผิดพลาดหมดเวลา",
        "Validation error": "ข้อผิดพลาดการตรวจสอบ",
        "Authentication error": "ข้อผิดพลาดการยืนยันตัวตน",
        "Permission error": "ข้อผิดพลาดสิทธิ์",
        "Not found": "ไม่พบ",
        "File not found": "ไม่พบไฟล์",
        "User not found": "ไม่พบผู้ใช้",
        
        # Success Messages
        "Success": "สำเร็จ",
        "Completed successfully": "เสร็จสมบูรณ์",
        "Operation completed": "ดำเนินการเสร็จสิ้น",
        "Task completed": "งานเสร็จสิ้น",
        "Process completed": "กระบวนการเสร็จสิ้น",
        "Saved successfully": "บันทึกสำเร็จ",
        "Updated successfully": "อัปเดตสำเร็จ",
        "Deleted successfully": "ลบสำเร็จ",
        "Created successfully": "สร้างสำเร็จ",
        
        # Questions & Help
        "Need help?": "ต้องการความช่วยเหลือหรือไม่?",
        "Contact support": "ติดต่อฝ่ายสนับสนุน",
        "Get help": "รับความช่วยเหลือ",
        "Learn more": "เรียนรู้เพิ่มเติม",
        "View documentation": "ดูเอกสารประกอบ",
        "Read guide": "อ่านคู่มือ",
        "Show tutorial": "แสดงการสอน",
        
        # Navigation
        "Go back": "กลับไป",
        "Go forward": "ไปข้างหน้า",
        "Go to": "ไปยัง",
        "Navigate to": "นำทางไปยัง",
        "Jump to": "ไปยัง",
        "Scroll to": "เลื่อนไปยัง",
        "Focus on": "โฟกัสที่",
        "Select": "เลือก",
        "Deselect": "ยกเลิกการเลือก",
        "Select all": "เลือกทั้งหมด",
        "Clear selection": "ล้างการเลือก",
    }
    
    return main_dict

def handle_icu_plural_forms(text):
    """จัดการกับ ICU Plural Forms"""
    # เก็บ pattern ของ ICU plural forms แต่แปลเนื้อหาภายใน
    # ภาษาไทยไม่มี plural form แต่ต้องรักษาโครงสร้างไว้
    plural_pattern = r'\{([^,]+),\s*plural,\s*[^}]+\}'
    
    def replace_plural(match):
        # เก็บ original format ไว้ แต่แปลเฉพาะเนื้อหาถ้าจำเป็น
        original = match.group(0)
        # สำหรับตอนนี้เราจะเก็บ original format ไว้ก่อน
        # เพราะภาษาไทยไม่ต้องการ plural forms
        return original
    
    return re.sub(plural_pattern, replace_plural, text)

def handle_html_embedded(text):
    """จัดการกับ HTML tags ที่ฝังอยู่ในข้อความ"""
    # ระบุ HTML tags ที่พบบ่อย
    html_pattern = r'<([0-9]+)>([^<]+)</\1>'
    
    # แยกเนื้อหาออกจาก tags
    def extract_content(match):
        tag_num = match.group(1)
        content = match.group(2).strip()
        
        # แปลเนื้อหาถ้าจำเป็น
        # สำหรับตอนนี้คงเนื้อหาเดิมไว้
        return f'<{tag_num}>{content}</{tag_num}>'
    
    return re.sub(html_pattern, extract_content, text)

def handle_placeholders(text):
    """จัดการกับ placeholders เช่น {variableName}"""
    # รักษา placeholders ทั้งหมด
    placeholder_pattern = r'\{[^}]+\}'
    placeholders = re.findall(placeholder_pattern, text)
    return text, placeholders

def translate_remaining_front():
    """ฟังก์ชันหลักสำหรับแปลส่วนที่เหลือ"""
    
    # อ่านไฟล์ .po
    file_path = r'D:\Project Dear\twenty\packages\twenty-front\src\locales\th-TH.po'
    
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            content = file.read()
        # Reset console encoding for proper Thai display
        import sys
        import locale
        if sys.platform == 'win32':
            import codecs
            sys.stdout = codecs.getwriter('utf-8')(sys.stdout.detach())
    except FileNotFoundError:
        print(f"Error: ไม่พบไฟล์ {file_path}")
        return
    
    # แยกเป็นบรรทัด
    lines = content.split('\n')
    result_lines = []
    current_msgid = None
    current_msgstr = None
    
    # โหลดพจนานุกรม
    translation_dict = translate_complex_patterns()
    
    # เพิ่มการแปลสำหรับรูปแบบพิเศษ
    special_patterns = {
        r'^Do you want to.*\?' : lambda x: 'คุณต้องการ' + x[14:-1] + 'หรือไม่?',
        r'^Are you sure.*\?' : lambda x: 'คุณแน่ใจ' + x[13:-1] + 'หรือไม่?',
        r'^This action.*cannot.*undone': 'การกระทำนี้ไม่สามารถเรียกคืนได้',
        r'^Something went wrong': 'เกิดข้อผิดพลาดบางอย่าง',
        r'^Please try again': 'โปรดลองใหม่',
    }
    
    print("เริ่มแปลส่วนที่เหลือ...")
    translated_count = 0
    
    for i, line in enumerate(lines):
        result_lines.append(line)
        
        # หา msgid
        if line.startswith('msgid '):
            current_msgid = line[6:].strip('"')
            
        # หา msgstr ที่ว่าง
        elif line.startswith('msgstr ""') and current_msgid and current_msgid:
            # แปลโดยใช้พจนานุกรม
            translation = None
            
            # 1. ค้นหาในพจนานุกรมหลัก
            if current_msgid in translation_dict:
                translation = translation_dict[current_msgid]
            else:
                # 2. ตรวจสอบรูปแบบพิเศษ
                for pattern, translation_func in special_patterns.items():
                    if re.match(pattern, current_msgid):
                        if callable(translation_func):
                            translation = translation_func(current_msgid)
                        else:
                            translation = translation_func
                        break
                
                # 3. ใช้งาน pattern matching ง่ายๆ
                if not translation:
                    # Handle ICU plural forms
                    if '{' in current_msgid and 'plural' in current_msgid:
                        # เก็บ ICU format ไว้ แต่แปล content ถ้าจำเป็น
                        translation = current_msgid
                    
                    # Handle common patterns
                    elif any(phrase in current_msgid.lower() for phrase in ['error', 'failed', 'invalid']):
                        if 'not found' in current_msgid.lower():
                            translation = current_msgid.replace('not found', 'ไม่พบ')
                        elif 'invalid' in current_msgid.lower():
                            translation = current_msgid.replace('invalid', 'ไม่ถูกต้อง')
                        elif 'failed' in current_msgid.lower():
                            translation = current_msgid.replace('failed', 'ล้มเหลว')
                        else:
                            translation = f'เกิดข้อผิดพลาด: {current_msgid}'
                    
                    elif any(phrase in current_msgid.lower() for phrase in ['success', 'complete', 'saved']):
                        if 'success' in current_msgid.lower():
                            translation = current_msgid.replace('success', 'สำเร็จ')
                        elif 'complete' in current_msgid.lower():
                            translation = current_msgid.replace('complete', 'เสร็จสมบูรณ์')
                        elif 'saved' in current_msgid.lower():
                            translation = current_msgid.replace('saved', 'บันทึกแล้ว')
                        else:
                            translation = f'ดำเนินการสำเร็จ: {current_msgid}'
                    
                    # Handle Questions
                    elif any(phrase in current_msgid.lower() for phrase in ['?', 'are you', 'do you']):
                        if '?' in current_msgid:
                            translation = current_msgid.replace('?', 'หรือไม่?')
                            if 'are you' in current_msgid.lower():
                                translation = translation.replace('are you', 'คุณ')
                            elif 'do you' in current_msgid.lower():
                                translation = translation.replace('do you', 'คุณต้องการ')
                    
                    # Handle simple command patterns
                    elif any(phrase in current_msgid.lower() for phrase in ['click', 'press', 'select']):
                        if 'click' in current_msgid.lower():
                            translation = current_msgid.replace('Click', 'คลิก')
                        elif 'press' in current_msgid.lower():
                            translation = current_msgid.replace('Press', 'กด')
                        elif 'select' in current_msgid.lower():
                            translation = current_msgid.replace('Select', 'เลือก')
            
            # ถ้ามีการแปล
            if translation and translation != current_msgid:
                # รักษา placeholders
                original_placeholders = re.findall(r'\{[^}]+\}', current_msgid)
                translated_placeholders = re.findall(r'\{[^}]+\}', translation)
                
                # ถูก placeholders ในภาษาไทย
                if original_placeholders and not translated_placeholders:
                    for placeholder in original_placeholders:
                        if placeholder not in translation:
                            # เพิ่ม placeholder เข้าไปในตำแหน่งที่เหมาะสม
                            translation = translation + ' ' + placeholder
                
                # แก้ไขบรรทัด msgstr
                result_lines[-1] = f'msgstr "{translation}"'
                translated_count += 1
                print(f"แปล: {current_msgid} -> {translation}")
    
    # เขียนกลับไฟล์
    result_content = '\n'.join(result_lines)
    
    try:
        with open(file_path, 'w', encoding='utf-8') as file:
            file.write(result_content)
        print(f"\n✅ แปลเสร็จสิ้น! แปลไปแล้ว {translated_count} รายการ")
        print(f"💾 บันทึกลงไฟล์: {file_path}")
    except Exception as e:
        print(f"❌ เกิดข้อผิดพลาดในการบันทึกไฟล์: {e}")

if __name__ == "__main__":
    translate_remaining_front()
