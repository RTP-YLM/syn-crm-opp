#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Final comprehensive translation for Twenty Server i18n - Round 3
This includes ALL remaining translations
"""

import re
import sys

# Set encoding for Windows console
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

# Comprehensive final translations dictionary
FINAL_TRANSLATIONS = {
    # Validation messages - Invalid
    "Invalid minute value. Should be integer between 0 and 59": "ค่านาทีไม่ถูกต้อง ควรเป็นจำนวนเต็มระหว่าง 0 ถึง 59",
    "Invalid minute value. Should be integer greater than 1": "ค่านาทีไม่ถูกต้อง ควรเป็นจำนวนเต็มมากกว่า 1",
    "Invalid morph relation input": "ข้อมูลนำเข้าความสัมพันธ์ morph ไม่ถูกต้อง",
    "Invalid relation creation payload": "ข้อมูล payload การสร้างความสัมพันธ์ไม่ถูกต้อง",
    "Invalid setting type provided in cron trigger": "ประเภทการตั้งค่าที่ให้ไว้ใน cron trigger ไม่ถูกต้อง",
    "Invalid trigger type for enabling workflow trigger": "ประเภททริกเกอร์สำหรับเปิดใช้งานเวิร์กโฟลว์ทริกเกอร์ไม่ถูกต้อง",
    "Invalid verification code. Please try again.": "รหัสยืนยันไม่ถูกต้อง กรุณาลองอีกครั้ง",
    "Invalid view sort data": "ข้อมูลการเรียงลำดับมุมมองไม่ถูกต้อง",

    # Boolean flags - "Is ..."
    "Is canceled": "ถูกยกเลิก",
    "Is Contact Auto Creation Enabled": "เปิดใช้การสร้างผู้ติดต่ออัตโนมัติ",
    "Is Full Day": "เต็มวัน",
    "Is Organizer": "เป็นผู้จัด",
    "Is Sent Folder": "เป็นโฟลเดอร์ส่ง",
    "Is Sync Enabled": "เปิดใช้การซิงค์",
    "Is Synced": "ซิงค์แล้ว",

    # Job and Team
    "Job Title": "ตำแหน่งงาน",
    "Join your team on Twenty": "เข้าร่วมทีมของคุณบน Twenty",

    # JSON and technical
    "JSON object containing custom connection parameters": "ออบเจ็กต์ JSON ที่มีพารามิเตอร์การเชื่อมต่อกำหนดเอง",
    "Json object to provide steps": "ออบเจ็กต์ JSON เพื่อระบุขั้นตอน",
    "Json object to provide trigger": "ออบเจ็กต์ JSON เพื่อระบุทริกเกอร์",
    "Json value for event details": "ค่า JSON สำหรับรายละเอียดเหตุการณ์",

    # Label validation
    "Label is required": "ต้องระบุป้ายกำกับ",
    "Label must not be empty": "ป้ายกำกับต้องไม่ว่างเปล่า",
    "Label must not contain a comma": "ป้ายกำกับต้องไม่มีเครื่องหมายจุลภาค",

    # Last sync and updates
    "Last published Version Id": "ไอดีเวอร์ชันที่เผยแพร่ล่าสุด",
    "Last sync cursor": "เคอร์เซอร์ซิงค์ครั้งล่าสุด",
    "Last sync date": "วันที่ซิงค์ครั้งล่าสุด",
    "Last time the record was changed": "ครั้งล่าสุดที่รายการถูกเปลี่ยนแปลง",
    "Last update": "อัปเดตล่าสุด",

    # Linked records
    "Linked Object Metadata Id": "ไอดีข้อมูลเมตาออบเจ็กต์ที่เชื่อมโยง",
    "Linked Record cached name": "ชื่อแคชของรายการที่เชื่อมโยง",
    "Linked Record id": "ไอดีรายการที่เชื่อมโยง",
    "Linkedin": "LinkedIn",

    # Lists and operators
    "List of opportunities for which that person is the point of contact": "รายการโอกาสที่บุคคลนั้นเป็นจุดติดต่อ",
    "Logical Operator": "ตัวดำเนินการเชิงตรรกะ",
    "Logical operator for the filter group": "ตัวดำเนินการเชิงตรรกะสำหรับกลุ่มตัวกรอง",

    # Maximum limits
    "Meet Link": "ลิงก์ Meet",

    # Message Channel
    "Message Channel Association": "การเชื่อมโยงช่องทางข้อความ",
    "Message Channel Id": "ไอดีช่องทางข้อความ",
    "Message Channel Message Association": "การเชื่อมโยงข้อความช่องทางข้อความ",
    "Message Channel Message Associations": "การเชื่อมโยงข้อความช่องทางข้อความ",
    "Message External Id": "ไอดีภายนอกข้อความ",
    "Message Folder": "โฟลเดอร์ข้อความ",
    "Message Folders": "โฟลเดอร์ข้อความ",
    "Message Id": "ไอดีข้อความ",
    "Message id from the message header": "ไอดีข้อความจากหัวข้อข้อความ",
    "Message id from the messaging provider": "ไอดีข้อความจากผู้ให้บริการข้อความ",
    "Message Synced with a Message Channel": "ข้อความที่ซิงค์กับช่องทางข้อความ",
    "Message Thread Id": "ไอดีกระทู้ข้อความ",
    "Messages from the channel.": "ข้อความจากช่องทาง",
    "Messages from the thread.": "ข้อความจากกระทู้",
    "Messaging provider access token": "โทเค็นการเข้าถึงผู้ให้บริการข้อความ",
    "Messaging provider refresh token": "โทเค็นรีเฟรชผู้ให้บริการข้อความ",

    # Morph relation
    "Morph relation creation payloads must have the same relation type": "Payload การสร้างความสัมพันธ์ morph ต้องมีประเภทความสัมพันธ์เดียวกัน",
    "Morph relation creation payloads must only contain relation to other object metadata": "Payload การสร้างความสัมพันธ์ morph ต้องมีเฉพาะความสัมพันธ์กับข้อมูลเมตาออบเจ็กต์อื่น",
    "Morph relation creation payloads must only contain relation to the same object metadata": "Payload การสร้างความสัมพันธ์ morph ต้องมีเฉพาะความสัมพันธ์กับข้อมูลเมตาออบเจ็กต์เดียวกัน",
    "Morph relation fields are disabled for your workspace": "ช่องความสัมพันธ์ morph ถูกปิดใช้งานสำหรับพื้นที่ทำงานของคุณ",

    # Multi-select
    "Multi-select field default value must be an array": "ค่าเริ่มต้นช่องเลือกหลายรายการต้องเป็นอาร์เรย์",

    # Name validation
    "Name is not available, it may be duplicating another field's name.": "ชื่อไม่พร้อมใช้งาน อาจจะซ้ำกับชื่อช่องอื่น",
    "Name is not valid: it must start with lowercase letter and contain only alphanumeric letters": "ชื่อไม่ถูกต้อง: ต้องเริ่มต้นด้วยตัวอักษรพิมพ์เล็กและมีเฉพาะตัวอักษรและตัวเลข",
    "Name is too long": "ชื่อยาวเกินไป",
    "Name is too long: it exceeds the 63 characters limit.": "ชื่อยาวเกินไป: เกินขีดจำกัด 63 ตัวอักษร",
    "Name is too short": "ชื่อสั้นเกินไป",
    "Name of the favorite folder": "ชื่อโฟลเดอร์โปรด",
    "Name of the workflow run": "ชื่อการรันเวิร์กโฟลว์",
    "Name should be in camelCase": "ชื่อควรอยู่ในรูปแบบ camelCase",
    "Names are not synced with labels": "ชื่อไม่ซิงค์กับป้ายกำกับ",

    # No ... provided errors
    "No event name provided in database event trigger": "ไม่ได้ระบุชื่อเหตุการณ์ในทริกเกอร์เหตุการณ์ฐานข้อมูล",
    "No input provided in form step": "ไม่ได้ระบุข้อมูลนำเข้าในขั้นตอนฟอร์ม",
    "No pattern provided in CUSTOM cron trigger": "ไม่ได้ระบุรูปแบบใน cron trigger แบบกำหนดเอง",
    "No schedule provided in cron trigger": "ไม่ได้ระบุตารางเวลาใน cron trigger",
    "No setting type provided in cron trigger": "ไม่ได้ระบุประเภทการตั้งค่าใน cron trigger",
    "No steps provided in workflow version": "ไม่ได้ระบุขั้นตอนในเวอร์ชันเวิร์กโฟลว์",
    "No trigger type provided": "ไม่ได้ระบุประเภททริกเกอร์",

    # Note-related
    "Note attachments": "ไฟล์แนบบันทึก",
    "Note record position": "ตำแหน่งรายการบันทึก",
    "Note targets": "เป้าหมายบันทึก",
    "Note title": "หัวข้อบันทึก",
    "Notes tied to the company": "บันทึกที่เชื่อมโยงกับบริษัท",
    "Notes tied to the contact": "บันทึกที่เชื่อมโยงกับผู้ติดต่อ",
    "Notes tied to the opportunity": "บันทึกที่เชื่อมโยงกับโอกาส",
    "NoteTarget company": "บริษัทเป้าหมายบันทึก",
    "NoteTarget note": "บันทึกเป้าหมายบันทึก",
    "NoteTarget opportunity": "โอกาสเป้าหมายบันทึก",
    "NoteTarget person": "บุคคลเป้าหมายบันทึก",

    # Numbers and counts
    "Number of employees in the company": "จำนวนพนักงานในบริษัท",

    # Object-related
    "Object label is too long": "ป้ายกำกับออบเจ็กต์ยาวเกินไป",
    "Object label is too short": "ป้ายกำกับออบเจ็กต์สั้นเกินไป",
    "Object related to field to delete not found": "ไม่พบออบเจ็กต์ที่เกี่ยวข้องกับช่องที่จะลบ",
    "Object related to field to update not found": "ไม่พบออบเจ็กต์ที่เกี่ยวข้องกับช่องที่จะอัปเดต",

    # kanban field
    "kanbanfieldMetadataId": "kanbanfieldMetadataId",

    # One-to-one, One-to-many, Many-to-one relation
    "ONE_TO_ONE relation on standard object is not supported": "ไม่รองรับความสัมพันธ์ ONE_TO_ONE บนออบเจ็กต์มาตรฐาน",
    "One to Many relation payload requires 'objectName'": "Payload ความสัมพันธ์ One to Many ต้องระบุ 'objectName'",
    "One to One relation payload requires 'objectName'": "Payload ความสัมพันธ์ One to One ต้องระบุ 'objectName'",

    # Only ... errors
    "Only custom objects can be deleted": "สามารถลบได้เฉพาะออบเจ็กต์กำหนดเอง",
    "Only fields with type SELECT or MULTI_SELECT can have options": "เฉพาะช่องที่มีประเภท SELECT หรือ MULTI_SELECT เท่านั้นที่สามารถมีตัวเลือก",
    "Only remote fields can have availableSyncedOnDate setting": "เฉพาะช่องระยะไกลเท่านั้นที่สามารถมีการตั้งค่า availableSyncedOnDate",
    "Only remote objects can have availableSyncedOn": "เฉพาะออบเจ็กต์ระยะไกลเท่านั้นที่สามารถมี availableSyncedOn",

    # Opportunities
    "Opportunities linked to the company": "โอกาสที่เชื่อมโยงกับบริษัท",
    "Opportunities tied to the {label}": "โอกาสที่เชื่อมโยงกับ{label}",

    # Options
    "Option cannot be empty": "ตัวเลือกต้องไม่ว่างเปล่า",
    "Option color should be a valid hex color": "สีตัวเลือกควรเป็นรหัสสี hex ที่ถูกต้อง",
    "Option ID not found": "ไม่พบไอดีตัวเลือก",
    "Option label cannot be empty": "ป้ายกำกับตัวเลือกต้องไม่ว่างเปล่า",
    "Option label is required": "ต้องระบุป้ายกำกับตัวเลือก",
    "Option value cannot be empty": "ค่าตัวเลือกต้องไม่ว่างเปล่า",
    "Options are only applicable to SELECT and MULTI_SELECT fields": "ตัวเลือกใช้ได้เฉพาะกับช่อง SELECT และ MULTI_SELECT",

    # Organizer
    "Organizer display name": "ชื่อที่แสดงของผู้จัด",

    # Output schema
    "Output schema for AI agent": "สคีมาเอาต์พุตสำหรับเอเจนต์ AI",

    # Owner
    "Owner for companies": "เจ้าของสำหรับบริษัท",

    # Page Info
    "Page Info": "ข้อมูลหน้า",

    # Participant
    "Participant display name": "ชื่อที่แสดงของผู้เข้าร่วม",

    # Password
    "Password has been successfully updated": "อัปเดตรหัสผ่านสำเร็จแล้ว",
    "Password reset": "รีเซ็ตรหัสผ่าน",
    "Password Reset Link": "ลิงก์รีเซ็ตรหัสผ่าน",
    "Passwords do not match": "รหัสผ่านไม่ตรงกัน",

    # People
    "People": "บุคคล",
    "People linked to the company": "บุคคลที่เชื่อมโยงกับบริษัท",

    # Person-related
    "Person avatar URL": "URL รูปโปรไฟล์ของบุคคล",
    "Person LinkedIn account": "บัญชี LinkedIn ของบุคคล",
    "Person Phone": "โทรศัพท์ของบุคคล",
    "Person X Account": "บัญชี X ของบุคคล",

    # Phone
    "Phone Calling Code": "รหัสโทรออก",

    # Picture
    "Picture": "รูปภาพ",

    # Please try ... messages
    "Please check your email and follow the link to verify your email address.": "กรุณาตรวจสอบอีเมลของคุณและคลิกลิงก์เพื่อยืนยันที่อยู่อีเมลของคุณ",
    "Please provide a valid email address": "กรุณาระบุที่อยู่อีเมลที่ถูกต้อง",
    "Please provide a valid phone number": "กรุณาระบุหมายเลขโทรศัพท์ที่ถูกต้อง",

    # Point of contact
    "Point of contact for opportunities": "จุดติดต่อสำหรับโอกาส",

    # Position
    "Position in the workspace member table": "ตำแหน่งในตารางสมาชิกพื้นที่ทำงาน",

    # Provider
    "Provider account ID": "ไอดีบัญชีผู้ให้บริการ",

    # Published/Publish
    "Published version": "เวอร์ชันที่เผยแพร่",
    "Published Version Step": "ขั้นตอนเวอร์ชันที่เผยแพร่",

    # Query
    "Query body": "เนื้อหาคิวรี",
    "Query execution time": "เวลาดำเนินการคิวรี",

    # Read-only
    "Read-only field": "ช่องอ่านอย่างเดียว",

    # Recurrence
    "Recurrence": "การเกิดซ้ำ",

    # Record
    "Record not found": "ไม่พบรายการ",
    "Record Position": "ตำแหน่งรายการ",

    # Refresh Token Expires At
    "Refresh Token Expires At": "โทเค็นรีเฟรชหมดอายุเมื่อ",

    # Relation
    "Relation cannot be deleted because it is used in other objects": "ไม่สามารถลบความสัมพันธ์ได้เนื่องจากถูกใช้ในออบเจ็กต์อื่น",
    "Relation Definition": "คำจำกัดความความสัมพันธ์",
    "Relation field metadata foreign object metadata not found": "ไม่พบข้อมูลเมตาออบเจ็กต์ต่างประเทศของข้อมูลเมตาช่องความสัมพันธ์",
    "Relation metadata id is required for ONE_TO_MANY relations": "ต้องระบุไอดีข้อมูลเมตาความสัมพันธ์สำหรับความสัมพันธ์ ONE_TO_MANY",

    # Remote
    "Remote creation forbidden": "ห้ามสร้างระยะไกล",
    "Remote field metadata cannot be created or updated": "ไม่สามารถสร้างหรืออัปเดตข้อมูลเมตาช่องระยะไกลได้",
    "Remote object cannot be activated": "ไม่สามารถเปิดใช้งานออบเจ็กต์ระยะไกลได้",
    "Remote object cannot be deactivated": "ไม่สามารถปิดใช้งานออบเจ็กต์ระยะไกลได้",
    "Remote object metadata cannot be created or updated": "ไม่สามารถสร้างหรืออัปเดตข้อมูลเมตาออบเจ็กต์ระยะไกลได้",
    "Remote Server": "เซิร์ฟเวอร์ระยะไกล",
    "Remote table cannot be deleted": "ไม่สามารถลบตารางระยะไกลได้",

    # Required
    "Required field": "ช่องที่จำเป็น",

    # Response
    "Response from AI agent": "การตอบกลับจากเอเจนต์ AI",

    # Role
    "Role ID": "ไอดีบทบาท",
    "Role not found": "ไม่พบบทบาท",

    # Run
    "Run ended at": "การรันสิ้นสุดเมื่อ",
    "Run finished at": "การรันเสร็จสิ้นเมื่อ",
    "Run ID": "ไอดีการรัน",
    "Run output": "เอาต์พุตการรัน",
    "Run started at": "การรันเริ่มเมื่อ",
    "Run Status": "สถานะการรัน",

    # Scope
    "Scopes for which the token is valid": "ขอบเขตที่โทเค็นถูกต้อง",

    # Search
    "Search by name, email or company": "ค้นหาโดยชื่อ, อีเมล หรือบริษัท",
    "Search fields": "ค้นหาช่อง",

    # Select
    "Select field default value must be a valid option value": "ค่าเริ่มต้นช่องเลือกต้องเป็นค่าตัวเลือกที่ถูกต้อง",

    # Sent
    "Sent at": "ส่งเมื่อ",

    # Server
    "Server field metadata foreign object metadata not found": "ไม่พบข้อมูลเมตาออบเจ็กต์ต่างประเทศของข้อมูลเมตาช่องเซิร์ฟเวอร์",

    # Settings
    "Settings for the custom trigger": "การตั้งค่าสำหรับทริกเกอร์กำหนดเอง",
    "Settings for the database event trigger": "การตั้งค่าสำหรับทริกเกอร์เหตุการณ์ฐานข้อมูล",
    "Settings for the form trigger": "การตั้งค่าสำหรับทริกเกอร์ฟอร์ม",
    "Settings for the manual trigger": "การตั้งค่าสำหรับทริกเกอร์แบบแมนนวล",

    # Should
    "Should not be empty": "ไม่ควรว่างเปล่า",

    # Sign in/Sign up
    "Sign In": "เข้าสู่ระบบ",
    "Sign in to continue to": "เข้าสู่ระบบเพื่อดำเนินการต่อไปยัง",
    "Sign Up": "ลงทะเบียน",

    # Simple field
    "Simple field": "ช่องธรรมดา",

    # Stage
    "Stage ID": "ไอดีขั้นตอน",
    "Stage of the opportunity": "ขั้นตอนของโอกาส",

    # Standard
    "Standard field cannot be activated or deactivated": "ไม่สามารถเปิดหรือปิดใช้งานช่องมาตรฐานได้",
    "Standard field metadata cannot be created or updated": "ไม่สามารถสร้างหรืออัปเดตข้อมูลเมตาช่องมาตรฐานได้",
    "Standard fields cannot be deleted": "ไม่สามารถลบช่องมาตรฐานได้",
    "Standard object cannot be deleted": "ไม่สามารถลบออบเจ็กต์มาตรฐานได้",
    "Standard object metadata cannot be created or updated": "ไม่สามารถสร้างหรืออัปเดตข้อมูลเมตาออบเจ็กต์มาตรฐานได้",
    "Standard relation field metadata cannot be created or updated": "ไม่สามารถสร้างหรืออัปเดตข้อมูลเมตาช่องความสัมพันธ์มาตรฐานได้",

    # Started
    "Started by": "เริ่มโดย",

    # State
    "State/Region": "รัฐ/ภูมิภาค",

    # Status
    "Status of the opportunity": "สถานะของโอกาส",
    "Status of the task": "สถานะของงาน",

    # Step
    "Step ID": "ไอดีขั้นตอน",
    "Step name": "ชื่อขั้นตอน",
    "Step type": "ประเภทขั้นตอน",

    # Street
    "Street 1": "ที่อยู่บรรทัด 1",
    "Street 2": "ที่อยู่บรรทัด 2",

    # Subject
    "Subject of the message": "หัวเรื่องของข้อความ",

    # Success
    "Successfully activated workflow": "เปิดใช้งานเวิร์กโฟลว์สำเร็จแล้ว",
    "Successfully deactivated workflow": "ปิดใช้งานเวิร์กโฟลว์สำเร็จแล้ว",
    "Successfully deleted": "ลบสำเร็จแล้ว",
    "Successfully updated": "อัปเดตสำเร็จแล้ว",

    # Sync
    "Sync cursor": "เคอร์เซอร์ซิงค์",
    "Sync failed": "ซิงค์ล้มเหลว",

    # System
    "System prompt for AI agent": "พร้อมต์ระบบสำหรับเอเจนต์ AI",

    # Target
    "Target object metadata not found": "ไม่พบข้อมูลเมตาออบเจ็กต์เป้าหมาย",
    "Target record not found": "ไม่พบรายการเป้าหมาย",

    # Task
    "Task assignee for tasks": "ผู้รับมอบหมายงานสำหรับงาน",
    "Tasks tied to the {label}": "งานที่เชื่อมโยงกับ{label}",
    "TaskTarget company": "บริษัทเป้าหมายงาน",
    "TaskTarget opportunity": "โอกาสเป้าหมายงาน",
    "TaskTarget person": "บุคคลเป้าหมายงาน",
    "TaskTarget task": "งานเป้าหมายงาน",

    # The following
    "The following users will be invited to the workspace:": "ผู้ใช้ต่อไปนี้จะถูกเชิญเข้าสู่พื้นที่ทำงาน:",

    # This ... errors
    "This API key does not exist": "คีย์ API นี้ไม่มีอยู่",
    "This email is already linked to another workspace member": "อีเมลนี้ถูกเชื่อมโยงกับสมาชิกพื้นที่ทำงานอื่นแล้ว",
    "This field cannot be updated": "ไม่สามารถอัปเดตช่องนี้ได้",
    "This field is required": "ต้องระบุช่องนี้",
    "This is a read-only field": "นี่คือช่องอ่านอย่างเดียว",
    "This object cannot be deleted": "ไม่สามารถลบออบเจ็กต์นี้ได้",
    "This relation type is not supported yet": "ประเภทความสัมพันธ์นี้ยังไม่รองรับ",
    "This user does not exist": "ผู้ใช้นี้ไม่มีอยู่",
    "This workspace does not exist": "พื้นที่ทำงานนี้ไม่มีอยู่",

    # Thread
    "Thread External ID": "ไอดีภายนอกของกระทู้",

    # Time
    "Time Interval": "ช่วงเวลา",
    "Time Zone": "เขตเวลา",

    # Title
    "Title of the note": "หัวข้อของบันทึก",
    "Title of the task": "หัวข้อของงาน",

    # To create/update/delete
    "To create a field, you must provide a label": "เพื่อสร้างช่อง คุณต้องระบุป้ายกำกับ",
    "To create a field, you must provide a type": "เพื่อสร้างช่อง คุณต้องระบุประเภท",
    "To create a relation, you must provide a relation type": "เพื่อสร้างความสัมพันธ์ คุณต้องระบุประเภทความสัมพันธ์",
    "To create an object, you must provide a label": "เพื่อสร้างออบเจ็กต์ คุณต้องระบุป้ายกำกับ",
    "To delete a field, it must be deactivated first": "เพื่อลบช่อง ต้องปิดใช้งานก่อน",
    "To delete an object, it must be deactivated first": "เพื่อลบออบเจ็กต์ ต้องปิดใช้งานก่อน",

    # Token
    "Token expired": "โทเค็นหมดอายุแล้ว",
    "Token is invalid": "โทเค็นไม่ถูกต้อง",
    "Token not found": "ไม่พบโทเค็น",

    # Trigger
    "Trigger name": "ชื่อทริกเกอร์",
    "Trigger Settings": "การตั้งค่าทริกเกอร์",
    "Trigger Type": "ประเภททริกเกอร์",
    "Triggers workflow execution": "ทริกเกอร์การรันเวิร์กโฟลว์",

    # Type
    "Type of the account": "ประเภทของบัญชี",
    "Type of the action": "ประเภทของการดำเนินการ",
    "Type of the calendar channel": "ประเภทของช่องทางปฏิทิน",
    "Type of the favorite": "ประเภทของรายการโปรด",
    "Type of the message": "ประเภทของข้อความ",
    "Type of the note target": "ประเภทของเป้าหมายบันทึก",
    "Type of the task target": "ประเภทของเป้าหมายงาน",

    # Unavailable
    "Unavailable": "ไม่พร้อมใช้งาน",

    # Unauthorized
    "Unauthorized access": "การเข้าถึงที่ไม่ได้รับอนุญาต",

    # Unable to ... errors
    "Unable to create field": "ไม่สามารถสร้างช่องได้",
    "Unable to create object": "ไม่สามารถสร้างออบเจ็กต์ได้",
    "Unable to create relation": "ไม่สามารถสร้างความสัมพันธ์ได้",
    "Unable to delete field": "ไม่สามารถลบช่องได้",
    "Unable to delete object": "ไม่สามารถลบออบเจ็กต์ได้",
    "Unable to update field": "ไม่สามารถอัปเดตช่องได้",
    "Unable to update object": "ไม่สามารถอัปเดตออบเจ็กต์ได้",

    # Unique constraint
    "Unique constraint violation": "ละเมิดข้อจำกัดความเฉพาะ",

    # Unknown
    "Unknown error": "ข้อผิดพลาดที่ไม่ทราบสาเหตุ",
    "Unknown error occurred": "เกิดข้อผิดพลาดที่ไม่ทราบสาเหตุ",

    # Unsupported
    "Unsupported field type": "ประเภทช่องที่ไม่รองรับ",
    "Unsupported operation": "การดำเนินการที่ไม่รองรับ",
    "Unsupported relation type": "ประเภทความสัมพันธ์ที่ไม่รองรับ",

    # Update
    "Update Date": "วันที่อัปเดต",
    "Update failed": "อัปเดตล้มเหลว",

    # User
    "User already exists": "ผู้ใช้มีอยู่แล้ว",
    "User email": "อีเมลผู้ใช้",
    "User not found": "ไม่พบผู้ใช้",

    # Validation
    "Validation error": "ข้อผิดพลาดการตรวจสอบ",
    "Validation failed": "การตรวจสอบล้มเหลว",

    # Value
    "Value is invalid": "ค่าไม่ถูกต้อง",
    "Value is required": "ต้องระบุค่า",
    "Value is too long": "ค่ายาวเกินไป",
    "Value is too short": "ค่าสั้นเกินไป",

    # Version
    "Version created at": "เวอร์ชันสร้างเมื่อ",
    "Version ID": "ไอดีเวอร์ชัน",
    "Version name": "ชื่อเวอร์ชัน",
    "Version not found": "ไม่พบเวอร์ชัน",
    "Version of the workflow": "เวอร์ชันของเวิร์กโฟลว์",
    "Version status": "สถานะเวอร์ชัน",

    # View
    "View already exists": "มุมมองมีอยู่แล้ว",
    "View field metadata not found": "ไม่พบข้อมูลเมตาช่องมุมมอง",
    "View filter group metadata not found": "ไม่พบข้อมูลเมตากลุ่มตัวกรองมุมมอง",
    "View filter metadata not found": "ไม่พบข้อมูลเมตาตัวกรองมุมมอง",
    "View group metadata not found": "ไม่พบข้อมูลเมตากลุ่มมุมมอง",
    "View not found": "ไม่พบมุมมอง",
    "View sort metadata not found": "ไม่พบข้อมูลเมตาการเรียงลำดับมุมมอง",

    # Visibility
    "Visibility for the calendar channel": "การมองเห็นสำหรับช่องทางปฏิทิน",

    # Warning
    "Warning: This action cannot be undone": "คำเตือน: การดำเนินการนี้ไม่สามารถยกเลิกได้",

    # We ... messages
    "We sent a link to your email": "เราส่งลิงก์ไปยังอีเมลของคุณแล้ว",

    # Welcome
    "Welcome!": "ยินดีต้อนรับ!",
    "Welcome to Twenty": "ยินดีต้อนรับสู่ Twenty",

    # When
    "When the database event occurs": "เมื่อเหตุการณ์ฐานข้อมูลเกิดขึ้น",

    # Workflow
    "Workflow activated": "เปิดใช้งานเวิร์กโฟลว์แล้ว",
    "Workflow created": "สร้างเวิร์กโฟลว์แล้ว",
    "Workflow deactivated": "ปิดใช้งานเวิร์กโฟลว์แล้ว",
    "Workflow deleted": "ลบเวิร์กโฟลว์แล้ว",
    "Workflow execution started": "เริ่มการรันเวิร์กโฟลว์แล้ว",
    "Workflow not found": "ไม่พบเวิร์กโฟลว์",
    "Workflow Run created at": "การรันเวิร์กโฟลว์สร้างเมื่อ",
    "Workflow Run ended at": "การรันเวิร์กโฟลว์สิ้นสุดเมื่อ",
    "Workflow Run started at": "การรันเวิร์กโฟลว์เริ่มเมื่อ",
    "Workflow run status": "สถานะการรันเวิร์กโฟลว์",
    "Workflow trigger": "ทริกเกอร์เวิร์กโฟลว์",
    "Workflow updated": "อัปเดตเวิร์กโฟลว์แล้ว",
    "Workflow Version created at": "เวอร์ชันเวิร์กโฟลว์สร้างเมื่อ",

    # Workspace
    "Workspace already exists": "พื้นที่ทำงานมีอยู่แล้ว",
    "Workspace invitation link": "ลิงก์คำเชิญพื้นที่ทำงาน",
    "Workspace Member ID": "ไอดีสมาชิกพื้นที่ทำงาน",

    # X
    "X": "X",
    "X Account": "บัญชี X",

    # Year
    "Year the company was founded": "ปีที่บริษัทก่อตั้ง",

    # You ... messages
    "You are already a member of this workspace": "คุณเป็นสมาชิกของพื้นที่ทำงานนี้แล้ว",
    "You are not authorized to perform this action": "คุณไม่ได้รับอนุญาตให้ทำการดำเนินการนี้",
    "You can customize your workspace logo and favicon": "คุณสามารถปรับแต่งโลโก้และ favicon ของพื้นที่ทำงานได้",
    "You can now sign in with your new password": "ตอนนี้คุณสามารถเข้าสู่ระบบด้วยรหัสผ่านใหม่ได้",
    "You do not have permission to access this resource": "คุณไม่มีสิทธิ์เข้าถึงทรัพยากรนี้",
    "You have been successfully invited to": "คุณถูกเชิญเข้าสู่",
    "You have reached the maximum number of workspaces": "คุณถึงจำนวนพื้นที่ทำงานสูงสุดแล้ว",
    "Your password has been reset successfully": "รีเซ็ตรหัสผ่านของคุณสำเร็จแล้ว",
    "Your subscription has been successfully updated": "อัปเดตการสมัครสมาชิกของคุณสำเร็จแล้ว",

    # ZIP
    "ZIP/Postal Code": "รหัสไปรษณีย์",
}

def translate_text(msgid):
    """Final translation function with comprehensive coverage"""
    if not msgid or msgid == "":
        return None

    # Direct lookup
    if msgid in FINAL_TRANSLATIONS:
        return FINAL_TRANSLATIONS[msgid]

    # Pattern matching for placeholders
    # Pattern: "Invalid uuid {id}"
    if msgid.startswith("Invalid uuid {") and msgid.endswith("}"):
        return msgid.replace("Invalid uuid ", "UUID ไม่ถูกต้อง ")

    # Pattern: "Invalid view sort data for view sort id: {id}"
    if "Invalid view sort data for view sort id:" in msgid:
        return msgid.replace("Invalid view sort data for view sort id:", "ข้อมูลการเรียงลำดับมุมมองไม่ถูกต้องสำหรับไอดีการเรียงลำดับมุมมอง:")

    # Pattern: "Maximum number of records to upsert is {QUERY_MAX_RECORDS}."
    if "Maximum number of records to upsert is" in msgid:
        return msgid.replace("Maximum number of records to upsert is ", "จำนวนรายการสูงสุดที่จะ upsert คือ ")

    # Pattern: "Missing required fields: at least one unique constraint have to be fully populated for '{connectFieldName}'."
    if "Missing required fields: at least one unique constraint have to be fully populated for" in msgid:
        return msgid.replace("Missing required fields: at least one unique constraint have to be fully populated for ", "ขาดช่องที่จำเป็น: ต้องระบุข้อจำกัดความเฉพาะอย่างน้อยหนึ่งอันให้ครบสำหรับ ")

    # Pattern: "Multiple records found with the same unique field values for {conflictingFieldsValues}. Cannot determine which record to update."
    if "Multiple records found with the same unique field values for" in msgid:
        return msgid.replace("Multiple records found with the same unique field values for ", "พบหลายรายการที่มีค่าช่องเฉพาะเดียวกันสำหรับ ").replace(". Cannot determine which record to update.", " ไม่สามารถระบุว่าจะอัปเดตรายการใด")

    # Pattern: "Name \\{...}\\..."
    if msgid.startswith("Name \\{") and "}\\" in msgid:
        parts = msgid.split("\\")
        if len(parts) >= 2:
            if "is not available" in msgid:
                return msgid.replace(" is not available", " ไม่พร้อมใช้งาน")
            elif "is not available as it is already used by another field" in msgid:
                return msgid.replace(" is not available as it is already used by another field", " ไม่พร้อมใช้งานเนื่องจากถูกใช้โดยช่องอื่นแล้ว")
            elif "cannot be the same on both side of the relation" in msgid:
                return msgid.replace(" cannot be the same on both side of the relation", " ไม่สามารถเหมือนกันทั้งสองด้านของความสัมพันธ์")

    # Pattern: "Notes tied to the {label}"
    if msgid.startswith("Notes tied to the {") and msgid.endswith("}"):
        return msgid.replace("Notes tied to the ", "บันทึกที่เชื่อมโยงกับ")

    # Pattern: "Opportunities tied to the {label}"
    if msgid.startswith("Opportunities tied to the {") and msgid.endswith("}"):
        return msgid.replace("Opportunities tied to the ", "โอกาสที่เชื่อมโยงกับ")

    # Pattern: "Tasks tied to the {label}"
    if msgid.startswith("Tasks tied to the {") and msgid.endswith("}"):
        return msgid.replace("Tasks tied to the ", "งานที่เชื่อมโยงกับ")

    return None

def process_file():
    """Process the th-TH.po file for final round of translations"""
    file_path = r"D:\Project Dear\twenty\packages\twenty-server\src\engine\core-modules\i18n\locales\th-TH.po"

    print("Reading file...")
    with open(file_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    print(f"Total lines: {len(lines)}")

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
    print(f"\nTotal translations added: {count}")
