#!/usr/bin/env python3
"""ตรวจสอบสถานะการแปล"""

import re

def check_translation_status():
    file_path = r'D:\Project Dear\twenty\packages\twenty-front\src\locales\th-TH.po'
    
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            content = file.read()
    except FileNotFoundError:
        print(f"Error: ไม่พบไฟล์ {file_path}")
        return
    
    lines = content.split('\n')
    total_msgids = 0
    empty_msgstrs = 0
    empty_list = []
    current_msgid = None
    
    for line in lines:
        if line.startswith('msgid '):
            msgid_content = line[6:].strip('"')
            if msgid_content:  # ไม่นับ msgid ว่าง (header)
                total_msgids += 1
                current_msgid = msgid_content
        elif line.startswith('msgstr ""') and current_msgid:
            empty_msgstrs += 1
            empty_list.append(current_msgid)
            current_msgid = None
        elif line.startswith('msgstr "') or line.startswith('msgstr'):
            current_msgid = None
    
    print(f"สถานะการแปล:")
    print(f"รวม msgid: {total_msgids}")
    print(f"ยังไม่แปล: {empty_msgstrs}")
    print(f"แปลแล้ว: {total_msgids - empty_msgstrs}")
    print(f"ความสมบูรณ์: {((total_msgids - empty_msgstrs) / total_msgids * 100):.1f}%")
    
    if empty_list and len(empty_list) <= 20:
        print(f"\nรายการที่ยังไม่แปล ({len(empty_list)} รายการ):")
        for i, item in enumerate(empty_list, 1):
            print(f"{i}. {item}")
    elif empty_list:
        print(f"\nมีรายการที่ยังไม่แปลอีก {len(empty_list)} รายการ")

if __name__ == "__main__":
    check_translation_status()
