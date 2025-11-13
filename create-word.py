from docx import Document

# สร้างไฟล์ Word
doc = Document()
doc.add_heading('EXERCISE - สัปดาห์ที่ 12 (กลุ่ม L002) Lab: Deployment', level=1)

doc.add_paragraph('ข้อมูลนักศึกษา')
doc.add_paragraph('ชื่อ: ปนัดดา บุกสันเทียะ')
doc.add_paragraph('รหัสนักศึกษา: 67128532')
doc.add_paragraph('กลุ่มเรียน: L002')

doc.add_paragraph('\nPublic GitHub Repository:')
doc.add_paragraph('ลิงก์ไปยัง Source Code: [ใส่ลิงก์ GitHub ของคุณที่นี่]')
doc.add_paragraph('ลิงก์ไปยัง Github Page URL: [ใส่ลิงก์เว็บที่ Deploy แล้วที่นี่]')

doc.add_paragraph('\nหมายเหตุ: ตรวจสอบว่าไฟล์ README.md มีลิงก์ไปยัง Github Page URL ด้วย')

# บันทึกไฟล์ Word
output_name = "w12-67128532-ปนัดดา-บุกสันเทียะ.docx"
doc.save(output_name)

print(f"สร้างไฟล์เสร็จแล้ว: {output_name}")
