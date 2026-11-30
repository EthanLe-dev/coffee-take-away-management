# Hướng dẫn làm việc cho Codex

Áp dụng cho toàn bộ repository website nội bộ quản lý một chuỗi xe cà phê. Người dùng và giao diện nghiệp vụ dùng tiếng Việt. Hệ thống có hai vai trò cố định là Chủ chuỗi và Nhân viên.

## Nhận và hoàn thành công việc

1. Đọc [requirements.md](./requirements.md) để biết hành vi và số liệu cần đạt, [PLAN.md](./PLAN.md) để biết môi trường đích, rồi tìm mã được giao trong [TASKS.md](./TASKS.md). Yêu cầu nghiệp vụ xác định kết quả; thứ tự xây dựng nằm trong TASKS.md. Khi người dùng chốt thay đổi, cập nhật các mục bị ảnh hưởng để ba tài liệu nhất quán.
2. Kiểm tra mã nguồn, thay đổi đang làm và các phụ thuộc của task. Giữ chỉnh sửa của người dùng. Nếu được giao tiếp tục theo kế hoạch, chọn việc chưa xong có đủ phụ thuộc trong giai đoạn đang được phép thực hiện.
3. Làm trọn đường đi mà task mô tả, từ thao tác của người dùng đến dữ liệu lưu bền vững. Dùng lại cấu trúc, lệnh và thư viện đã có. Đặt tên theo nghiệp vụ, viết hàm dễ đọc, trả lỗi có ngữ cảnh; chỉ thêm tầng trừu tượng khi có nhu cầu cụ thể.
4. Chạy phép kiểm ở dòng task và các kiểm tra bị ảnh hưởng. Ghi kết quả thực tế, đánh dấu hoàn thành khi đạt. Nếu thiếu thiết bị hoặc môi trường, ghi rõ phần đã kiểm tra và để mở phần còn lại. Khi bàn giao, nêu mã task, thay đổi, lệnh kiểm tra và phần chưa xác minh.

## Kiến trúc cần giữ

- Một ứng dụng Next.js dùng React cho cả hai giao diện. Gin cung cấp API dưới cùng tên miền qua Caddy. Giao diện nhân viên ưu tiên điện thoại và vào thẳng ca được phân. Khi gửi giao dịch, hiển thị rõ đang gửi, đã ghi nhận hoặc cần tra lại.
- Gin quyết định quyền và nghiệp vụ. PostgreSQL là nguồn chính cho tiền, tồn, đơn, ca và công. Mỗi thay đổi schema đi qua migration có phiên bản; seed dữ liệu minh họa bằng lệnh riêng chạy ở local. Dùng khóa và ràng buộc DB ở nơi cần bảo vệ tính duy nhất hoặc xử lý đồng thời.
- Tệp đi qua backend với bucket riêng tư và cùng giao diện S3 cho cả hai môi trường. Docker Compose dùng cấu hình chung và phần bổ sung theo môi trường. Nghiệm thu bằng image phát hành, Caddy và HTTPS. Dịch vụ, khóa và endpoint thật chỉ cấu hình khi triển khai. Giai đoạn local chạy được qua LAN sau khi tải sẵn phụ thuộc.
- Prometheus và Grafana phục vụ vận hành. Khi ghi log hoặc gắn nhãn số liệu, tránh bí mật, dữ liệu cá nhân và nhãn tăng theo từng đơn/nhân viên.

## Quy tắc phải bảo vệ trong mã

- Xác định danh tính từ phiên đã xác thực. Kiểm tra vai trò, xe, ca và quyền trên đối tượng tại API, kể cả tải tệp hay xuất báo cáo. Chấm công lấy nhân viên từ phiên. Khóa tài khoản và đặt lại mật khẩu làm mất hiệu lực các phiên liên quan.
- Theo đặc tả hiện hành, thao tác chủ xem mật khẩu nội bộ yêu cầu xác thực lại và có nhật ký. Dùng giá trị băm thích hợp cho xác thực và bảo vệ riêng dữ liệu phải giải mã; khóa lấy từ cấu hình bí mật. Không ghi mật khẩu, token, khóa hoặc giá trị giải mã vào log, mã nguồn, báo cáo hay bộ dữ liệu mẫu công khai. Các truy vấn nhận đầu vào phải truyền tham số.
- Lưu tiền VND bằng biểu diễn chính xác. Quy đổi nguyên liệu sang đơn vị chuẩn với độ chính xác xác định. Gắn giá, giảm giá, công thức, xe và điểm bán theo thời điểm giao dịch. Tách giờ làm việc dự kiến, giờ vào/ra thực tế và ca bán; tổng hợp theo ngày nghiệp vụ Việt Nam.
- Ghi doanh thu khi giao món, tiền khi thu và xuất nguyên liệu khi pha xong. Nộp tiền từ xe về chủ là chuyển quỹ. Hủy sau pha phải truy được hao hụt. Thiếu số đầu kỳ khác với số 0 đã kiểm đếm. Chứng từ đã ghi sổ được điều chỉnh bằng nghiệp vụ có liên kết bản gốc.
- Thiết kế các thao tác ghi tiền, kho và bàn giao chịu được gửi lại hoặc hai người cùng thao tác. Dùng giao dịch DB cho các thay đổi phải đi cùng nhau; nhận diện lần gửi để một thao tác nghiệp vụ chỉ được ghi một lần. Nếu một bước liên quan kho tệp thất bại, giữ trạng thái có thể thử lại và xử lý tệp mồ côi.

## Kiểm tra theo loại thay đổi

| Phần thay đổi | Việc cần kiểm tra |
|---|---|
| Backend và DB | Định dạng Go bằng gofmt, chạy go test ./... từ thư mục module và kiểm tra build. Với tiền, kho, phiên hoặc migration, kiểm tra đường đi thật với PostgreSQL, gồm thử lại hoặc đồng thời khi liên quan. |
| Giao diện | Dùng package manager đã chọn và lockfile trong repo. Chạy kiểm tra kiểu, lint, test liên quan và build phát hành bằng các script thực có. Với luồng bán, mở trên màn hình nhỏ và kiểm tra trạng thái lỗi/mất phản hồi. |
| Compose, proxy và lưu trữ | Kiểm tra cấu hình Compose với đúng tệp theo môi trường, chạy qua Caddy, thử khởi động lại dịch vụ, kiểm tra dữ liệu và tệp còn đọc được theo quyền. |
| Nghiệm thu | Đối chiếu số liệu và quyền theo NT-01 đến NT-07 khi phần việc tương ứng đã sẵn sàng. Thử restore vào dữ liệu đích riêng. Bảo toàn volume hiện tại và các giao dịch mới khi thử đổi phiên bản. |

Chỉ triển khai hạ tầng thật theo giai đoạn 2 khi chủ dự án đã giao việc và có ngân sách. Các task local không cần tài khoản dịch vụ trả phí. Chỉ đưa dữ liệu vận hành thật vào hệ thống theo quy trình bàn giao trong PLAN.md.
