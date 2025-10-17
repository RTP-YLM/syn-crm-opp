#!/usr/bin/env python3
"""
สคริปต์แปลศัพท์เมนูประจำที่พบใน twenty-front
"""

import re
import os

def menu_translation_dict():
    """พจนานุกรมการแปลศัพท์ในเมนู"""
    
    return {
        # เมนูหลักครับ
        "Opportunity": "เป้าหมาย",
        "Opportunities": "เป้าหมาย",
        "Company": "บริษัท", 
        "Companies": "บริษัท",
        "Person": "ผู้ติดต่อ",
        "People": "รายชื่อผู้ติดต่อ",
        "Contact": "ผู้ติดต่อ",
        "Contacts": "รายชื่อผู้ติดต่อ",
        
        # ศัพท์ธุรกิจสำคัญอื่นๆ
        "Account": "บัญชี",
        "Accounts": "บัญชี",
        "User": "ผู้ใช้",
        "Users": "ผู้ใช้",
        "Client": "ลูกค้า",
        "Clients": "ลูกค้า",
        "Customer": "ลูกค้า",
        "Customers": "ลูกค้า",
        "Lead": "ลูกค้าศักยษา",
        "Leads": "ลูกค้าศักยษา",
        "Task": "งาน",
        "Tasks": "งาน",
        "Project": "โครงการ",
        "Projects": "โครงการ",
        "Activity": "กิจกรรม",
        "Activities": "กิจกรรม",
        "Event": "เหตุการณ์",
        "Events": "เหตุการณ์",
        "Meeting": "การประชุม",
        "Meetings": "การประชุม",
        "Calendar": "ปฏิทิน",
        "Call": "การโทร",
        "Calls": "การโทร",
        "Email": "อีเมล",
        "Emails": "อีเมล",
        "Message": "ข้อความ",
        "Messages": "ข้อความ",
        "Note": "โน๊ต",
        "Notes": "โน๊ต",
        "Tag": "แท็ก",
        "Tags": "แท็ก",
        "Pipeline": "ไปป์ไลน์",
        "Pipelines": "ไปป์ไลน์",
        "Stage": "ขั้นตอน",
        "Stages": "ขั้นตอน",
        "Deal": "ดีล",
        "Deals": "ดีล",
        "Campaign": "แคมเปญ",
        "Campaigns": "แคมเปญ",
        "Ticket": "ตั๋ว",
        "Tickets": "ตั๋ว",
        "Case": "เคส",
        "Cases": "เคส",
        "Issue": "ปัญหา",
        "Issues": "ปัญหา",
        "Request": "คำขอ",
        "Requests": "คำขอ",
        "Invoice": "ใบแจ้งหนี้",
        "Invoices": "ใบแจ้งหนี้",
        "Payment": "การชำระเงิน",
        "Payments": "การชำระเงิน",
        "Contract": "สัญญา",
        "Contracts": "สัญญา",
        "Agreement": "ข้อตกลง",
        "Agreements": "ข้อตกลง",
        "Proposal": "ข้อเสนอ",
        "Proposals": "ข้อเสนอ",
        "Quote": "ใบเสนอราคา",
        "Quotes": "ใบเสนอราคา",
        "Order": "คำสั่งซื้อ",
        "Orders": "คำสั่งซื้อ",
        "Product": "สินค้า",
        "Products": "สินค้า",
        "Service": "บริการ",
        "Services": "บริการ",
        "Solution": "โซลูชัน",
        "Solutions": "โซลูชัน",
        "Subscription": "การสมัครสมาชิก",
        "Subscriptions": "การสมัครสมาชิก",
        "Plan": "แผน",
        "Plans": "แผน",
        "Package": "แพ็กเกจ",
        "Packages": "แพ็กเกจ",
        "Report": "รายงาน",
        "Reports": "รายงาน",
        "Dashboard": "แดชบอร์ด",
        "Analytics": "การวิเคราะห์",
        "Insight": "ข้อมูลเชิงลึก",
        "Insights": "ข้อมูลเชิงลึก",
        
        # เมนูส่วนตัวและการตั้งค่า
        "Profile": "โปรไฟล์",
        "Settings": "การตั้งค่า",
        "Preferences": "การตั้งค่า",
        "Configuration": "การกำหนดค่า",
        "Team": "ทีม",
        "Teams": "ทีม",
        "Workspace": "พื้นที่ทำงาน",
        "Workspaces": "พื้นที่ทำงาน",
        "Organization": "องค์กร",
        "Organizations": "องค์กร",
        "Role": "บทบาท",
        "Roles": "บทบาท",
        "Permission": "สิทธิ์",
        "Permissions": "สิทธิ์",
        
        # สถานะและการกระทำ
        "Active": "ใช้งานอยู่",
        "Inactive": "ไม่ใช้งาน",
        "Pending": "รอดำเนินการ",
        "Complete": "เสร็จสมบูรณ์", 
        "Completed": "เสร็จสมบูรณ์",
        "Cancelled": "ถูกยกเลิก",
        "Closed": "ปิดแล้ว",
        "Open": "เปิด",
        "In Progress": "กำลังดำเนินการ",
        "New": "ใหม่",
        "Archive": "เก็บถาวร",
        "Archived": "เก็บถาวรแล้ว",
        "Deleted": "ถูกลบแล้ว",
        "Draft": "ฉบับร่าง",
        
        # คำควบคุม
        "Create": "สร้าง",
        "Add": "เพิ่ม",
        "Edit": "แก้ไข",
        "Update": "อัปเดต",
        "Delete": "ลบ",
        "Remove": "ลบ",
        "View": "ดู",
        "Show": "แสดง",
        "Hide": "ซ่อน",
        "Manage": "จัดการ",
        "Admin": "ผู้ดูแลระบบ",
        "Owner": "เจ้าของ",
    }

def translate_menu_terms():
    """ฟังก์ชันแปลศัพท์เมนู"""
    
    file_path = r'D:\Project Dear\twenty\packages\twenty-front\src\locales\th-TH.po'
    translations = menu_translation_dict()
    
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            content = file.read()
    except FileNotFoundError:
        print(f"Error: ไม่พบไฟล์ {file_path}")
        return
    
    lines = content.split('\n')
    result_lines = []
    current_msgid = None
    translated_count = 0
    
    print("เริ่มแปลศัพท์เมนู...")
    
    i = 0
    while i < len(lines):
        line = lines[i]
        result_lines.append(line)
        
        if line.startswith('msgid '):
            current_msgid = line[6:].strip('"')
            
        elif line.startswith('msgstr ""') and current_msgid and current_msgid:
            # ตรวจสอบว่าเป็นศัพท์เมนู
            if current_msgid in translations:
                translation = translations[current_msgid]
                result_lines[-1] = f'msgstr "{translation}"'
                translated_count += 1
                print(f"แปล: {current_msgid} -> {translation}")
        
        i += 1
    
    # เขียนกลับไฟล์
    result_content = '\n'.join(result_lines)
    
    try:
        with open(file_path, 'w', encoding='utf-8') as file:
            file.write(result_content)
        print(f"\n[OK] แปลศัพท์เมนูเสร็จสิ้น! แปลไปแล้ว {translated_count} รายการ")
        print(f"[SAVE] บันทึกลงไฟล์: {file_path}")
    except Exception as e:
        print(f"[ERROR] เกิดข้อผิดพลาดในการบันทึกไฟล์: {e}")

if __name__ == "__main__":
    translate_menu_terms()
