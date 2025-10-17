#!/usr/bin/env python3
"""
สคริปต์แปลศัพท์ทางธุรกิจให้เข้าใจกับบริบัษทเดิดภาษาไทย
"""

import re
import os

def business_translation_dict():
    """พจนานุกรมศัพท์ธุรกิจ"""
    
    return {
        # General Business Terms
        "Opportunity": "โอกาส",
        "Opportunities": "โอกาส",
        "Account": "บัญชี",
        "Accounts": "บัญชี",
        "Company": "บริษัท",
        "Companies": "บริษัท",
        "Organization": "องค์กร",
        "Organizations": "องค์กร",
        "Client": "ลูกค้า",
        "Clients": "ลูกค้า",
        "Customer": "ลูกค้า",
        "Customers": "ลูกค้า",
        "Contact": "ผู้ติดต่อ",
        "Contacts": "ผู้ติดต่อ",
        "Person": "บุคคล",
        "People": "บุคคล",
        "User": "ผู้ใช้",
        "Users": "ผู้ใช้",
        "Member": "สมาชิก",
        "Members": "สมาชิก",
        "Employee": "พนักงาน",
        "Employees": "พนักงาน",
        "Staff": "พนักงาน",
        "Lead": "ลูกค้ามีศักยษณ์",
        "Leads": "ลูกค้ามีศักยษ์",
        "Prospect": "ลูกค้าเป้าหมาย",
        "Prospects": "ลูกค้าเป้าหมาย",
        "Partner": "พาร์ทเนอร์",
        "Partners": "พาร์ทเนอร์",
        "Vendor": "ผู้ขาย",
        "Vendors": "ผู้ขาย",
        "Supplier": "ผู้จัดหา",
        "Suppliers": "ผู้จัดหา",
        
        # Sales & Marketing
        "Sales": "การขาย",
        "Marketing": "การตลาดตลา",
        "Campaign": "แคมเปญ",
        "Campaigns": "แคมเปญ",
        "Sale": "การขาย",
        "Revenue": "รายได้",
        "Profit": "กำไร",
        "Loss": "ขาดทุน",
        "Budget": "งบประมาณ",
        "Forecast": "การคาดการณ์",
        "Quota": "โควตา",
        "Target": "เป้าหมาย",
        "Goals": "เป้าหมาย",
        "Metrics": "ตัวชี้วัด",
        
        # Products & Services
        "Product": "สินค้า",
        "Products": "สินค้า",
        "Service": "บริการ",
        "Services": "บริการ",
        "Solution": "โซลัชการ",
        "Solutions": "โ�ลัชการ",
        "Package": "แพ็กเกจ",
        "Packages": "แพ็กเกจ",
        "Subscription": "การสมัครสมาชิก",
        "Subscriptions": "การสมัครสมาชิก",
        "Plan": "แผนแผน",
        "Plans": "แผนแผน",
        "Tier": "ระดับ",
        "Tiers": "ระดับ",
        
        # Support & Help
        "Support": "การสนับสนุน",
        "Help": "ความช่วย",
        "Ticket": "ตั๋วจ",
        "Tickets": "ตั๋วจ",
        "Case": "เคส",
        "Cases": "เคส",
        "Issue": "ปัญหา",
        "Issues": "ปัญหา",
        "Request": "คำขอ",
        "Requests": "คำขอ",
        "Inquiry": "การสอบถาม",
        "Inquiries": "การสอบถาม",
        "Question": "คำถาม",
        "Questions": "คำถาม",
        
        # Project Management
        "Project": "โครงการ",
        "Projects": "โครงการ",
        "Task": "งาน",
        "Tasks": "งาน",
        "Activity": "กิจกรรม",
        "Activities": "กิจกรรม",
        "Event": "เหตุการณ์การ",
        "Events": "เหตุการณ์การ",
        "Calendar": "ปฏิทิน",
        "Schedule": "กำหนดเวลา",
        "Appointment": "นัดหมาย",
        "Appointments": "นัดหมาย",
        
        # Financial Terms
        "Price": "ราคาสินค้า",
        "Pricing": "การกำหนดราคา",
        "Invoice": "ใบแจ้ง",
        "Invoices": "ใบแจ้ง",
        "Payment": "การชำระเงิน",
        "Payments": "การชำระเงิน",
        "Cost": "ต้นทุน",
        "Costs": "ต้นทุน",
        "Expense": "ค่าใช้จ่าย",
        "Expenses": "ค่าใช้จ่าย",
        "Tax": "ภาษี",
        "Taxes": "ภาษี",
        
        # Data & Analytics
        "Data": "ข้อมูล",
        "Report": "รายงาน",
        "Reports": "รายงาน",
        "Analytics": "การวิเคราะห์",
        "Insight": "ข้อมูลเชิง",
        "Insights": "ข้อมูลเชิง",
        "Dashboard": "แดชบอร์ด",
        "Dashboard": "แดชบอร์ด",
        
        # General Business Adjectives
        "Active": "ใช้งานอยู่",
        "Inactive": "ไม่ใช้งาน",
        "Pending": "รอดำเนินการ",
        "Complete": "เสร็จสมบูรณ์",
        "Completed": "เสร็จสมบูรณ์",
        "Cancelled": "ถูกระงาน",
        "Closed": "ปิดแล้ว",
        "Open": "เปิด",
        "Available": "ว่าง",
        "Unavailable": "ไม่ว่าง",
        "Current": "ปัจจุบัน",
        "Previous": "ก่อนหน้า",
        "Next": "ถัดไป",
        "Last": "ล่าสุด",
        "First": "แรก",
        "Latest": "ล่าสุด",
        "Recent": "ล่าสุด",
        
        # Actions & Processes
        "Create": "สร้าง",
        "Update": "อัปเดต",
        "Delete": "ลบ",
        "Edit": "แก้ไข",
        "View": "ดู",
        "Manage": "จัดการ",
        "Control": "ควบคุม",
        "Monitor": "ติดตาม",
        "Track": "ติดตาม",
        "Review": "ตรวจสอบ",
        "Approve": "อนุมัติ",
        "Reject": "ปฏิเสธิ",
        "Accept": "ยอมรับ",
        "Cancel": "ยกเลิก",
        "Archive": "เก็บถาวร",
        "Restore": "คืนค่า",
        
        # Statuses & States
        "Status": "สถานะ",
        "State": "สถานะ",
        "Phase": "เฟส",
        "Progress": "ความคืบหน้า",
        "Result": "ผลลลัพธ์",
        "Outcome": "ผลลลัพธ์",
        "Success": "สำเร็จ",
        "Failure": "ล้มเหลว",
        "Error": "ข้อผิดพลาด",
        "Warning": "คำเตือน",
        "Information": "ข้อมูล",
        "Details": "รายละเอียด",
        
        # Locations & Geography
        "Location": "สถานที่",
        "Branch": "สาขา",
        "Branches": "สาขา",
        "Region": "ภูมิภาค",
        "Regions": "ภูมิภาค",
        "Country": "ประเทศ",
        "Countries": "ประเทศ",
        "Address": "ที่อยู่",
        "Addresses": "ที่อยู่",
        
        # Time & Duration
        "Today": "วันนี้",
        "Yesterday": "เมื่อวานนี้",
        "Tomorrow": "พรุ่งนี้",
        "Daily": "รายวัน",
        "Weekly": "รายสัปดาห์",
        "Monthly": "รายเดือน",
        "Quarterly": "รายไตรมาส",
        "Annual": "รายปี",
        "Yearly": "รายปี",
        "Duration": "ระยะเวลา",
        "Period": "ช่วงเวลา",
        "Timeline": "ไทมไลน์",
        
        # Quality & Performance
        "Quality": "คุณภาพ",
        "Performance": "ประสิทธิ",
        "Efficiency": "ประสิทธิ",
        "Productivity": "ประสิทธิ",
        "Capacity": "ความสามารถ",
        "Availability": "ความพร้อมใช้งาน",
        "Reliability": "ความเชื่อถือ",
        "Security": "ความปลอดภัย",
        
        # Business Concepts
        "Strategy": "ยุทธ์ศาสตร์",
        "Mission": "พันธกิจ",
        "Vision": "วิสัยทัศน์",
        "Value": "คุณค่า",
        "Value Proposition": "คุณค่าเสนอน",
        "Innovation": "นวัตกรรรม",
        "Growth": "การเติบโต",
        "Expansion": "การขยายขยาย",
        "Development": "การพัฒนา",
        "Improvement": "การปรับปรุง",
        "Optimization": "การเพิ่มประสิทธิ",
        "Automation": "การทำให้่อััตโนม",
        
        # Legal & Compliance
        "Policy": "นโยบาย",
        "Policies": "นโยบาย",
        "Procedure": "ขั้นตอน",
        "Procedures": "ขั้นตอน",
        "Regulation": "กฎระเบียบ",
        "Regulations": "กฎระเบียบ",
        "Compliance": "การปฏิบัตินตามกฎหมาย",
        "Audit": "การตรวจสอบ",
        "Review": "การตรวจสอบ",
        
        # Customer Service
        "Service": "บริการ",
        "Support": "การสนับสนุน",
        "Assistance": "การสนับสนุน",
        "Guidance": "แนะนำ",
        "Consulting": "การให้้คำปรกกษา",
        "Training": "การอบรม",
        "Onboarding": "การปรับใช้งาน",
        
        # Communication Channels
        "Channel": "ช่องทาง",
        "Channels": "ช่องทาง",
        "Thread": "กระทู",
        "Threads": "กระทู",
        "Conversation": "การสนทน",
        "Conversations": "การสนทน",
        "Discussion": "การอภิยาอ",
        "Discussions": "การอภิยาอ",
        "Chat": "การสนทน",
        "Chats": "การสนทน",
        
        # Business Metrics
        "Score": "คะแนน์",
        "Rating": "การจัดอันดับ",
        "Review": "การประเมิน",
        "Feedback": "ข้อความตอบ",
        "Survey": "แบบสำรวจ",
        "Analysis": "การวิเคราะห์",
        "Summary": "สรุมภาพ",
        "Briefing": "การสรุปรายง",
        
        # Object Types in CRM
        "Lead Score": "คะแนน์ลูกค้ามีศักยษณ์",
        "Lead Source": "แหล่งที่มา",
        "Lead Stage": "ขั้นตอนลูกค้ามีศักยษ์",
        "Conversion Rate": "อัตราการแปลง",
        "Customer Lifetime Value": "มูลค่าลูกค้าตลอาอยุ",
        "Customer Churn Rate": "อัตราสูญ",
        "Net Promoter Score": "คะแนน์แนะนำเสนอ",
        
        # Field Types
        "Text": "ข้อความ",
        "Number": "ตัวเลข",
        "Date": "วันที่",
        "DateTime": "วันที่และเวลา",
        "Boolean": "จริง/ปิด/จริง",
        "Currency": "สกุลเงิน",
        "Phone": "เบอรโทรศัพท์",
        "Email": "อีเมล",
        "Website": "เว็บไซต์",
        "URL": "URL หริภาย",
        "Link": "ลิง์ก์",
        "Attachment": "ไฟล์แนบ",
        "File": "ไฟล์",
        "Image": "รูปภาพ",
        "Video": "วิดีโอ",
        "Document": "เอกสาร",
        
        # Common Business Actions
        "Follow up": "ติดตาม",
        "Follow up": "ติดตาม",
        "Reach out": "ติดต่อ",
        "Get in touch": "ติดต่อ",
        "Contact": "ติดต่อ",
        "Notify": "แจั๋",
        "Alert": "แจ้งเตือน",
        "Remind": "เตือน",
        "Assign": "มอบหมาย",
        "Delegate": "มอบหมาย",
        "Escalate": "ส่งต่อผู้มีอบหมายหรือง", "priority": "low", "reason": "Run multi-line Python script"} 
        "Organization": "องค์กร",
        "Organizations": "องค์กร",
        "Client": "ลูกค้า",
        "Clients": "ลูกค้า",
        "Customer": "ลูกค้า",
        "Customers": "ลูกค้า",
        "Contact": "ผู้ติดต่อ",
        "Contacts": "ผู้ติดต่อ",
        "Person": "บุคคล",
        "People": "บุคคล",
        "User": "ผู้ใช้",
        "Users": "ผู้ใช้",
        "Member": "สมาชิก",
        "Members": "สมาชิก",
        "Employee": "พนักงาน",
        "Employees": "พนักงาน",
        "Staff": "พนักงาน",
        "Lead": "ลูกค้ามีศักยษณ์",
        "Leads": "ลูกค้ามีศักยษณ์",
        "Prospect": "ลูกค้าเป้าหมาย",
        "Prospects": "ลูกค้าเป้าหมาย",
        "Partner": "พาร์ทเนอร์",
        "Partners": "พาร์ทเนอร์",
        "Vendor": "ผู้ขาย",
        "Vendors": "ผู้ขาย",
        "Supplier": "ผู้จัดหา",
        "Suppliers": "ผู้จัดหา",
        
        # Sales & Marketing
        "Sales": "การขาย",
        "Marketing": "การตลาดตลา",
        "Campaign": "แคมเปญ",
        "Campaigns": "แคมเปญ",
        "Sale": "การขาย",
        "Revenue": "รายได้",
        "Profit": "กำไร",
        "Loss": "ขาดทุน",
        "Budget": "งบประมาณ",
        "Forecast": "การคาดการณ์",
        "Quota": "โควตา",
        "Target": "เป้าหมาย",
        "Goals": "เป้าหมาย",
        "Metrics": "ตัวชี้วัด",
        
        # Products & Services
        "Product": "สินค้า",
        "Products": "สินค้า",
        "Service": "บริการ",
        "Services": "บริการ",
        "Solution": "โซลัชการ",
        "Solutions": "โซลัชการ",
        "Package": "แพ็กเกจ",
        "Packages": "แพ็กเกจ",
        "Subscription": "การสมัครสมาชิก",
        "Subscriptions": "การสมัครสมาชิก",
        "Plan": "แผนแผน",
        "Plans": "แผนแผน",
        "Tier": "ระดับ",
        "Tiers": "ระดับ",
        
        # Support & Help
        "Support": "การสนับสนุน",
        "Help": "ความช่วย",
        "Ticket": "ตั๋วจ",
        "Tickets": "ตั๋วจ",
        "Case": "เคส",
        "Cases": "เคส",
        "Issue": "ปัญหา",
        "Issues": "ปัญหา",
        "Request": "คำขอ",
        "Requests": "คำขอ",
        "Inquiry": "การสอบถาม",
        "Inquiries": "การสอบถาม",
        "Question": "คำถาม",
        "Questions": "คำถาม",
        
        # CRM Specific
        "Pipeline": "ไปไปไล",
        "Pipelines": "ไปไปไล",
        "Stage": "ขั้นตอน",
        "Stages": "ขั้นตอน",
        "Deal": "เจรจา",
        "Deals": "เจรจา",
        "Proposal": "ข้อเสนอเสนอ",
        "Proposals": "ข้อเสนอเสนอ",
        "Contract": "สัญญา",
        "Contracts": "สัญญา",
        "Agreement": "ข้อตกลงกัน",
        "Agreements": "ข้อตกลงกัน",
        
        # Meeting & Communication
        "Meeting": "การประชุม",
        "Meetings": "การประชุม", 
        "Call": "การโทร",
        "Calls": "การโทร",
        "Email": "อีเมล",
        "Emails": "อีเมล",
        "Message": "ข้อความ",
        "Messages": "ข้อความ",
        "Note": "โนโน",
        "Notes": "โนโน",
        "Comment": "ความ",
        "Comments": "ความ",
        
        # Project Management
        "Project": "โครงการ",
        "Projects": "โครงการ",
        "Task": "งาน",
        "Tasks": "งาน",
        "Activity": "กิจกรรม",
        "Activities": "กิจกรรม",
        "Event": "เหตุการณ์การ",
        "Events": "เหตุการณ์การ",
        "Calendar": "ปฏิทิน",
        "Schedule": "กำหนดเวลา",
        "Appointment": "นัดหมาย",
        "Appointments": "นัดหมาย",
        
        # Financial Terms
        "Price": "ราคาสินค้า",
        "Pricing": "การกำหนดราคา",
        "Invoice": "ใบแจ้ง",
        "Invoices": "ใบแจ้ง",
        "Payment": "การชำระเงิน",
        "Payments": "การชำระเงิน",
        "Cost": "ต้นทุน",
        "Costs": "ต้นทุน",
        "Expense": "ค่าใช้จ่าย",
        "Expenses": "ค่าใช้จ่าย",
        "Tax": "ภาษี",
        "Taxes": "ภาษี",
        
        # Data & Analytics
        "Data": "ข้อมูล",
        "Report": "รายงาน",
        "Reports": "รายงาน",
        "Analytics": "การวิเคราะห์",
        "Insight": "ข้อมูลเชิง",
        "Insights": "ข้อมูลเชิง",
        "Dashboard": "แดชบอร์ด",
        "Dashboard": "แดชบอร์ด",
        
        # General Business Adjectives
        "Active": "ใช้้งานอยู่",
        "Inactive": "ไม่ใช้งาน",
        "Pending": "รอดำเนินการ",
        "Complete": "เสร็จสมบูรณ์",
        "Completed": "เสร็จสมบูรณ์",
        "Cancelled": "ถูกระงาน",
        "Closed": "ปิดแล้ว",
        "Open": "เปิด",
        "Available": "ว่าง",
        "Unavailable": "ไม่ว่าง",
        "Current": "ปัจจุบัน",
        "Previous": "ก่อนหน้า",
        "Next": "ถัดไป",
        "Last": "ล่าสุด",
        "First": "แรก",
        "Latest": "ล่าสุด",
        "Recent": "ล่าสุด",
        
        # Actions & Processes
        "Create": "สร้าง",
        "Update": "อัปเดต",
        "Delete": "ลบ",
        "Edit": "แก้ไข",
        "View": "ดู",
        "Manage": "จัดการ",
        "Control": "ควบคุม",
        "Monitor": "ติดตาม",
        "Track": "ติดตาม",
        "Review": "ตรวจสอบ",
        "Approve": "อนุมัติ",
        "Reject": "ปฏิเสธิ",
        "Accept": "ยอมรับ",
        "Cancel": "ยกเลิก",
        "Archive": "เก็บถาวร",
        "Restore": "คืนค่า",
        
        # Statuses & States
        "Status": "สถานะ",
        "State": "สถานะ",
        "Phase": "เฟส",
        "Progress": "ความคืบหน้า",
        "Result": "ผลลลัพธ์",
        "Outcome": "ผลลลัพธ์",
        "Success": "สำเร็จ",
        "Failure": "ล้มเหลว",
        "Error": "ข้อผิดพลาด",
        "Warning": "คำเตือน",
        "Information": "ข้อมูล",
        "Details": "รายละเอียด",
        
        # Locations & Geography
        "Location": "สถานที่",
        "Branch": "สาขา",
        "Branches": "สาขา",
        "Region": "ภูมิภาค",
        "Regions": "ภูมิภาค",
        "Country": "ประเทศ",
        "Countries": "ประเทศ",
        "Address": "ที่อยู่",
        "Addresses": "ที่อยู่",
        
        # Time & Duration
        "Today": "วันนี้",
        "Yesterday": "เมื่อวานนี้",
        "Tomorrow": "พรุ่งนี้",
        "Daily": "รายวัน",
        "Weekly": "รายสัปดาห์",
        "Monthly": "รายเดือน",
        "Quarterly": "รายไตรมาส",
        "Annual": "รายปี",
        "Yearly": "รายปี",
        "Duration": "ระยะเวลา",
        "Period": "ช่วงเวลา",
        "Timeline": "ไทมไลน์",
        
        # Quality & Performance
        "Quality": "คุณภาพ",
        "Performance": "ประสิทธิ",
        "Efficiency": "ประสิทธิ",
        "Productivity": "ประสิทธิ",
        "Capacity": "ความสามารถ",
        "Availability": "ความพร้อมใช้งาน",
        "Reliability": "ความเชื่อถือ",
        "Security": "ความปลอดภัย",
        
        # Business Concepts
        "Strategy": "ยุทธ์ศาสตร์",
        "Mission": "พันธกิจ",
        "Vision": "วิสัยทัศน์",
        "Value": "คุณค่า",
        "Value Proposition": "คุณค่าเสนอน",
        "Innovation": "นวัตกรรรม",
        "Growth": "การเติบโต",
        "Expansion": "การขยายขยาย",
        "Development": "การพัฒนา",
        "Improvement": "การปรับปรุง",
        "Optimization": "การเพิ่มประสิทธิ",
        "Automation": "การทำให้่อััตโนม",
        
        # Legal & Compliance
        "Policy": "นโยบาย",
        "Policies": "นโยบาย",
        "Procedure": "ขั้นตอน",
        "Procedures": "ขั้นตอน",
        "Regulation": "กฎระเบียบ",
        "Regulations": "กฎระเบียบ",
        "Compliance": "การปฏิบัตินตามกฎหมาย",
        "Audit": "การตรวจสอบ",
        "Review": "การตรวจสอบ",
        
        # Customer Service
        "Service": "บริการ",
        "Support": "การสนับสนุน",
        "Assistance": "การสนับสนุน",
        "Guidance": "แนะนำ",
        "Consulting": "การให้้คำปรึกษา",
        "Training": "การอบรม",
        "Onboarding": "การปรับใช้งาน",
        
        # Communication Channels
        "Channel": "ช่องทาง",
        "Channels": "ช่องทาง",
        "Thread": "กระทู",
        "Threads": "กระทู",
        "Conversation": "การสนทน",
        "Conversations": "การสนทน",
        "Discussion": "การอภิยา",
        "Discussions": "การอภิยา",
        "Chat": "การสนทน",
        "Chats": "การสนทน",
        
        # Business Metrics
        "Score": "คะแนน์",
        "Rating": "การจัดอันดับ",
        "Review": "การประเมิน",
        "Feedback": "ข้อความตอบ",
        "Survey": "แบบสำรวจ",
        "Analysis": "การวิเคราะห์",
        "Summary": "สรุมภาพ",
        "Briefing": "การสรุปรายง",
        
        # Object Types in CRM
        "Lead Score": "คะแนน์ลูกค้ามีศักยษณ์",
        "Lead Source": "แหล่งที่มา",
        "Lead Stage": "ขั้นตอนลูกค้ามีศักยษณ์",
        "Conversion Rate": "อัตราการแปลง",
        "Conversion Rate": "",
        "Customer Lifetime Value": "มูลค่าลูกค้าตลออายุ",
        "Customer Churn Rate": "อัตราสูญ",
        "Net Promoter Score": "คะแนน์แนะนำเสนอ",
        
        # Field Types
        "Text": "ข้อความ",
        "Number": "ตัวเลข",
        "Date": "วันที่",
        "DateTime": "วันที่และเวลา",
        "Boolean": "จริง/ปิด/จริง",
        "Currency": "สกุลเงิน",
        "Phone": "เบอรโทรศัพท์",
        "Email": "อีเมล",
        "Website": "เว็บไซต์",
        "URL": "URL หริภาย",
        "Link": "ลิงก์",
        "Attachment": "ไฟล์แนบ",
        "File": "ไฟล์",
        "Image": "รูปภาพ",
        "Video": "วิดีโอ",
        "Document": "เอกสาร",
        
        # Common Business Actions
        "Follow up": "ติดตาม",
        "Follow up": "",
        "Reach out": "ติดต่อ",
        "Get in touch": "ติดต่อ",
        "Contact": "ติดต่อ",
        "Notify": "แจัโซ",
        "Alert": "แจ้งเตือน",
        "Remind": "เตือน",
        "Assign": "มอบหมาย",
        "Delegate": "มอบหมาย",
        "Escalate": "ส่งต่อผู้มีอบหมายหรือง",
    }

def translate_business_terms():
    """ฟังก์ชันแปลศัพท์ธุรกิจ"""
    
    file_path = r'D:\Project Dear\twenty\packages\twenty-front\src\locales\th-TH.po'
    translations = business_translation_dict()
    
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
    
    print("เริ่มแปลศัพท์ทางธุรกิจ...")
    
    i = 0
    while i < len(lines):
        line = lines[i]
        result_lines.append(line)
        
        if line.startswith('msgid '):
            current_msgid = line[6:].strip('"')
            
        elif line.startswith('msgstr ""') and current_msgid and current_msgid:
            # ตรวจสอบว่าเป็นศัพท์ธุรกิจ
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
        print(f"[OK] แปลศัพท์ธุรกิจเสร็จสิ้น! แปลไปแล้ว {translated_count} รายการ")
        print(f"[SAVE] บันทึกลงไฟล์: {file_path}")
    except Exception as e:
        print(f"[ERROR] เกิดข้อผิดพลาดในการบันทึกไฟล์: {e}")

if __name__ == "__main__":
    translate_business_terms()
