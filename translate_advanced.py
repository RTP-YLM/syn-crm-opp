#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Advanced Thai translation script with more patterns
"""

import re

# Expanded translation dictionary with new patterns
ADVANCED_TRANSLATIONS = {
    # Missing translations from sample
    "Latest": "ล่าสุด",
    "Latest date": "วันที่ล่าสุด",
    "Latest version": "เวอร์ชันล่าสุด",
    "Launch": "เปิดใช้",
    "Less than or equal": "น้อยกว่าหรือเท่ากับ",
    "Light": "สว่าง",
    "Link copied to clipboard": "คัดลอกลิงก์ไปยังคลิปบอร์ดแล้ว",
    "Listing": "รายการ",
    "Listings": "รายการ",
    "Loading csv ... ": "กำลังโหลด csv ...",
    "Loading metrics data...": "กำลังโหลดข้อมูลเมตริก...",
    "Log out": "ออกจากระบบ",
    "Logout": "ออกจากระบบ",
    "loop": "วนซ้ำ",
    "Mail Account": "บัญชีอีเมล",
    "Manage API keys and webhooks": "จัดการ API keys และ webhooks",
    "Manage billing information": "จัดการข้อมูลการเรียกเก็บเงิน",
    "Manage favorite": "จัดการรายการโปรด",
    "Manage Members": "จัดการสมาชิก",
    "Manage security policies": "จัดการนโยบายความปลอดภัย",
    "Manage support access settings": "จัดการการตั้งค่าการเข้าถึงฝ่ายสนับสนุน",
    "Manage the members of your workspace here": "จัดการสมาชิกของพื้นที่ทำงานของคุณที่นี่",
    "Manage workflows": "จัดการเวิร์กโฟลว์",
    "Manage your internet accounts.": "จัดการบัญชีอินเทอร์เน็ตของคุณ",
    "Match Columns": "จับคู่คอลัมน์",
    "MCP": "MCP",
    "MCP Configuration copied to clipboard": "คัดลอกการกำหนดค่า MCP ไปยังคลิปบอร์ดแล้ว",
    "Me": "ฉัน",
    "Members - Settings": "สมาชิก - การตั้งค่า",
    "Mention": "กล่าวถึง",
    "Mentions": "การกล่าวถึง",
    "Merge": "ผสาน",
    "Metadata ID copied to clipboard": "คัดลอก Metadata ID ไปยังคลิปบอร์ดแล้ว",
    "Migration already executed": "ทำการโยกย้ายแล้ว",
    "Min": "ต่ำสุด",
    "Minutes between triggers": "จำนวนนาทีระหว่างทริกเกอร์",
    "minutes, hours, days": "นาที, ชั่วโมง, วัน",
    "Mixed": "ผสม",
    "Model Context Protocol": "Model Context Protocol",
    "Model Context Protocol Configuration": "การกำหนดค่า Model Context Protocol",
    "Monday": "วันจันทร์",
    "month": "เดือน",
    "Month": "เดือน",
    "months": "เดือน",
    "More": "เพิ่มเติม",
    "More Actions": "การดำเนินการเพิ่มเติม",
    "More filters": "ตัวกรองเพิ่มเติม",
    "More Options": "ตัวเลือกเพิ่มเติม",
    "Move to": "ย้ายไปที่",
    "Multi-Select": "เลือกหลายรายการ",
    "Multiple": "หลายรายการ",
    "Must not contain any special characters, cannot contain numbers only": "ต้องไม่มีอักขระพิเศษ ไม่สามารถมีเฉพาะตัวเลข",
    "Must start with a letter": "ต้องเริ่มต้นด้วยตัวอักษร",
    "My email": "อีเมลของฉัน",
    "My issues": "ปัญหาของฉัน",
    "Name cannot be empty": "ชื่อต้องไม่ว่างเปล่า",
    "Name is already taken": "ชื่อนี้ถูกใช้แล้ว",
    "Navigate": "นำทาง",
    "Navigation": "การนำทาง",
    "Network error": "ข้อผิดพลาดเครือข่าย",
    "Never": "ไม่เคย",
    "New column": "คอลัมน์ใหม่",
    "New column created and linked to {label}": "สร้างคอลัมน์ใหม่และเชื่อมโยงกับ {label} แล้ว",
    "New Draft": "แบบร่างใหม่",
    "New Folder": "โฟลเดอร์ใหม่",
    "New Note": "บันทึกใหม่",
    "New Output": "ข้อมูลส่งออกใหม่",
    "New password": "รหัสผ่านใหม่",
    "New password cannot be empty": "รหัสผ่านใหม่ต้องไม่ว่างเปล่า",
    "New Role": "บทบาทใหม่",
    "New version": "เวอร์ชันใหม่",
    "New Workflow": "เวิร์กโฟลว์ใหม่",
    "Next billing date": "วันที่เรียกเก็บเงินครั้งต่อไป",
    "Ninth": "ที่เก้า",
    "No": "ไม่",
    "No access": "ไม่มีสิทธิ์เข้าถึง",
    "No account found": "ไม่พบบัญชี",
    "No API key generated yet": "ยังไม่มีการสร้าง API key",
    "No blocks": "ไม่มีบล็อก",
    "No calendar events found": "ไม่พบเหตุการณ์ในปฏิทิน",
    "No columns available": "ไม่มีคอลัมน์ที่ใช้ได้",
    "No connected account": "ไม่มีบัญชีที่เชื่อมต่อ",
    "No connection yet": "ยังไม่มีการเชื่อมต่อ",
    "No credit card required.": "ไม่ต้องใช้บัตรเครดิต",
    "No custom objects found": "ไม่พบออบเจ็กต์กำหนดเอง",
    "No data": "ไม่มีข้อมูล",
    "No dates": "ไม่มีวันที่",
    "No default domain": "ไม่มีโดเมนเริ่มต้น",
    "No domains": "ไม่มีโดเมน",
    "No draft found": "ไม่พบแบบร่าง",
    "No duplicate found": "ไม่พบรายการซ้ำ",
    "No entity selected": "ไม่ได้เลือกเอนทิตี",
    "No excluded emails": "ไม่มีอีเมลที่ไม่รวม",
    "No fields": "ไม่มีช่อง",
    "No file selected": "ไม่ได้เลือกไฟล์",
    "No files": "ไม่มีไฟล์",
    "No filter": "ไม่มีตัวกรอง",
    "No functions yet": "ยังไม่มีฟังก์ชัน",
    "No hidden fields": "ไม่มีช่องที่ซ่อน",
    "No identity providers": "ไม่มีผู้ให้บริการข้อมูลประจำตัว",
    "No input added yet": "ยังไม่มีการเพิ่มข้อมูลนำเข้า",
    "No integrations": "ไม่มีการเชื่อมต่อ",
    "No invitations yet": "ยังไม่มีคำเชิญ",
    "No items": "ไม่มีรายการ",
    "No label": "ไม่มีป้ายชื่อ",
    "No link": "ไม่มีลิงก์",
    "No links": "ไม่มีลิงก์",
    "No logs": "ไม่มีล็อก",
    "No matches": "ไม่พบที่ตรงกัน",
    "No members": "ไม่มีสมาชิก",
    "No messages": "ไม่มีข้อความ",
    "No node data": "ไม่มีข้อมูลโหนด",
    "No notes": "ไม่มีบันทึก",
    "No notes found": "ไม่พบบันทึก",
    "No object found": "ไม่พบออบเจ็กต์",
    "No objects": "ไม่มีออบเจ็กต์",
    "No options": "ไม่มีตัวเลือก",
    "No output added yet": "ยังไม่มีการเพิ่มข้อมูลส่งออก",
    "No output fields": "ไม่มีช่องข้อมูลส่งออก",
    "No permission": "ไม่มีสิทธิ์",
    "No phone": "ไม่มีโทรศัพท์",
    "No provider": "ไม่มีผู้ให้บริการ",
    "No records": "ไม่มีรายการ",
    "No records found": "ไม่พบรายการ",
    "No relation": "ไม่มีความสัมพันธ์",
    "No results": "ไม่มีผลลัพธ์",
    "No results found": "ไม่พบผลลัพธ์",
    "No role": "ไม่มีบทบาท",
    "No roles": "ไม่มีบทบาท",
    "No runs": "ไม่มีการรัน",
    "No runs found": "ไม่พบการรัน",
    "No selected columns": "ไม่ได้เลือกคอลัมน์",
    "No sort": "ไม่เรียงลำดับ",
    "No SSO configured": "ไม่ได้กำหนดค่า SSO",
    "No standards objects": "ไม่มีออบเจ็กต์มาตรฐาน",
    "No step": "ไม่มีขั้นตอน",
    "No subscription": "ไม่มีการสมัครสมาชิก",
    "No tags": "ไม่มีแท็ก",
    "No tasks": "ไม่มีงาน",
    "No trigger": "ไม่มีทริกเกอร์",
    "No type": "ไม่มีประเภท",
    "No user found": "ไม่พบผู้ใช้",
    "No value": "ไม่มีค่า",
    "No variables": "ไม่มีตัวแปร",
    "No version": "ไม่มีเวอร์ชัน",
    "No view": "ไม่มีมุมมอง",
    "No views": "ไม่มีมุมมอง",
    "No webhook": "ไม่มี webhook",
    "No webhooks": "ไม่มี webhooks",
    "No workflow": "ไม่มีเวิร์กโฟลว์",
    "No workflows": "ไม่มีเวิร์กโฟลว์",
    "No workspace": "ไม่มีพื้นที่ทำงาน",
    "Node deleted": "ลบโหนดแล้ว",
    "Node duplicated": "ทำสำเนาโหนดแล้ว",
    "None": "ไม่มี",
    "Norwegian": "นอร์เวย์",
    "Not a number": "ไม่ใช่ตัวเลข",
    "Not configured": "ไม่ได้กำหนดค่า",
    "Not connected": "ไม่ได้เชื่อมต่อ",
    "Not enabled": "ไม่ได้เปิดใช้งาน",
    "Not found": "ไม่พบ",
    "Not in": "ไม่อยู่ใน",
    "Not matching": "ไม่ตรงกัน",
    "Not selected": "ไม่ได้เลือก",
    "Not set": "ไม่ได้ตั้งค่า",
    "Not started": "ยังไม่เริ่ม",
    "Not synced": "ไม่ได้ซิงค์",
    "Not valid": "ไม่ถูกต้อง",
    "Now": "ตอนนี้",
    "Object": "ออบเจ็กต์",
    "Object created": "สร้างออบเจ็กต์แล้ว",
    "Object creation": "การสร้างออบเจ็กต์",
    "Object deleted": "ลบออบเจ็กต์แล้ว",
    "Object Details": "รายละเอียดออบเจ็กต์",
    "Object is standard": "ออบเจ็กต์เป็นมาตรฐาน",
    "Object label": "ป้ายชื่อออบเจ็กต์",
    "Object not found": "ไม่พบออบเจ็กต์",
    "Object updated": "อัปเดตออบเจ็กต์แล้ว",
    "Off": "ปิด",
    "OK": "ตกลง",
    "Old password": "รหัสผ่านเก่า",
    "Old password cannot be empty": "รหัสผ่านเก่าต้องไม่ว่างเปล่า",
    "On": "เปิด",
    "Once": "ครั้งเดียว",
    "Only 26 letters are allowed for now. You can request new alphabets by reaching out via Github or Discord.": "ปัจจุบันอนุญาตเฉพาะ 26 ตัวอักษร คุณสามารถขออักษรใหม่ได้โดยติดต่อผ่าน Github หรือ Discord",
    "Only HTTPS URLs are accepted": "รับเฉพาะ URL แบบ HTTPS เท่านั้น",
    "Only members with this domain will be allowed to sign-in": "เฉพาะสมาชิกที่มีโดเมนนี้เท่านั้นที่จะสามารถเข้าสู่ระบบได้",
    "Only you can see this": "เห็นได้เฉพาะคุณ",
    "Open": "เปิด",
    "Open calendar settings": "เปิดการตั้งค่าปฏิทิน",
    "Open command menu": "เปิดเมนูคำสั่ง",
    "Open data": "ข้อมูลเปิด",
    "Open object settings": "เปิดการตั้งค่าออบเจ็กต์",
    "Open redirect URL": "URL เปลี่ยนเส้นทางสำหรับการเปิด",
    "Open the Developer Panel": "เปิดแผงนักพัฒนา",
    "Opened": "เปิดแล้ว",
    "Operating System": "ระบบปฏิบัติการ",
    "or": "หรือ",
    "Or": "หรือ",
    "or choose from": "หรือเลือกจาก",
    "Or, create a new API key": "หรือสร้าง API key ใหม่",
    "Organization": "องค์กร",
    "Organization plan": "แผนองค์กร",
    "Other": "อื่นๆ",
    "Out of sync": "ไม่ซิงค์",
    "Out of Sync": "ไม่ซิงค์",
    "Output": "ข้อมูลส่งออก",
    "Output Field": "ช่องข้อมูลส่งออก",
    "Output Field Name": "ชื่อช่องข้อมูลส่งออก",
    "Output Fields": "ช่องข้อมูลส่งออก",
    "Output is required": "ต้องมีข้อมูลส่งออก",
    "Override": "แทนที่",
    "Override removed": "ลบการแทนที่แล้ว",
    "Overwrite": "เขียนทับ",
    "Page not found": "ไม่พบหน้านี้",
    "Paid": "จ่ายแล้ว",
    "Parameter": "พารามิเตอร์",
    "Parameters": "พารามิเตอร์",
    "Partner": "พันธมิตร",
    "Partners": "พันธมิตร",
    "Passport": "พาสปอร์ต",
    "Password must contain at least 8 characters": "รหัสผ่านต้องมีอย่างน้อย 8 ตัวอักษร",
    "Password Reset": "รีเซ็ตรหัสผ่าน",
    "Password successfully changed": "เปลี่ยนรหัสผ่านสำเร็จแล้ว",
    "Passwords do not match": "รหัสผ่านไม่ตรงกัน",
    "Past due": "เกินกำหนด",
    "Pay": "จ่าย",
    "Payment failed": "การชำระเงินล้มเหลว",
    "Payment method": "วิธีการชำระเงิน",
    "Payment pending": "รอการชำระเงิน",
    "Payments": "การชำระเงิน",
    "Pending": "รอดำเนินการ",
    "Pending invitation": "คำเชิญที่รอดำเนินการ",
    "Percentage": "เปอร์เซ็นต์",
    "Performance": "ประสิทธิภาพ",
    "Permanently deleted": "ลบถาวรแล้ว",
    "Permanently delete this record": "ลบรายการนี้ถาวร",
    "Phone": "โทรศัพท์",
    "Phone number": "หมายเลขโทรศัพท์",
    "Placeholder": "ตัวยึดตำแหน่ง",
    "Plan": "แผน",
    "Please activate 2FA before upgrading": "กรุณาเปิดใช้งาน 2FA ก่อนอัพเกรด",
    "Please check your inbox": "กรุณาตรวจสอบกล่องจดหมายของคุณ",
    "Please check your inbox.": "กรุณาตรวจสอบกล่องจดหมายของคุณ",
    "Please enter a valid email": "กรุณาป้อนอีเมลที่ถูกต้อง",
    "Please enter a valid phone number": "กรุณาป้อนหมายเลขโทรศัพท์ที่ถูกต้อง",
    "Please enter a valid URL": "กรุณาป้อน URL ที่ถูกต้อง",
    "Please fill in all fields": "กรุณากรอกข้อมูลให้ครบทุกช่อง",
    "Please provide a label": "กรุณาระบุป้ายชื่อ",
    "Please provide a name": "กรุณาระบุชื่อ",
    "Please provide a password": "กรุณาระบุรหัสผ่าน",
    "Please provide a role": "กรุณาระบุบทบาท",
    "Please provide a title": "กรุณาระบุชื่อเรื่อง",
    "Please provide a type": "กรุณาระบุประเภท",
    "Please provide a valid email": "กรุณาระบุอีเมลที่ถูกต้อง",
    "Please provide a valid URL": "กรุณาระบุ URL ที่ถูกต้อง",
    "Please provide an email": "กรุณาระบุอีเมล",
    "Please provide an name": "กรุณาระบุชื่อ",
    "Please select a field": "กรุณาเลือกช่อง",
    "Please select a file": "กรุณาเลือกไฟล์",
    "Please select a role": "กรุณาเลือกบทบาท",
    "Please select a type": "กรุณาเลือกประเภท",
    "Please select an object": "กรุณาเลือกออบเจ็กต์",
    "Please type": "กรุณาพิมพ์",
    "Please upload a file": "กรุณาอัปโหลดไฟล์",
    "Please wait a moment": "กรุณารอสักครู่",
    "Please wait...": "กรุณารอ...",
    "Polish": "โปแลนด์",
    "Portuguese": "โปรตุเกส",
    "Position": "ตำแหน่ง",
    "Postal code": "รหัสไปรษณีย์",
    "Powered by": "ขับเคลื่อนโดย",
    "Preferences": "การตั้งค่า",
    "Prepend": "เพิ่มต้น",
    "Preview": "แสดงตัวอย่าง",
    "Previous": "ก่อนหน้า",
    "Price": "ราคา",
    "Primary": "หลัก",
    "Primary Language": "ภาษาหลัก",
    "Print": "พิมพ์",
    "Privacy": "ความเป็นส่วนตัว",
    "Privacy Policy": "นโยบายความเป็นส่วนตัว",
    "Private": "ส่วนตัว",
    "Processing": "กำลังประมวลผล",
    "Product": "ผลิตภัณฑ์",
    "Products": "ผลิตภัณฑ์",
    "Profiler": "ตัววิเคราะห์",
    "Progress": "ความคืบหน้า",
    "Protocol": "โปรโตคอล",
    "Provide instructions": "ให้คำแนะนำ",
    "Provider": "ผู้ให้บริการ",
    "Pseudo": "หลอก",
    "Public": "สาธารณะ",
    "Public domains": "โดเมนสาธารณะ",
    "Public link": "ลิงก์สาธารณะ",
    "Publish": "เผยแพร่",
    "Published": "เผยแพร่แล้ว",
    "Pull": "ดึง",
    "Push": "พุช",
    "QR Code": "คิวอาร์โค้ด",
    "Quality": "คุณภาพ",
    "Query": "คิวรี",
    "Question": "คำถาม",
    "Questions": "คำถาม",
    "Queue": "คิว",
    "Quick actions": "การดำเนินการด่วน",
    "Quick Actions": "การดำเนินการด่วน",
    "Quota": "โควตา",
    "Radian": "เรเดียน",
    "Rate": "อัตรา",
    "Rating": "การให้คะแนน",
    "Ratings": "การให้คะแนน",
    "Raw JSON": "JSON ดิบ",
    "Re-send invitation": "ส่งคำเชิญอีกครั้ง",
    "Re-send verification email": "ส่งอีเมลยืนยันอีกครั้ง",
    "Re-sync": "ซิงค์อีกครั้ง",
    "Reactivate": "เปิดใช้งานอีกครั้ง",
    "Read": "อ่าน",
    "Read access": "สิทธิ์อ่าน",
    "Read more": "อ่านเพิ่มเติม",
    "Read only": "อ่านอย่างเดียว",
    "Read permissions": "สิทธิ์การอ่าน",
    "Readable": "อ่านได้",
    "Reason": "เหตุผล",
    "Reasons": "เหตุผล",
    "Rebuild": "สร้างใหม่",
    "Receive": "รับ",
    "Received": "รับแล้ว",
    "Recent": "ล่าสุด",
    "Recently": "เร็วๆ นี้",
    "Recently added": "เพิ่มล่าสุด",
    "Recently created": "สร้างล่าสุด",
    "Recently updated": "อัปเดตล่าสุด",
    "Recently viewed": "ดูล่าสุด",
    "Recipient": "ผู้รับ",
    "Recipients": "ผู้รับ",
    "Recommended": "แนะนำ",
    "Reconnect": "เชื่อมต่อใหม่",
    "Record": "บันทึก",
    "Record created": "สร้างรายการแล้ว",
    "Record deleted": "ลบรายการแล้ว",
    "Record ID": "ID รายการ",
    "Record not found": "ไม่พบรายการ",
    "Record updated": "อัปเดตรายการแล้ว",
    "Records": "รายการ",
    "Records found": "พบรายการ",
    "Recurring": "เกิดซ้ำ",
    "Redirect": "เปลี่ยนเส้นทาง",
    "Redirect URI": "URI เปลี่ยนเส้นทาง",
    "Redo": "ทำซ้ำ",
    "Reduce": "ลดรูป",
    "Reference": "อ้างอิง",
    "References": "อ้างอิง",
    "Referrer": "ผู้อ้างอิง",
    "Refresh": "รีเฟรช",
    "Refresh rate": "อัตรารีเฟรช",
    "Refreshed": "รีเฟรชแล้ว",
    "Refreshing": "กำลังรีเฟรช",
    "Regenerate": "สร้างใหม่",
    "Regenerate API key": "สร้าง API key ใหม่",
    "Regenerate key": "สร้างคีย์ใหม่",
    "Region": "ภูมิภาค",
    "Regions": "ภูมิภาค",
    "Register": "ลงทะเบียน",
    "Registration": "การลงทะเบียน",
    "Relation": "ความสัมพันธ์",
    "Relations": "ความสัมพันธ์",
    "Relationship": "ความสัมพันธ์",
    "Relationships": "ความสัมพันธ์",
    "Release": "เผยแพร่",
    "Releases": "การเผยแพร่",
    "Reload": "โหลดใหม่",
    "Reload page": "โหลดหน้าใหม่",
    "Remember me": "จำฉันไว้",
    "Remove": "ลบ",
    "Remove all": "ลบทั้งหมด",
    "Remove filter": "ลบตัวกรอง",
    "Remove from blocklist": "ลบออกจากรายการบล็อก",
    "Remove from Favorite": "ลบออกจากรายการโปรด",
    "Remove from favorites": "ลบออกจากรายการโปรด",
    "Remove logo": "ลบโลโก้",
    "Remove member": "ลบสมาชิก",
    "Remove sort": "ลบการเรียงลำดับ",
    "Removed": "ลบแล้ว",
    "Rename": "เปลี่ยนชื่อ",
    "Rename field": "เปลี่ยนชื่อช่อง",
    "Rename view": "เปลี่ยนชื่อมุมมอง",
    "Repeat": "ทำซ้ำ",
    "Repeat password": "ทำซ้ำรหัสผ่าน",
    "Replace": "แทนที่",
    "Replaced": "แทนที่แล้ว",
    "Reply": "ตอบกลับ",
    "Reply to": "ตอบกลับไปยัง",
    "Report": "รายงาน",
    "Report a bug": "รายงานบั๊ก",
    "Reported": "รายงานแล้ว",
    "Reports": "รายงาน",
    "Repository": "รีพอสิทอรี",
    "Request": "คำขอ",
    "Request access": "ขอสิทธิ์เข้าถึง",
    "Request failed": "คำขอล้มเหลว",
    "Request timeout": "คำขอหมดเวลา",
    "Requested": "ขอแล้ว",
    "Requests": "คำขอ",
    "Required": "จำเป็น",
    "Required field": "ช่องที่จำเป็น",
    "Resend": "ส่งอีกครั้ง",
    "Resend email": "ส่งอีเมลอีกครั้ง",
    "Resend invitation": "ส่งคำเชิญอีกครั้ง",
    "Reset": "รีเซ็ต",
    "Reset all": "รีเซ็ตทั้งหมด",
    "Reset filters": "รีเซ็ตตัวกรอง",
    "Reset password": "รีเซ็ตรหัสผ่าน",
    "Reset Password": "รีเซ็ตรหัสผ่าน",
    "Resetting": "กำลังรีเซ็ต",
    "Resize": "ปรับขนาด",
    "Resolution": "ความละเอียด",
    "Resource": "ทรัพยากร",
    "Resources": "ทรัพยากร",
    "Response": "การตอบกลับ",
    "Response time": "เวลาตอบสนอง",
    "Responses": "การตอบกลับ",
    "Restart": "เริ่มใหม่",
    "Restore": "กู้คืน",
    "Restore all": "กู้คืนทั้งหมด",
    "Restore records": "กู้คืนรายการ",
    "Restored": "กู้คืนแล้ว",
    "Restrict": "จำกัด",
    "Restricted": "จำกัด",
    "Result": "ผลลัพธ์",
    "Results": "ผลลัพธ์",
    "Resume": "ดำเนินการต่อ",
    "Retry": "ลองใหม่",
    "Return": "กลับ",
    "Revenue": "รายได้",
    "Reverse": "กลับด้าน",
    "Review": "ตรวจทาน",
    "Reviewed": "ตรวจทานแล้ว",
    "Reviewer": "ผู้ตรวจทาน",
    "Reviewers": "ผู้ตรวจทาน",
    "Reviews": "การตรวจทาน",
    "Revoke": "เพิกถอน",
    "Revoked": "เพิกถอนแล้ว",
    "Rich Text": "ข้อความแบบริช",
    "Right": "ขวา",
    "Rights": "สิทธิ์",
    "Role": "บทบาท",
    "Role created": "สร้างบทบาทแล้ว",
    "Role deleted": "ลบบทบาทแล้ว",
    "Role name": "ชื่อบทบาท",
    "Role updated": "อัปเดตบทบาทแล้ว",
    "Roles": "บทบาท",
    "Roles - Settings": "บทบาท - การตั้งค่า",
    "Romanian": "โรมาเนีย",
    "Root": "รูท",
    "Rotate": "หมุน",
    "Route": "เส้นทาง",
    "Router": "เราเตอร์",
    "Routes": "เส้นทาง",
    "Row": "แถว",
    "Rows": "แถว",
    "Run": "รัน",
    "Run workflow": "รันเวิร์กโฟลว์",
    "Running": "กำลังรัน",
    "Runs": "การรัน",
    "Russian": "รัสเซีย",
}

def translate_advanced(msgid):
    """Advanced translation with more patterns"""

    if not msgid or msgid == "":
        return None

    # Direct lookup
    if msgid in ADVANCED_TRANSLATIONS:
        return ADVANCED_TRANSLATIONS[msgid]

    # Pattern: "Destroy {something}"
    if msgid.startswith("Destroy {") and msgid.endswith("}"):
        return msgid.replace("Destroy ", "ทำลาย")

    # Pattern: "Don't ..."
    if msgid.startswith("Don't "):
        # Special cases handled in dict
        pass

    # Pattern: "Enter in <0>...</0> format"
    if msgid.startswith("Enter in <0>") and "format" in msgid:
        return msgid.replace("Enter in ", "ป้อนใน").replace(" format", " รูปแบบ")

    # Pattern: "Enjoy a {something}-days free trial"
    if "days free trial" in msgid:
        return msgid.replace(" free trial", " ทดลองใช้ฟรี").replace("Enjoy a ", "ทดลองใช้ฟรี")

    # Pattern: "Expires in {something}"
    if msgid.startswith("Expires in {") and msgid.endswith("}"):
        return msgid.replace("Expires in ", "หมดอายุใน ")

    # Pattern: "In {something}"
    if msgid.startswith("In {") and msgid.endswith("}"):
        return msgid.replace("In ", "ใน ")

    # Pattern: "Failed to upload file: {something}"
    if msgid.startswith("Failed to upload file:"):
        return msgid.replace("Failed to upload file:", "อัปโหลดไฟล์ล้มเหลว:")

    # Pattern: "Join {something} team"
    if msgid.startswith("Join {") and msgid.endswith(" team"):
        return msgid.replace("Join ", "เข้าร่วมทีม ")

    # Pattern: "Last message {something}"
    if msgid.startswith("Last message {") and msgid.endswith("}"):
        return msgid.replace("Last message ", "ข้อความล่าสุด ")

    # Pattern: "Leave blank if you don't need ..."
    if msgid.startswith("Leave blank if you don't need"):
        return msgid.replace("Leave blank if you don't need", "เว้นว่างไว้หากคุณไม่ต้องการ")

    # Pattern: "Look up ..."
    if msgid.startswith("Look up"):
        return msgid.replace("Look up", "ค้นหา")

    # Pattern: "Manage ..."
    if msgid.startswith("Manage ") and msgid not in ADVANCED_TRANSLATIONS:
        rest = msgid[7:]
        # Try to translate the rest
        if rest == "favorite":
            return "จัดการรายการโปรด"
        # Add generic translation
        return f"จัดการ{rest}"

    # Pattern: "New column created and linked to {something}"
    if msgid.startswith("New column created and linked to"):
        return msgid.replace("New column created and linked to", "สร้างคอลัมน์ใหม่และเชื่อมโยงกับ")

    # Pattern: "Max import capacity: {something}"
    if msgid.startswith("Max import capacity:"):
        return msgid.replace("Max import capacity:", "ความจุการนำเข้าสูงสุด:").replace(" records", " รายการ").replace("Otherwise, consider splitting your file or using the API.", "หรือพิจารณาแบ่งไฟล์หรือใช้ API")

    # Pattern: "No {something}"
    if msgid.startswith("No ") and msgid not in ADVANCED_TRANSLATIONS:
        rest = msgid[3:]
        if rest in ["access", "accounts", "data", "results", "permission"]:
            trans = ADVANCED_TRANSLATIONS.get(f"No {rest}")
            if trans:
                return trans
        # Generic "No X" pattern
        return f"ไม่มี{rest}"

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
                    translation = translate_advanced(msgid)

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
