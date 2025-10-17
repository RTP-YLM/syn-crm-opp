#!/usr/bin/env python3
"""
สคริปต์สำหรับแปลรายการที่เหลืออยู่พร้อมรูปแบบซับซ้อน
"""

import re
import os

def advanced_translation_dict():
    """พจนานุกรมขั้นสูงสำหรับรูปแบบซับซ้อน"""
    return {
        # Basic operations
        "Navigate to next record": "นำทางไปยังรายการถัดไป",
        "Navigate to previous record": "นำทางไปยังรายการก่อนหน้า",
        "Next page": "หน้าถัดไป", 
        "Previous page": "หน้าก่อนหน้า",
        "First page": "หน้าแรก",
        "Last page": "หน้าสุดท้าย",
        
        # Settings & Configuration
        "Don't create contacts from/to Gmail, Outlook emails": "ไม่สร้างผู้ติดต่อจาก/ถึง อีเมล Gmail, Outlook",
        "Don't sync emails from team@ support@ noreply@...": "ไม่ซิงค์อีเมลจาก team@ support@ noreply@...",
        "If you've lost this key, you can regenerate it, but be aware that any script using this key will need to be updated. Please type \"{confirmationValue}\" to confirm.": 
            "หากคุณสูญเสียคีย์นี้ คุณสามารถสร้างใหม่ได้ แต่โปรดทราบว่าสคริปต์ใดๆ ที่ใช้คีย์นี้จะต้องได้รับการอัปเดต กรุณาพิมพ์ \"{confirmationValue}\" เพื่อยืนยัน",
        "Insert a JSON input, then press \"Run\" to test your function.": "แทรกข้อมูล JSON จากนั้นกด \"Run\" เพื่อทดสอบฟังก์ชันของคุณ",
        
        # Status Messages
        "Loading...": "กำลังโหลด...",
        "Saving...": "กำลังบันทึก...",
        "Processing...": "กำลังประมวลผล...",
        "Updating...": "กำลังอัปเดต...",
        "Deleting...": "กำลังลบ...",
        "Creating...": "กำลังสร้าง...",
        
        # File Operations
        "Upload file": "อัปโหลดไฟล์",
        "Download file": "ดาวน์โหลดไฟล์",
        "Delete file": "ลบไฟล์",
        "View file": "ดูไฟล์",
        "Edit file": "แก้ไขไฟล์",
        "Share file": "แชร์ไฟล์",
        
        # Common Actions
        "Copy to clipboard": "คัดลอกไปยังคลิปบอร์ด",
        "Paste from clipboard": "วางจากคลิปบอร์ด",
        "Search...": "ค้นหา...",
        "Filter...": "กรอง...",
        "Sort by": "เรียงลำดับโดย",
        "Group by": "จัดกลุ่มโดย",
        
        # Validation Messages
        "This field is required": "ช่องนี้จำเป็นต้องกรอก",
        "Invalid email format": "รูปแบบอีเมลไม่ถูกต้อง",
        "Invalid phone number": "หมายเลขโทรศัพท์ไม่ถูกต้อง",
        "Password must be at least 8 characters": "รหัสผ่านต้องมีอย่างน้อย 8 ตัวอักษร",
        "Passwords do not match": "รหัสผ่านไม่ตรงกัน",
        "Email already exists": "อีเมลนี้มีอยู่แล้ว",
        "Username already taken": "ชื่อผู้ใช้นี้ถูกใช้ไปแล้ว",
        
        # Success Messages
        "Operation completed successfully": "ดำเนินการเสร็จสมบูรณ์",
        "Changes saved successfully": "บันทึกการเปลี่ยนแปลงสำเร็จ",
        "Item deleted successfully": "ลบรายการสำเร็จ",
        "Item created successfully": "สร้างรายการสำเร็จ",
        "Item updated successfully": "อัปเดตรายการสำเร็จ",
        
        # Error Messages
        "An error occurred": "เกิดข้อผิดพลาด",
        "Failed to load data": "โหลดข้อมูลล้มเหลว",
        "Failed to save changes": "บันทึกการเปลี่ยนแปลงล้มเหลว",
        "Network connection lost": "สูญเสียการเชื่อมต่อเครือข่าย",
        "Server is not responding": "เซิร์ฟเวอร์ไม่ตอบสนอง",
        "Request timed out": "หมดเวลารอคำขอ",
        
        # Confirmation Messages
        "Are you sure you want to delete this item?": "คุณแน่ใจหรือไม่ว่าต้องการลบรายการนี้?",
        "This action cannot be undone": "การกระทำนี้ไม่สามารถเรียกคืนได้",
        "Are you sure you want to proceed?": "คุณแน่ใจหรือไม่ว่าต้องการดำเนินการต่อ?",
        "Cancel operation?": "ยกเลิกการดำเนินการ?",
        
        # UI Elements
        "Close": "ปิด",
        "Cancel": "ยกเลิก", 
        "Confirm": "ยืนยัน",
        "Save": "บันทึก",
        "Delete": "ลบ",
        "Edit": "แก้ไข",
        "Add": "เพิ่ม",
        "Remove": "ลบ",
        "Update": "อัปเดต",
        "Create": "สร้าง",
        "Submit": "ส่ง",
        "Reset": "รีเซ็ต",
        "Clear": "ล้าง",
        "Refresh": "รีเฟรช",
        
        # Navigation
        "Dashboard": "แดชบอร์ด",
        "Settings": "การตั้งค่า",
        "Profile": "โปรไฟล์",
        "Logout": "ออกจากระบบ",
        "Login": "เข้าสู่ระบบ",
        "Sign up": "สมัครสมาชิก",
        "Home": "หน้าแรก",
        "Back": "กลับ",
        "Forward": "ถัดไป",
        
        # Data Management
        "Import data": "นำเข้าข้อมูล",
        "Export data": "ส่งออกข้อมูล",
        "Backup data": "สำรองข้อมูล",
        "Restore data": "คืนค่าข้อมูล",
        "Sync data": "ซิงค์ข้อมูล",
        "Clear data": "ล้างข้อมูล",
        
        # View Options
        "List view": "มุมมองรายการ",
        "Grid view": "มุมมองกริด",
        "Card view": "มุมมองการ์ด",
        "Table view": "มุมมองตาราง",
        "Calendar view": "มุมมองปฏิทิน",
        "Kanban view": "มุมมองแคนบัน",
        
        # Workflow
        "Create workflow": "สร้างเวิร์กโฟลว์",
        "Edit workflow": "แก้ไขเวิร์กโฟลว์",
        "Run workflow": "รันเวิร์กโฟลว์",
        "Stop workflow": "หยุดเวิร์กโฟลว์",
        "Delete workflow": "ลบเวิร์กโฟลว์",
        
        # Records & Objects
        "New record": "รายการใหม่",
        "Edit record": "แก้ไขรายการ",
        "Delete record": "ลบรายการ",
        "Duplicate record": "ทำซ้ำรายการ",
        "View record details": "ดูรายละเอียดรายการ",
        
        # Fields
        "Add field": "เพิ่มช่อง",
        "Edit field": "แก้ไขช่อง",
        "Delete field": "ลบช่อง",
        "Field type": "ประเภทช่อง",
        "Field name": "ชื่อช่อง",
        "Field options": "ตัวเลือกช่อง",
        
        # Filters & Search
        "Add filter": "เพิ่มตัวกรอง",
        "Clear filters": "ล้างตัวกรอง",
        "Search results": "ผลการค้นหา",
        "No results found": "ไม่พบผลลัพธ์",
        "Advanced search": "ค้นหาขั้นสูง",
        
        # Status States
        "Active": "ใช้งานอยู่",
        "Inactive": "ไม่ใช้งาน",
        "Pending": "รอดำเนินการ",
        "Completed": "เสร็จสมบูรณ์",
        "Cancelled": "ถูกยกเลิก",
        "Suspended": "ถูกระงับ",
        "Draft": "ฉบับร่าง",
        "Published": "เผยแพร่แล้ว",
        "Archived": "ถูกเก็บถาวร",
        
        # Time & Date
        "Today": "วันนี้",
        "Yesterday": "เมื่อวานนี้",
        "Tomorrow": "พรุ่งนี้",
        "This week": "สัปดาห์นี้",
        "Last week": "สัปดาห์ที่แล้ว",
        "This month": "เดือนนี้",
        "Last month": "เดือนที่แล้ว",
        "This year": "ปีนี้",
        "Last year": "ปีที่แล้ว",
        
        # Common Phrases
        "No data available": "ไม่มีข้อมูล",
        "Loading data...": "กำลังโหลดข้อมูล...",
        "Please wait...": "กรุณารอสักครู่...",
        "Something went wrong": "เกิดข้อผิดพลาดบางอย่าง",
        "Please try again": "กรุณาลองใหม่",
        "Access denied": "การเข้าถึงถูกปฏิเสธ",
        "Permission denied": "สิทธิ์ถูกปฏิเสธ",
        "Page not found": "ไม่พบหน้าเว็บ",
        "Server error": "ข้อผิดพลาดเซิร์ฟเวอร์",
    }

def translate_with_patterns(text):
    """แปลด้วยรูปแบบต่างๆ"""
    
    # โหลดพจนานุกรม
    translation_dict = advanced_translation_dict()
    
    # 1. ค้นหาในพจนานุกรมโดยตรง
    if text in translation_dict:
        return translation_dict[text]
    
    # 2. แปลรูปแบบคำสั่ง
    if text.startswith('Click ') and ' to ' in text:
        # Click [action] to [result]
        return text.replace('Click ', 'คลิก').replace(' to ', ' เพื่อ')
    
    if text.startswith('Press ') and ' to ' in text:
        # Press [button] to [result]  
        return text.replace('Press ', 'กด').replace(' to ', ' เพื่อ')
    
    if text.startswith('Select ') and ' to ' in text:
        # Select [item] to [result]
        return text.replace('Select ', 'เลือก').replace(' to ', ' เพื่อ')
    
    # 3. แปลคำถาม
    if text.endswith('?'):
        if text.startswith('Are you sure'):
            return text.replace('Are you sure', 'คุณแน่ใจหรือไม่')
        elif text.startswith('Do you want'):
            return text.replace('Do you want', 'คุณต้องการ')
        elif 'Can you' in text:
            return text.replace('Can you', 'คุณสามารถ')
        elif 'Could you' in text:
            return text.replace('Could you', 'คุณสามารถ')
    
    # 4. แปลข้อความแจ้งเตือน
    if 'successfully' in text.lower():
        base_text = text.replace(' successfully', '')
        if base_text in translation_dict:
            return translation_dict[base_text] + ' สำเร็จ'
    
    if 'error' in text.lower():
        if 'not found' in text.lower():
            return text.replace('not found', 'ไม่พบ')
        elif 'invalid' in text.lower():
            return text.replace('invalid', 'ไม่ถูกต้อง')
        elif 'failed' in text.lower():
            return text.replace('failed', 'ล้มเหลว')
    
    # 5. แปลข้อความที่มี placeholder
    placeholders = re.findall(r'\{[^}]+\}', text)
    if placeholders:
        # ลบ placeholder ชั่วคราวเพื่อแปลข้อความหลัก
        temp_text = text
        for ph in placeholders:
            temp_text = temp_text.replace(ph, 'X PlatzX PlatzX', 1)
        
        if temp_text in translation_dict:
            # คืน placeholder กลับเข้าไป
            result = translation_dict[temp_text]
            for ph in placeholders:
                result = result.replace('X PlatzX PlatzX', ph, 1)
            return result
    
    # 6. แปลคำว่างเปล่า + คำนำหน้า
    for prefix, translation in [(': ', ': '), ('• ', '• '), ('- ', '- '), ('* ', '* ')]:
        if text.startswith(prefix):
            remaining = text[len(prefix):]
            if remaining in translation_dict:
                return prefix + translation_dict[remaining]
    
    # 7. สำหรับ ICU MessageFormat - เก็บรูปแบบไว้
    if '{' in text and 'plural' in text and 'other' in text:
        # ภาษาไทยไม่มี plural แต่ต้องรักษา format
        return text
    
    # 8. สำหรับ HTML embedded
    if re.search(r'<[0-9]+>[^<]+</[0-9]+>', text):
        # ตอนนี้เก็บไว้ก่อน - ต้องจัดการอย่างระมัดระวัง
        return text
    
    # 9. ถ้าไม่ตรงกับกรณีไหนเลย ให้คืนข้อความเดิม
    return text

def translate_remaining():
    """ฟังก์ชันหลักสำหรับแปลรายการที่เหลือ"""
    
    file_path = r'D:\Project Dear\twenty\packages\twenty-front\src\locales\th-TH.po'
    
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            content = file.read()
    except FileNotFoundError:
        print(f"Error: ไม่พบไฟล์ {file_path}")
        return
    
    # แยกเป็นบรรทัด
    lines = content.split('\n')
    result_lines = []
    current_msgid = None
    translated_count = 0
    
    print("เริ่มแปลรายการที่เหลือ...")
    
    i = 0
    while i < len(lines):
        line = lines[i]
        result_lines.append(line)
        
        # หา msgid
        if line.startswith('msgid '):
            current_msgid = line[6:].strip('"')
        
        # หา msgstr ที่ว่าง
        elif line.startswith('msgstr ""') and current_msgid and current_msgid:
            # แปลข้อความ
            translation = translate_with_patterns(current_msgid)
            
            if translation != current_msgid:
                # แก้ไขบรรทัด msgstr
                result_lines[-1] = f'msgstr "{translation}"'
                translated_count += 1
                print(f"แปล: {current_msgid}")
                print(f"   -> {translation}")
        
        i += 1
    
    # เขียนกลับไฟล์
    result_content = '\n'.join(result_lines)
    
    try:
        with open(file_path, 'w', encoding='utf-8') as file:
            file.write(result_content)
        print(f"[OK] แปลเสร็จสิ้น! แปลไปแล้ว {translated_count} รายการ")
        print(f"[SAVE] บันทึกลงไฟล์: {file_path}")
    except Exception as e:
        print(f"[ERROR] เกิดข้อผิดพลาดในการบันทึกไฟล์: {e}")

if __name__ == "__main__":
    translate_remaining()
