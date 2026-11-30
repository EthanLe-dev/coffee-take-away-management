# Quản lý chuỗi xe cà phê mang đi

Website nội bộ cho chủ chuỗi và nhân viên bán tại xe. Dự án đang ở bước chuẩn bị triển khai local.

| Tài liệu | Nội dung |
|---|---|
| [Yêu cầu nghiệp vụ](./requirements.md) | Phân quyền, vận hành ca và tiêu chí nghiệm thu |
| [Kế hoạch](./PLAN.md) | Chạy local bằng Docker, sau đó triển khai lên VPS |
| [Danh sách công việc](./TASKS.md) | Thứ tự triển khai và kết quả cần kiểm tra cho từng task |
| [Hướng dẫn cho Codex](./AGENTS.md) | Quy ước viết mã và kiểm tra |

Bắt đầu triển khai từ L01. GitHub Actions kiểm tra sự hiện diện, nội dung không rỗng và liên kết tệp tương đối trong các tài liệu khi mở pull request hoặc đẩy thay đổi lên main. Có thể chạy cùng phép kiểm tại thư mục gốc bằng `python .github/scripts/check_docs.py`. Khi bổ sung ứng dụng ở L01, cập nhật CI để chạy các lệnh build và test thực tế.

Dùng `.env.example` cho cấu hình mẫu. Đặt cấu hình riêng trong `.env` và dữ liệu Docker local dưới `.local/` nếu dùng thư mục trên máy thay cho volume.
