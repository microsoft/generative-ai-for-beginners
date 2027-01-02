# Thiết lập trên đám mây ☁️ – GitHub Codespaces

**Hãy dùng hướng dẫn này nếu bạn không muốn cài đặt bất cứ thứ gì trên máy.**  
Codespaces cung cấp cho bạn một phiên bản VS Code miễn phí chạy trên trình duyệt, với tất cả các phần phụ thuộc đã được cài đặt sẵn.

---

## 1.  Vì sao chọn Codespaces?

| Lợi ích | Ý nghĩa đối với bạn |
|---------|----------------------|
| ✅ Không cần cài đặt | Hoạt động trên Chromebook, iPad, máy tính ở phòng máy trường học… |
| ✅ Dev container được tạo sẵn | Đã có sẵn Python 3, Node.js, .NET, Java |
| ✅ Hạn mức miễn phí | Tài khoản cá nhân được **120 giờ lõi / 60 GB-giờ mỗi tháng** |

> 💡 **Mẹo**  
> Giữ hạn mức của bạn không bị cạn bằng cách **dừng** hoặc **xóa** các Codespace không hoạt động  
> (Xem ▸ Bảng lệnh ▸ *Codespaces: Dừng Codespace*).

---

## 2.  Tạo một Codespace (chỉ với một cú nhấp)

1. **Tạo bản fork** kho lưu trữ này (ở góc trên bên phải **Fork** nút).  
2. Trong bản fork của bạn, hãy nhấp vào **Code ▸ Codespaces ▸ Create codespace on main**.  
   ![Hộp thoại hiển thị các nút để tạo Codespace](../../../translated_images/vi/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

✅ Cửa sổ VS Code trên trình duyệt sẽ mở ra và dev container bắt đầu được tạo.
Việc này mất **~2 phút** trong lần đầu tiên.

## 3. Thêm khóa API (theo cách an toàn)

### Tùy chọn A: Codespaces Secrets — Được khuyến nghị

1. ⚙️ Biểu tượng bánh răng -> Bảng lệnh-> Codespaces : Quản lý bí mật người dùng -> Thêm bí mật mới.
2. Tên: OPENAI_API_KEY
3. Giá trị: dán khóa của bạn → Thêm bí mật

Vậy là xong—mã của chúng ta sẽ tự động nhận khóa.

### Tùy chọn B: tệp .env (nếu bạn thực sự cần dùng)

```bash
cp .env.copy .env
code .env         # fill in OPENAI_API_KEY=your_key_here
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->