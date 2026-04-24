# Hướng dẫn chi tiết: Hệ thống Đối soát Chuyển khoản Tự động

Dự án này được thiết kế để giúp các chủ shop, doanh nghiệp nhỏ tự động hóa quy trình xác nhận thanh toán qua ngân hàng (Casso/SePay) và đồng bộ dữ liệu với Google Sheets.

## 🚀 Quy trình thiết lập nhanh

### 1. Chuẩn bị tài khoản API
Bạn cần có 3 thành phần chính:

#### a. Casso.vn hoặc SePay.vn (Để lấy giao dịch ngân hàng)
- Đăng ký tài khoản tại [Casso.vn](https://casso.vn) hoặc [SePay.vn](https://sepay.vn).
- Kết nối tài khoản ngân hàng của bạn.
- Vào phần **Cài đặt API** -> Tạo **API Key**.
- Lưu API Key này vào file `.env`.

#### b. Telegram Bot (Để nhận thông báo)
- Chat với [@BotFather](https://t.me/botfather) trên Telegram để tạo Bot mới.
- Copy **API Token** được cấp.
- Để lấy `CHAT_ID`, bạn có thể chat với [@userinfobot](https://t.me/userinfobot) hoặc thêm bot của bạn vào Group và lấy ID Group qua các tool hỗ trợ.
- Điền Token và Chat ID vào `.env`.

#### c. Google Sheets API (Để lưu trữ dữ liệu)
- Truy cập [Google Cloud Console](https://console.cloud.google.com/).
- Tạo một Project mới.
- Bật **Google Sheets API** và **Google Drive API**.
- Vào phần **Credentials** -> **Create Credentials** -> **Service Account**.
- Sau khi tạo xong, vào tab **Keys** của Service Account đó -> **Add Key** -> **Create new key (JSON)**.
- Tải file JSON về, đổi tên thành `service_account.json` và bỏ vào thư mục dự án.
- **QUAN TRỌNG**: Mở file Google Sheet của bạn, nhấn nút **Share** và mời Email của Service Account (có dạng `xxx@yyy.iam.gserviceaccount.com`) với quyền **Editor**.

---

### 2. Cấu hình kỹ thuật

1. **Cài đặt Python**: Đảm bảo máy đã cài Python 3.8 trở lên.
2. **Cài đặt thư viện**:
   ```bash
   pip install -r requirements.txt
   ```
3. **File .env**: Đảm bảo file `.env` đã có đủ các khóa:
   ```env
   CASSO_API_KEY=...
   TELEGRAM_BOT_TOKEN=...
   TELEGRAM_CHAT_ID=...
   GOOGLE_SHEET_ID=... # Lấy từ URL của Sheet (Dãy ký tự giữa /d/ và /edit)
   GOOGLE_SERVICE_ACCOUNT_FILE=service_account.json
   ```

---

### 3. Cấu trúc Google Sheet mẫu
Hàng đầu tiên của Sheet phải chứa các Header sau (chính xác từng chữ):
| Content | Status | Paid At |
| :--- | :--- | :--- |
| DH001 | Pending | |
| DH002 | Pending | |

- **Content**: Chứa mã đơn hàng mà khách sẽ nhập vào nội dung chuyển khoản. Chương trình sẽ tìm mã này trong mô tả giao dịch ngân hàng.
- **Status**: Chương trình sẽ tự động đổi từ `Pending` (hoặc trống) sang `Đã thanh toán`.

---

### 4. Vận hành
- Chạy file `start.bat` trên Windows hoặc lệnh `python main.py`.
- Chương trình sẽ chạy ngầm và quét giao dịch mỗi 5 phút.
- File `processed_txns.txt` sẽ được tạo ra để lưu các giao dịch đã xử lý, giúp tránh gửi thông báo trùng lặp khi khởi động lại.

---

## 🛠 Tùy chỉnh (dành cho Developer)
- **Tần suất quét**: Thay đổi biến `POLL_INTERVAL` trong file `main.py` (đơn vị: giây).
- **Log**: Kiểm tra lỗi trong cửa sổ Console hoặc file Log nếu bạn cấu hình thêm.
- **Logic so khớp**: Bạn có thể sửa hàm `match_transaction` trong `processor.py` để thay đổi cách so khớp nội dung (ví dụ: dùng Regex để chặt chẽ hơn).

## 📄 Giấy phép
Dự án được cung cấp dưới dạng mã nguồn mở. Bạn có thể tự do chỉnh sửa và sử dụng cho mục đích cá nhân hoặc thương mại.
