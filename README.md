# 🏦 Bank Automation GSD (Casso/SePay to Google Sheets)

![Version](https://img.shields.io/badge/version-1.0.0-blue)
![Python](https://img.shields.io/badge/python-3.8%2B-green)

**Bank Automation GSD** là công cụ tự động hóa quy trình xác nhận thanh toán qua ngân hàng tại Việt Nam. Công cụ theo dõi lịch sử giao dịch từ Casso/SePay, đối soát với mã đơn hàng trên Google Sheets, và gửi thông báo xác nhận qua Telegram.

## ✨ Tính năng nổi bật
- 🔍 **Đối soát tự động**: Tự động so khớp nội dung chuyển khoản với danh sách đơn hàng.
- 📝 **Đồng bộ Google Sheets**: Cập nhật trạng thái thanh toán và thời gian thực vào bảng tính.
- 🔔 **Thông báo Telegram**: Gửi xác nhận thành công ngay lập tức cho chủ shop/admin.
- 🚀 **Dễ dàng triển khai**: Có sẵn file `.bat` để chạy nhanh trên Windows.
- 🛡️ **An toàn & Minh bạch**: Quản lý API Key qua file `.env`, mã nguồn mở hoàn toàn.

## 🛠️ Yêu cầu hệ thống
- Python 3.8+
- Tài khoản Casso.vn hoặc SePay.vn
- Google Cloud Project (Service Account)
- Telegram Bot Token

## 🚀 Hướng dẫn cài đặt

1. **Clone dự án**:
   ```bash
   git clone <your-repo-url>
   cd Bank_Automation_GSD
   ```

2. **Cài đặt thư viện**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Cấu hình**:
   - Copy `.env.example` thành `.env`.
   - Điền các thông tin API Key, Sheet ID và Telegram Token vào `.env`.
   - Bỏ file mật mã Google `service_account.json` vào thư mục gốc.

4. **Chạy ứng dụng**:
   - **Windows**: Click đúp vào `start.bat`.
   - **Linux/Mac**: `python3 main.py`.

## 📖 Hướng dẫn chi tiết
Xem tài liệu hướng dẫn đầy đủ cách lấy API Key và cấu hình Google Cloud tại: **[INSTRUCTION.md](./INSTRUCTION.md)**

## 📂 Cấu trúc dự án
```text
├── clients/          # Các module kết nối API (Bank, Sheets, Telegram)
├── main.py           # Luồng xử lý chính
├── processor.py      # Logic đối soát và xử lý dữ liệu
├── start.bat         # File chạy nhanh cho Windows
├── .env.example      # Mẫu file cấu hình
└── requirements.txt  # Danh sách thư viện cần thiết
```

## 🤝 Đóng góp
Mọi ý đóng góp hoặc báo lỗi vui lòng mở **Issue** hoặc gửi **Pull Request**.

---
*Phát triển bởi Antigravity AI Assistant.*
