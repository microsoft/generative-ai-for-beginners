# Công cụ kho lưu trữ

## Xuất chương trình học sang PDF

Sử dụng Node.js 22 trở lên. Từ thư mục gốc của kho lưu trữ, chạy:

```shell
npm ci
npm run pdf:install
npm run convert
```

Trên Linux, Playwright cũng có thể cần các phần phụ thuộc hệ thống của trình duyệt. Hãy cài đặt chúng
bằng `npx playwright install --with-deps chromium`.

Bộ chuyển đổi đọc các liên kết đến chương trong Markdown trong `docs/_sidebar.md`, theo thứ tự,
và ghi kết quả vào `pdf/readme.pdf`. Chỉnh sửa `docsifytopdf.js` để thay đổi các tệp nội dung,
đường dẫn đầu ra, lề khi in hoặc chế độ phương tiện. Hình ảnh chương có đường dẫn tương đối được phân giải từ
các thư mục ban đầu của chúng. HTML tạm thời luôn được xóa, kể cả khi xảy ra lỗi.

Quy trình xuất sử dụng Markdown-it và Chromium của Playwright thay cho bộ công cụ
docsify-to-pdf đã ngừng sử dụng. JavaScript trong tài liệu được hiển thị sẽ bị tắt.

## Các phần phụ thuộc của bài học TypeScript

Các ứng dụng bài học TypeScript yêu cầu Node.js 20 hoặc 22 trở lên. Chúng tạm thời
chỉ ghi đè phần phụ thuộc minimatch của nodemon bằng phiên bản 11 vì nodemon 3.1.14
vẫn yêu cầu phiên bản 10. Hãy giữ mọi bản sao minimatch được khóa ở phiên bản 11.0.10 trở lên,
bao gồm cả phần phụ thuộc bắc cầu của glob, vốn không được
ghi đè của nodemon bao phủ. Các phiên bản từ 11.0.6 đến 11.0.9 bị ảnh hưởng bởi
[GHSA-3924-r96c-gp9w](https://github.com/advisories/GHSA-3924-r96c-gp9w?WT.mc_id=academic-105485-koreyst).
Hãy xóa phần ghi đè khi nodemon hỗ trợ phiên bản minimatch đã được vá từ dự án thượng nguồn.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->