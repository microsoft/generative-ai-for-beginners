# เครื่องมือสำหรับ repository

## ส่งออกหลักสูตรเป็น PDF

ใช้ Node.js 22 หรือใหม่กว่า จากรากของ repository ให้เรียกใช้:

```shell
npm ci
npm run pdf:install
npm run convert
```

บน Linux, Playwright อาจต้องใช้ system dependencies ของเบราว์เซอร์ด้วย ติดตั้งสิ่งเหล่านี้
ด้วย `npx playwright install --with-deps chromium`

ตัวแปลงจะอ่านลิงก์บท Markdown ใน `docs/_sidebar.md` ตามลำดับ
แล้วเขียนผลลัพธ์ลงใน `pdf/readme.pdf` แก้ไข `docsifytopdf.js` เพื่อเปลี่ยนไฟล์เนื้อหา
พาธเอาต์พุต ระยะขอบการพิมพ์ หรือโหมดสื่อ รูปภาพของบทที่ใช้พาธสัมพัทธ์จะอ้างอิงจาก
ไดเรกทอรีเดิมของรูปภาพเหล่านั้น ไฟล์ HTML ชั่วคราวจะถูกลบเสมอ รวมถึงกรณีที่เกิดข้อผิดพลาด

การส่งออกใช้ Markdown-it และ Chromium ของ Playwright แทน toolchain
docsify-to-pdf ที่เลิกใช้งานแล้ว โดยจะปิดใช้งาน JavaScript ในเอกสารที่เรนเดอร์

## dependencies ของบทเรียน TypeScript

แอปบทเรียน TypeScript ต้องใช้ Node.js 20 หรือ 22 ขึ้นไป โดยจะ
override เฉพาะ dependency minimatch ของ nodemon ชั่วคราวให้เป็นเวอร์ชัน 11.0.8 หรือใหม่กว่า เนื่องจาก
nodemon 3.1.14 ยังคงร้องขอเวอร์ชัน 10 ที่มีช่องโหว่ ให้ลบ override ออกเมื่อ
nodemon รองรับ minimatch เวอร์ชันที่แก้ไขแล้วจาก upstream

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->