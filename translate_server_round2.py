#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Round 2: Complete remaining Thai translations for Twenty Server i18n
"""

import re
import sys

# Set encoding for Windows console
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

# Additional translations for round 2
ADDITIONAL_TRANSLATIONS = {
    # Event-related
    "Event company": "บริษัทของเหตุการณ์",
    "Event dashboard": "แดชบอร์ดของเหตุการณ์",
    "Event details": "รายละเอียดเหตุการณ์",
    "Event external ID": "ไอดีภายนอกของเหตุการณ์",
    "Event name": "ชื่อเหตุการณ์",
    "Event note": "บันทึกของเหตุการณ์",
    "Event opportunity": "โอกาสของเหตุการณ์",
    "Event Participants": "ผู้เข้าร่วมเหตุการณ์",
    "Event person": "บุคคลของเหตุการณ์",
    "Event task": "งานของเหตุการณ์",
    "Event workflow": "เวิร์กโฟลว์ของเหตุการณ์",
    "Event workflow run": "การรันเวิร์กโฟลว์ของเหตุการณ์",
    "Event workflow version": "เวอร์ชันเวิร์กโฟลว์ของเหตุการณ์",
    "Event workspace member": "สมาชิกพื้นที่ทำงานของเหตุการณ์",
    "Events linked to the person": "เหตุการณ์ที่เชื่อมโยงกับบุคคล",
    "Events linked to the workspace member": "เหตุการณ์ที่เชื่อมโยงกับสมาชิกพื้นที่ทำงาน",

    # Favorites
    "Favorite company": "บริษัทโปรด",
    "Favorite dashboard": "แดชบอร์ดโปรด",
    "Favorite folder position": "ตำแหน่งโฟลเดอร์โปรด",
    "Favorite note": "บันทึกโปรด",
    "Favorite opportunity": "โอกาสโปรด",
    "Favorite person": "บุคคลโปรด",
    "Favorite position": "ตำแหน่งโปรด",
    "Favorite task": "งานโปรด",
    "Favorite workflow": "เวิร์กโฟลว์โปรด",
    "Favorite workflow run": "การรันเวิร์กโฟลว์โปรด",
    "Favorite workflow version": "เวอร์ชันเวิร์กโฟลว์โปรด",
    "Favorite workspace member": "สมาชิกพื้นที่ทำงานโปรด",
    "Favorites in this folder": "รายการโปรดในโฟลเดอร์นี้",
    "Favorites linked to the company": "รายการโปรดที่เชื่อมโยงกับบริษัท",
    "Favorites linked to the contact": "รายการโปรดที่เชื่อมโยงกับผู้ติดต่อ",
    "Favorites linked to the dashboard": "รายการโปรดที่เชื่อมโยงกับแดชบอร์ด",
    "Favorites linked to the note": "รายการโปรดที่เชื่อมโยงกับบันทึก",
    "Favorites linked to the opportunity": "รายการโปรดที่เชื่อมโยงกับโอกาส",
    "Favorites linked to the task": "รายการโปรดที่เชื่อมโยงกับงาน",
    "Favorites linked to the workflow": "รายการโปรดที่เชื่อมโยงกับเวิร์กโฟลว์",
    "Favorites linked to the workflow run": "รายการโปรดที่เชื่อมโยงกับการรันเวิร์กโฟลว์",
    "Favorites linked to the workflow version": "รายการโปรดที่เชื่อมโยงกับเวอร์ชันเวิร์กโฟลว์",
    "Favorites linked to the workspace member": "รายการโปรดที่เชื่อมโยงกับสมาชิกพื้นที่ทำงาน",

    # Field-related errors and messages
    "Field already exists": "ช่องนี้มีอยู่แล้ว",
    "Field cannot be indexed as it belongs to a different object": "ไม่สามารถจัดทำดัชนีช่องนี้ได้เนื่องจากเป็นของออบเจ็กต์อื่น",
    "Field cannot be used as label identifier": "ช่องนี้ไม่สามารถใช้เป็นตัวระบุป้ายกำกับได้",
    "Field declared as image identifier not found": "ไม่พบช่องที่ประกาศเป็นตัวระบุรูปภาพ",
    "Field declared as label identifier not found": "ไม่พบช่องที่ประกาศเป็นตัวระบุป้ายกำกับ",
    "Field does not belong to the indexed object": "ช่องนี้ไม่ได้เป็นของออบเจ็กต์ที่จัดทำดัชนี",
    "Field ID is already used in another index": "ไอดีช่องนี้ถูกใช้ในดัชนีอื่นแล้ว",
    "Field Metadata Id": "ไอดีข้อมูลเมตาของช่อง",
    "Field metadata not found": "ไม่พบข้อมูลเมตาของช่อง",
    "Field metadata to update not found": "ไม่พบข้อมูลเมตาของช่องที่จะอัปเดต",
    "Field metadata to update object metadata not found": "ไม่พบข้อมูลเมตาของออบเจ็กต์ที่จะอัปเดตข้อมูลเมตาของช่อง",
    "Field metadata used for aggregate operation": "ข้อมูลเมตาของช่องที่ใช้สำหรับการดำเนินการรวม",
    "Field name is not synced with field label": "ชื่อช่องไม่ซิงค์กับป้ายกำกับช่อง",
    "Field referenced in index does not exist": "ช่องที่อ้างอิงในดัชนีไม่มีอยู่",
    "Field to create related object not found": "ไม่พบช่องสำหรับสร้างออบเจ็กต์ที่เกี่ยวข้อง",
    "Field to update not found": "ไม่พบช่องที่จะอัปเดต",
    "Field used for full-text search": "ช่องที่ใช้สำหรับการค้นหาข้อความแบบเต็ม",
    "Field Value": "ค่าช่อง",
    "FieldMetadataId is required": "ต้องระบุ FieldMetadataId",
    "FieldMetadataId is required to create a view field.": "ต้องระบุ FieldMetadataId เพื่อสร้างช่องมุมมอง",
    "FieldMetadataId is required to create a view filter group.": "ต้องระบุ FieldMetadataId เพื่อสร้างกลุ่มตัวกรองมุมมอง",
    "FieldMetadataId is required to create a view filter.": "ต้องระบุ FieldMetadataId เพื่อสร้างตัวกรองมุมมอง",
    "FieldMetadataId is required to create a view group.": "ต้องระบุ FieldMetadataId เพื่อสร้างกลุ่มมุมมอง",
    "FieldMetadataId is required to create a view sort.": "ต้องระบุ FieldMetadataId เพื่อสร้างการเรียงลำดับมุมมอง",

    # Other messages
    "Exclude non professional emails": "ไม่รวมอีเมลที่ไม่ใช่มืออาชีพ",
    "Executed by": "ดำเนินการโดย",
    "Folder for Message Channel": "โฟลเดอร์สำหรับช่องทางข้อความ",
    "Folder name": "ชื่อโฟลเดอร์",
    "Forbidden updated properties for relation field metadata": "คุณสมบัติที่อัปเดตถูกห้ามสำหรับข้อมูลเมตาช่องความสัมพันธ์",
    "Form action fields must have a defined label and type": "ช่องการดำเนินการฟอร์มต้องมีป้ายกำกับและประเภทที่กำหนด",
    "Form action fields must have unique names": "ช่องการดำเนินการฟอร์มต้องมีชื่อที่ไม่ซ้ำกัน",
    "Form action must have at least one field": "การดำเนินการฟอร์มต้องมีอย่างน้อยหนึ่งช่อง",
    "Full path": "เส้นทางเต็ม",
    "Group by this field value": "จัดกลุ่มตามค่าช่องนี้",
    "handle": "จัดการ",
    "Handle Aliases": "นามแฝง Handle",
    "Header message Id": "ไอดีข้อความหัวข้อ",
    "iCal UID": "UID iCal",
    "ICP": "ICP",
    "Id": "ไอดี",
    "Ideal Customer Profile:  Indicates whether the company is the most suitable and valuable customer for you": "โปรไฟล์ลูกค้าในอุดมคติ: ระบุว่าบริษัทนี้เป็นลูกค้าที่เหมาะสมและมีคุณค่าที่สุดสำหรับคุณหรือไม่",
    "If defined default value must contain at least one value": "หากกำหนดค่าเริ่มต้น ต้องมีอย่างน้อยหนึ่งค่า",

    # Index-related
    "Index already exists": "ดัชนีมีอยู่แล้ว",
    "Index field has an invalid reference": "ช่องดัชนีมีการอ้างอิงที่ไม่ถูกต้อง",
    "Index field ID already exists in another index": "ไอดีช่องดัชนีมีอยู่ในดัชนีอื่นแล้ว",
    "Index field references incorrect index metadata": "ช่องดัชนีอ้างอิงข้อมูลเมตาดัชนีที่ไม่ถูกต้อง",
    "Index must have at least one field": "ดัชนีต้องมีอย่างน้อยหนึ่งช่อง",
    "Index related object not found": "ไม่พบออบเจ็กต์ที่เกี่ยวข้องกับดัชนี",
    "Index to delete not found": "ไม่พบดัชนีที่จะลบ",
    "Index with same id already exists": "ดัชนีที่มีไอดีเดียวกันมีอยู่แล้ว",
    "Index with same name already exists": "ดัชนีที่มีชื่อเดียวกันมีอยู่แล้ว",

    # Validation messages
    "Invalid calling code {callingCode}": "รหัสโทรศัพท์ {callingCode} ไม่ถูกต้อง",
    "Invalid Captcha, please try another device": "Captcha ไม่ถูกต้อง กรุณาลองอุปกรณ์อื่น",
    "Invalid country code {countryCode}": "รหัสประเทศ {countryCode} ไม่ถูกต้อง",
    "Invalid day value. Should be integer greater than 1": "ค่าวันไม่ถูกต้อง ควรเป็นจำนวนเต็มมากกว่า 1",
    "Invalid hour value. Should be integer between 0 and 23": "ค่าชั่วโมงไม่ถูกต้อง ควรเป็นจำนวนเต็มระหว่าง 0 ถึง 23",
    "Invalid hour value. Should be integer greater than 1": "ค่าชั่วโมงไม่ถูกต้อง ควรเป็นจำนวนเต็มมากกว่า 1",

    # Messages
    "Message channel visibility": "การมองเห็นช่องทางข้อความ",
    "Message Direction": "ทิศทางข้อความ",
    "Message Participant Role": "บทบาทผู้เข้าร่วมข้อความ",
    "Message Participants for Message": "ผู้เข้าร่วมข้อความสำหรับข้อความ",
    "Message thread ID": "ไอดีกระทู้ข้อความ",
    "Messages": "ข้อความ",
    "Messages from the thread": "ข้อความจากกระทู้",
    "Messages in the channel.": "ข้อความในช่องทาง",

    # Note-related
    "Note body": "เนื้อหาบันทึก",
    "Note Creation Date": "วันที่สร้างบันทึก",
    "Note Position": "ตำแหน่งบันทึก",
    "Note target company": "บริษัทเป้าหมายบันทึก",
    "Note target opportunity": "โอกาสเป้าหมายบันทึก",
    "Note target person": "บุคคลเป้าหมายบันทึก",
    "Note target task": "งานเป้าหมายบันทึก",
    "Note target workflow": "เวิร์กโฟลว์เป้าหมายบันทึก",
    "Note target workflow run": "การรันเวิร์กโฟลว์เป้าหมายบันทึก",
    "Note target workflow version": "เวอร์ชันเวิร์กโฟลว์เป้าหมายบันทึก",
    "Note target workspace member": "สมาชิกพื้นที่ทำงานเป้าหมายบันทึก",
    "Note Update Date": "วันที่อัปเดตบันทึก",
    "Notes attached to the company": "บันทึกที่แนบกับบริษัท",
    "Notes attached to the opportunity": "บันทึกที่แนบกับโอกาส",
    "Notes attached to the person": "บันทึกที่แนบกับบุคคล",
    "Notes attached to the task": "บันทึกที่แนบกับงาน",
    "Notes attached to the workflow": "บันทึกที่แนบกับเวิร์กโฟลว์",
    "Notes attached to the workflow run": "บันทึกที่แนบกับการรันเวิร์กโฟลว์",
    "Notes attached to the workflow version": "บันทึกที่แนบกับเวอร์ชันเวิร์กโฟลว์",
    "Notes attached to the workspace member": "บันทึกที่แนบกับสมาชิกพื้นที่ทำงาน",

    # Object-related
    "Object already exists": "ออบเจ็กต์มีอยู่แล้ว",
    "Object cannot be a relation metadata": "ออบเจ็กต์ไม่สามารถเป็นข้อมูลเมตาความสัมพันธ์ได้",
    "Object cannot be deactivated": "ไม่สามารถปิดใช้งานออบเจ็กต์ได้",
    "Object does not exist": "ออบเจ็กต์ไม่มีอยู่",
    "Object has active fields and cannot be deleted": "ออบเจ็กต์มีช่องที่ใช้งานอยู่และไม่สามารถลบได้",
    "Object is not remote": "ออบเจ็กต์ไม่ใช่ระยะไกล",
    "Object Metadata Id": "ไอดีข้อมูลเมตาออบเจ็กต์",
    "Object metadata not found": "ไม่พบข้อมูลเมตาออบเจ็กต์",
    "Object name cannot exceed 63 characters": "ชื่อออบเจ็กต์ไม่สามารถเกิน 63 ตัวอักษร",

    # Opportunity-related
    "Opportunity Closed Date": "วันที่ปิดโอกาส",
    "Opportunity Name": "ชื่อโอกาส",
    "Opportunity owner": "เจ้าของโอกาส",
    "Opportunity point of contact": "จุดติดต่อโอกาส",
    "Opportunity Stage": "ขั้นตอนโอกาส",

    # Task-related
    "Task assignee": "ผู้รับมอบหมายงาน",
    "Task body": "เนื้อหางาน",
    "Task Creation Date": "วันที่สร้างงาน",
    "Task due date": "วันกำหนดส่งงาน",
    "Task Position": "ตำแหน่งงาน",
    "Task status": "สถานะงาน",
    "Task target company": "บริษัทเป้าหมายงาน",
    "Task target opportunity": "โอกาสเป้าหมายงาน",
    "Task target person": "บุคคลเป้าหมายงาน",
    "Task target workflow": "เวิร์กโฟลว์เป้าหมายงาน",
    "Task target workflow run": "การรันเวิร์กโฟลว์เป้าหมายงาน",
    "Task target workflow version": "เวอร์ชันเวิร์กโฟลว์เป้าหมายงาน",
    "Task target workspace member": "สมาชิกพื้นที่ทำงานเป้าหมายงาน",
    "Task title": "หัวข้องาน",
    "Task Update Date": "วันที่อัปเดตงาน",
    "Tasks attached to the company": "งานที่แนบกับบริษัท",
    "Tasks attached to the opportunity": "งานที่แนบกับโอกาส",
    "Tasks attached to the person": "งานที่แนบกับบุคคล",
    "Tasks attached to the workflow": "งานที่แนบกับเวิร์กโฟลว์",
    "Tasks attached to the workflow run": "งานที่แนบกับการรันเวิร์กโฟลว์",
    "Tasks attached to the workflow version": "งานที่แนบกับเวอร์ชันเวิร์กโฟลว์",
    "Tasks attached to the workspace member": "งานที่แนบกับสมาชิกพื้นที่ทำงาน",

    # Relation-related
    "Relation already exists": "ความสัมพันธ์มีอยู่แล้ว",
    "Relation cannot be deleted": "ไม่สามารถลบความสัมพันธ์ได้",
    "Relation Definition": "คำจำกัดความความสัมพันธ์",
    "Relation does not exist": "ความสัมพันธ์ไม่มีอยู่",
    "Relation field metadata not found": "ไม่พบข้อมูลเมตาช่องความสัมพันธ์",
    "Relation is not remote": "ความสัมพันธ์ไม่ใช่ระยะไกล",
    "Relation Metadata Id": "ไอดีข้อมูลเมตาความสัมพันธ์",
    "Relation metadata not found": "ไม่พบข้อมูลเมตาความสัมพันธ์",
    "Relation object metadata not found": "ไม่พบข้อมูลเมตาออบเจ็กต์ความสัมพันธ์",
    "Relation should target an existing object": "ความสัมพันธ์ควรชี้ไปยังออบเจ็กต์ที่มีอยู่",

    # Workspace-related
    "Workspace already activated": "พื้นที่ทำงานถูกเปิดใช้งานแล้ว",
    "Workspace does not exist": "พื้นที่ทำงานไม่มีอยู่",
    "Workspace ID": "ไอดีพื้นที่ทำงาน",
    "Workspace invitation expired. Please ask your admin to resend an invitation.": "คำเชิญพื้นที่ทำงานหมดอายุแล้ว กรุณาขอให้ผู้ดูแลส่งคำเชิญใหม่",
    "Workspace invitation link invalid. Please ask your admin to resend an invitation.": "ลิงก์คำเชิญพื้นที่ทำงานไม่ถูกต้อง กรุณาขอให้ผู้ดูแลส่งคำเชิญใหม่",
    "Workspace invitation token not found. Please ask your admin to resend an invitation.": "ไม่พบโทเค็นคำเชิญพื้นที่ทำงาน กรุณาขอให้ผู้ดูแลส่งคำเชิญใหม่",
    "Workspace is not empty": "พื้นที่ทำงานไม่ว่างเปล่า",
    "Workspace logo": "โลโก้พื้นที่ทำงาน",
    "Workspace Member": "สมาชิกพื้นที่ทำงาน",
    "Workspace name": "ชื่อพื้นที่ทำงาน",
    "Workspace not found": "ไม่พบพื้นที่ทำงาน",

    # Workflow-related
    "Workflow last published version": "เวอร์ชันที่เผยแพร่ล่าสุดของเวิร์กโฟลว์",
    "Workflow name": "ชื่อเวิร์กโฟลว์",
    "Workflow owner": "เจ้าของเวิร์กโฟลว์",
    "Workflow Position": "ตำแหน่งเวิร์กโฟลว์",
    "Workflow Run position": "ตำแหน่งการรันเวิร์กโฟลว์",
    "Workflow runs": "การรันเวิร์กโฟลว์",
    "Workflow Status": "สถานะเวิร์กโฟลว์",
    "Workflow Version position": "ตำแหน่งเวอร์ชันเวิร์กโฟลว์",
    "Workflow versions": "เวอร์ชันเวิร์กโฟลว์",
    "Workflows": "เวิร์กโฟลว์",

    # Generic patterns
    "linked to the company": "เชื่อมโยงกับบริษัท",
    "linked to the contact": "เชื่อมโยงกับผู้ติดต่อ",
    "linked to the dashboard": "เชื่อมโยงกับแดชบอร์ด",
    "linked to the note": "เชื่อมโยงกับบันทึก",
    "linked to the opportunity": "เชื่อมโยงกับโอกาส",
    "linked to the person": "เชื่อมโยงกับบุคคล",
    "linked to the task": "เชื่อมโยงกับงาน",
    "linked to the workflow": "เชื่อมโยงกับเวิร์กโฟลว์",
    "linked to the workflow run": "เชื่อมโยงกับการรันเวิร์กโฟลว์",
    "linked to the workflow version": "เชื่อมโยงกับเวอร์ชันเวิร์กโฟลว์",
    "linked to the workspace member": "เชื่อมโยงกับสมาชิกพื้นที่ทำงาน",

    # Additional common phrases
    "attached to the company": "แนบกับบริษัท",
    "attached to the opportunity": "แนบกับโอกาส",
    "attached to the person": "แนบกับบุคคล",
    "attached to the task": "แนบกับงาน",
    "attached to the workflow": "แนบกับเวิร์กโฟลว์",
    "attached to the workflow run": "แนบกับการรันเวิร์กโฟลว์",
    "attached to the workflow version": "แนบกับเวอร์ชันเวิร์กโฟลว์",
    "attached to the workspace member": "แนบกับสมาชิกพื้นที่ทำงาน",

    # Pattern: "from the ..."
    "from the thread": "จากกระทู้",
    "from the channel": "จากช่องทาง",

    # Pattern: "in the ..."
    "in the channel": "ในช่องทาง",
    "in the folder": "ในโฟลเดอร์",
    "in this folder": "ในโฟลเดอร์นี้",

    # Pattern: "for ..."
    "for Message": "สำหรับข้อความ",
    "for Message Channel": "สำหรับช่องทางข้อความ",

    # Additional specific translations
    "Last password update": "อัปเดตรหัสผ่านล่าสุด",
    "Last sync history ID": "ไอดีประวัติซิงค์ครั้งล่าสุด",
    "Latest message received at": "ได้รับข้อความล่าสุดเมื่อ",
    "Lead Source": "แหล่งที่มาของโอกาส",
    "Link Label": "ป้ายกำกับลิงก์",
    "Link Text": "ข้อความลิงก์",
    "Link URL": "URL ลิงก์",
    "LinkedIn Link": "ลิงก์ LinkedIn",
    "Locale": "ภาษา",
    "Logo URL": "URL โลโก้",
    "Manual Trigger": "ทริกเกอร์แบบแมนนวล",
    "Max Depth": "ความลึกสูงสุด",
    "Member email": "อีเมลสมาชิก",
    "Member name": "ชื่อสมาชิก",
    "Member role": "บทบาทสมาชิก",
    "Message Channel": "ช่องทางข้อความ",
    "Name First": "ชื่อ",
    "Name Last": "นามสกุล",
    "Not synced": "ไม่ได้ซิงค์",
    "Number of Employees": "จำนวนพนักงาน",
    "Object Name Plural": "ชื่อออบเจ็กต์พหูพจน์",
    "Object Name Singular": "ชื่อออบเจ็กต์เอกพจน์",
    "On Failure": "เมื่อล้มเหลว",
    "On Success": "เมื่อสำเร็จ",
    "Opportunity Amount": "จำนวนเงินโอกาส",
    "Opportunity Company": "บริษัทโอกาส",
    "Opportunity Creation Date": "วันที่สร้างโอกาส",
    "Opportunity Position": "ตำแหน่งโอกาส",
    "Opportunity Update Date": "วันที่อัปเดตโอกาส",
    "Output Schema": "สคีมาเอาต์พุต",
    "Owner ID": "ไอดีเจ้าของ",
    "Parent Folder": "โฟลเดอร์หลัก",
    "Participant Handle": "จัดการผู้เข้าร่วม",
    "Password Hash": "แฮชรหัสผ่าน",
    "Person City": "เมืองของบุคคล",
    "Person Company": "บริษัทของบุคคล",
    "Person Country": "ประเทศของบุคคล",
    "Person Creation Date": "วันที่สร้างบุคคล",
    "Person Email": "อีเมลของบุคคล",
    "Person Name": "ชื่อบุคคล",
    "Person Position": "ตำแหน่งบุคคล",
    "Person Update Date": "วันที่อัปเดตบุคคล",
    "Phone Calling Code": "รหัสโทรศัพท์",
    "Phone Country Code": "รหัสประเทศโทรศัพท์",
    "Phone Number": "หมายเลขโทรศัพท์",
    "Point Of Contact": "จุดติดต่อ",
    "Position": "ตำแหน่ง",
    "Post Code": "รหัสไปรษณีย์",
    "Preferred Timezone": "เขตเวลาที่ต้องการ",
    "Profile Picture": "รูปโปรไฟล์",
    "Published Version Id": "ไอดีเวอร์ชันที่เผยแพร่",
    "Qualifies": "มีคุณสมบัติ",
    "Rating": "การให้คะแนน",
    "Read-only": "อ่านอย่างเดียว",
    "Received at": "ได้รับเมื่อ",
    "Record ID": "ไอดีรายการ",
    "Recurrence Rule": "กฎการเกิดซ้ำ",
    "Refresh Token": "โทเค็นรีเฟรช",
    "Refresh Token Expires At": "โทเค็นรีเฟรชหมดอายุเมื่อ",
    "Relation Metadata": "ข้อมูลเมตาความสัมพันธ์",
    "Response Status": "สถานะการตอบกลับ",
    "Revoked At": "เพิกถอนเมื่อ",
    "Role": "บทบาท",
    "Run Output": "เอาต์พุตการรัน",
    "Scope": "ขอบเขต",
    "Scopes": "ขอบเขต",
    "Selected Sort": "การเรียงที่เลือก",
    "Sent at": "ส่งเมื่อ",
    "Should Sync": "ควรซิงค์",
    "Show As": "แสดงเป็น",
    "Source Field Metadata": "ข้อมูลเมตาช่องต้นทาง",
    "Source Object Metadata": "ข้อมูลเมตาออบเจ็กต์ต้นทาง",
    "Stage": "ขั้นตอน",
    "Standard Field": "ช่องมาตรฐาน",
    "Standard ID": "ไอดีมาตรฐาน",
    "Standard Object": "ออบเจ็กต์มาตรฐาน",
    "Started at": "เริ่มเมื่อ",
    "State/Region": "รัฐ/ภูมิภาค",
    "Status": "สถานะ",
    "Steps": "ขั้นตอน",
    "Stopped at": "หยุดเมื่อ",
    "Street": "ถนน",
    "Street 1": "ที่อยู่บรรทัด 1",
    "Street 2": "ที่อยู่บรรทัด 2",
    "Subject": "หัวเรื่อง",
    "Subdomain": "ซับโดเมน",
    "Subscription status": "สถานะการสมัครสมาชิก",
    "Suffix": "ปัจจัย",
    "Sync Enabled": "เปิดใช้การซิงค์",
    "Sync Stage": "ขั้นตอนการซิงค์",
    "Sync Stage Started At": "ขั้นตอนการซิงค์เริ่มเมื่อ",
    "Sync Status": "สถานะการซิงค์",
    "Sync Sub Status": "สถานะย่อยการซิงค์",
    "Synced At": "ซิงค์เมื่อ",
    "System": "ระบบ",
    "Target Field Metadata": "ข้อมูลเมตาช่องเป้าหมาย",
    "Target Object Metadata": "ข้อมูลเมตาออบเจ็กต์เป้าหมาย",
    "Text": "ข้อความ",
    "Thread External ID": "ไอดีภายนอกของกระทู้",
    "Throttle Failed At": "จำกัดอัตราล้มเหลวเมื่อ",
    "Throttle Pause Until": "หยุดจำกัดอัตราจนถึง",
    "Time Format": "รูปแบบเวลา",
    "Time Zone": "เขตเวลา",
    "Title": "หัวข้อ",
    "Total Count": "จำนวนทั้งหมด",
    "Trigger": "ทริกเกอร์",
    "Type": "ประเภท",
    "Unique": "เฉพาะ",
    "Update Date": "วันที่อัปเดต",
    "Updated At": "อัปเดตเมื่อ",
    "URL": "URL",
    "User Email": "อีเมลผู้ใช้",
    "User ID": "ไอดีผู้ใช้",
    "User name": "ชื่อผู้ใช้",
    "User Name": "ชื่อผู้ใช้",
    "Username": "ชื่อผู้ใช้",
    "Value": "ค่า",
    "Version": "เวอร์ชัน",
    "Version Position": "ตำแหน่งเวอร์ชัน",
    "View Field": "ช่องมุมมอง",
    "View Filter": "ตัวกรองมุมมอง",
    "View Filter Group": "กลุ่มตัวกรองมุมมอง",
    "View Group": "กลุ่มมุมมอง",
    "View Key": "คีย์มุมมอง",
    "View Name": "ชื่อมุมมอง",
    "View Sort": "การเรียงลำดับมุมมอง",
    "View Type": "ประเภทมุมมอง",
    "Visibility": "การมองเห็น",
    "Visibility Filter": "ตัวกรองการมองเห็น",
    "Visible": "มองเห็นได้",
    "Work Phone": "โทรศัพท์ที่ทำงาน",
    "Workflow owner for workflow": "เจ้าของเวิร์กโฟลว์สำหรับเวิร์กโฟลว์",
    "Workflow Run": "การรันเวิร์กโฟลว์",
    "Workflow Status": "สถานะเวิร์กโฟลว์",
    "Workflow trigger": "ทริกเกอร์เวิร์กโฟลว์",
    "Workflow Version": "เวอร์ชันเวิร์กโฟลว์",
    "X Link": "ลิงก์ X",
    "Year started": "ปีที่เริ่ม",
    "ZIP/Postal Code": "รหัสไปรษณีย์",
}

def translate_text(msgid):
    """Translation function for round 2"""
    if not msgid or msgid == "":
        return None

    # Direct lookup
    if msgid in ADDITIONAL_TRANSLATIONS:
        return ADDITIONAL_TRANSLATIONS[msgid]

    # Pattern matching
    # Pattern: "Favorites tied to the {label}"
    if msgid.startswith("Favorites tied to the {") and msgid.endswith("}"):
        return msgid.replace("Favorites tied to the ", "รายการโปรดที่เชื่อมโยงกับ")

    # Pattern: "Expected the same constraint fields..."
    if "Expected the same constraint fields" in msgid:
        return msgid.replace("Expected the same constraint fields to be used consistently across all operations for ", "คาดว่าจะใช้ช่องข้อจำกัดเดียวกันอย่างสม่ำเสมอในการดำเนินการทั้งหมดสำหรับ ")

    # Pattern: "Input is too short..."
    if msgid.startswith("Input is too short:"):
        return msgid.replace("Input is too short:", "ข้อมูลนำเข้าสั้นเกินไป:")

    # Pattern: "Invalid label..."
    if msgid.startswith("Invalid label:"):
        return msgid.replace("Invalid label:", "ป้ายกำกับไม่ถูกต้อง:")

    return None

def process_file():
    """Process the th-TH.po file for round 2 translations"""
    file_path = r"D:\Project Dear\twenty\packages\twenty-server\src\engine\core-modules\i18n\locales\th-TH.po"

    print("Reading file...")
    with open(file_path, 'r', encoding='utf-8')  as f:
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
