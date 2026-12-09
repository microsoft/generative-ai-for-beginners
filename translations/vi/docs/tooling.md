# Công cụ kho mã

## Xuất chương trình học sang PDF

Sử dụng Node.js 22 trở lên. Từ thư mục gốc của kho mã, chạy:

```shell
npm ci
npm run pdf:install
npm run convert
```

Trên Linux, Playwright cũng có thể cần các phần phụ thuộc hệ thống của trình duyệt. Cài đặt chúng
bằng `npx playwright install --with-deps chromium`.

Bộ chuyển đổi đọc các liên kết chương Markdown trong `docs/_sidebar.md` theo thứ tự,
và ghi vào `pdf/readme.pdf`. Chỉnh sửa `docsifytopdf.js` để thay đổi các tệp nội dung,
đường dẫn đầu ra, lề in hoặc chế độ phương tiện. Đường dẫn hình ảnh tương đối được phân giải từ
thư mục gốc của chúng. HTML tạm thời luôn được xóa, kể cả khi xảy ra lỗi.

Quá trình xuất sử dụng Markdown-it và Chromium của Playwright thay cho bộ công cụ
docsify-to-pdf đã ngừng sử dụng. JavaScript trong tài liệu được kết xuất sẽ bị vô hiệu hóa.

## Các phần phụ thuộc của bài học TypeScript

Các ứng dụng bài học TypeScript yêu cầu Node.js 20 hoặc 22 trở lên. Chúng tạm thời
chỉ ghi đè phần phụ thuộc minimatch của nodemon lên phiên bản 11.0.8 trở lên vì
nodemon 3.1.14 vẫn yêu cầu phiên bản 10 có lỗ hổng. Xóa phần ghi đè khi
nodemon hỗ trợ phiên bản minimatch đã được vá ở phía dự án nguồn.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->