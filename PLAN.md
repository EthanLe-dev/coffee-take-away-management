# Kế hoạch xây dựng website quản lý chuỗi xe cà phê mang đi

**Ngày 01/12/2026.** Phạm vi nghiệp vụ và kết quả nghiệm thu theo [requirements.md](./requirements.md), bản 1.2. Các ô dưới đây là công việc dự kiến.

Mục tiêu của giai đoạn 1 là vận hành trọn hai ca bán trên máy cá nhân bằng dữ liệu thử, với chi phí dịch vụ bằng 0. Giai đoạn 2 đưa bản đã nghiệm thu lên VPS khi có ngân sách. Cả hai dùng một website, một địa chỉ đăng nhập và đúng hai giao diện nghiệp vụ, dành cho Chủ chuỗi và Nhân viên.

## Giai đoạn 1 — Xây dựng và vận hành tại local

### Dựng môi trường tương ứng với bản chạy thật

Dùng Docker với container Linux và Docker Compose. Duy trì một cấu hình chung và hai tệp cấu hình bổ sung cho local và VPS. Khi lập trình có thể dùng chế độ tự tải lại mã. Khi nghiệm thu local phải chạy bản build phát hành của Next.js và Go, với cùng đường dẫn, cấu trúc dữ liệu và cách xác thực sẽ dùng trên VPS.

| Thành phần | Chạy trên máy cá nhân | Khi chuyển lên Internet |
|---|---|---|
| Caddy và HTTPS | Dùng tên nội bộ như `cafe.test` trỏ về máy cá nhân. Tin cậy chứng chỉ gốc local của Caddy trên thiết bị thử. Caddy chuyển `/api/*` tới Go-Gin và các đường dẫn giao diện tới Next.js. | Thay tên miền, cấu hình DNS và chứng chỉ phù hợp tên miền thật. Giữ nguyên định tuyến và cookie phiên qua HTTPS. |
| React, Next.js và Go-Gin | Hai giao diện React trong một ứng dụng Next.js. Gin kiểm tra quyền trên từng thao tác, xe, ca và tệp. Giao diện gọi API qua cùng tên miền. | Dùng cùng phiên bản phát hành đã nghiệm thu. Tách riêng bí mật và khóa của môi trường thật. |
| PostgreSQL | Chạy PostgreSQL thật, lưu vào volume bền vững. Các thay đổi cấu trúc được đánh số phiên bản và áp dụng theo thứ tự. Dữ liệu mẫu được nạp bằng tác vụ riêng. | Cùng phiên bản PostgreSQL và cùng bộ thay đổi cấu trúc. Khởi tạo bằng dữ liệu do chủ xác nhận cho ca đầu tiên. |
| Lưu trữ tệp | Dùng kho S3 cục bộ trong Docker, đề xuất SeaweedFS với giao diện S3. Backend dùng cùng thư viện S3 cho thao tác ghi, đọc và xóa tệp. Bucket riêng tư, khóa truy cập chỉ nằm ở backend. | Đổi địa chỉ dịch vụ, bucket và thông tin xác thực sang Cloudflare R2. Kiểm tra các thao tác ứng dụng thực dùng trên R2 thật. |
| Giới hạn yêu cầu | Gin giới hạn yêu cầu đăng nhập và khôi phục ngay tại ứng dụng. Thử cả trường hợp bị giới hạn và nhân viên bán bình thường. | Bật Cloudflare Proxy và quy tắc giới hạn yêu cầu trước Caddy. Việc lọc tại mạng Cloudflare cần kiểm tra riêng trên Internet. |
| Prometheus và Grafana | Prometheus thu số liệu API, lỗi, thời gian lưu đơn và lần sao lưu thành công gần nhất. Grafana dùng bộ biểu đồ được lưu cùng mã nguồn. | Dùng lại biểu đồ, thêm chỉ số máy chủ Linux và kiểm tra khả năng truy cập từ ngoài VPS. |

Tải sẵn mã phụ thuộc và image khi máy có mạng. Khi chạy thử, chỉ mở cổng cần thiết trên máy cá nhân, giữ PostgreSQL và kho tệp trong mạng Docker. Để thử bằng điện thoại, dùng Wi-Fi nội bộ, trỏ tên thử về địa chỉ LAN của máy và tin cậy chứng chỉ local trên điện thoại. Tệp mẫu, phông chữ và các thành phần giao diện cần cho ca bán phải phục vụ được từ local. Có thể thử ngắt Internet trong khi vẫn giữ mạng LAN. [HTTPS local của Caddy](https://caddyserver.com/docs/automatic-https/) · [Phạm vi API S3 được R2 hỗ trợ](https://developers.cloudflare.com/r2/api/s3/api/)

### Thứ tự xây dựng

| Bước | Việc cần làm | Dấu hiệu hoàn thành |
|---|---|---|
| 1. Dựng hệ thống | Tạo cấu hình Compose, image phát hành, cấu hình mẫu, kiểm tra dịch vụ sẵn sàng, lệnh tạo dữ liệu mẫu và hướng dẫn khởi động. Dùng tài khoản thử cho đúng hai vai trò, hai xe và hai ca kế tiếp. | Từ dữ liệu trống có thể dựng lại website. Đăng nhập vào đúng giao diện và khởi động lại các container vẫn còn đơn, phiên bản dữ liệu và tệp. |
| 2. Quản trị và nhận ca | Làm tài khoản, quyền, xe, điểm bán, thời gian hoạt động, phân ca, thực đơn, giá, giảm giá, công thức, nhập/cấp hàng, chấm công và nhận tiền đầu ca. Bảo vệ chức năng xem mật khẩu theo yêu cầu 1.2, ghi nhật ký thao tác nhạy cảm. | Chủ sửa cấu hình trong trang quản trị. Nhân viên mở ngay ca được giao, xác nhận tồn và tiền thực nhận. |
| 3. Bán và bàn giao | Làm đơn mang đi, pha chế, giao ly, thu tiền, hoàn/hủy, hao hụt, cuối ca và xác nhận của người nhận. Ghi nhất quán khoản thu, số lượng sử dụng và tồn từng xe. | Hai nhân viên giao nhận liên tiếp. Mất phản hồi rồi gửi lại đơn giữ đúng một khoản thu và một lần xuất kho. |
| 4. Hoàn thiện nghiệp vụ | Hoàn thành lương, chi phí/công nợ, báo cáo tổng hợp và theo xe, quản lý giấy tờ/thiết bị, báo sự cố kèm ảnh và theo dõi xử lý. Kiểm tra đủ CC-01 đến CC-08 và NV-01 đến NV-05. | Chủ mở được chứng từ từ báo cáo. Ảnh sự cố đọc được theo quyền cả sau khi khởi động lại hệ thống. |
| 5. Tập vận hành | Tự động sao lưu cơ sở dữ liệu và tệp, theo dõi lỗi, giữ cấu hình khôi phục và khóa cần thiết ở nơi bảo vệ riêng. Tập phục hồi vào bộ volume mới và tập quay về phiên bản ứng dụng trước với cơ sở dữ liệu tương thích. | Đo được độ mới của bản sao và thời gian phục hồi. Sau phục hồi, số đơn, tồn, quỹ, bảng lương và tệp đính kèm khớp bộ dữ liệu thử. |

### Điều kiện hoàn thành local

- [ ] Chạy đủ NT-01 đến NT-07 trong requirements.md trên bản build phát hành qua Caddy. Lưu kết quả, lỗi còn mở và phiên bản đã thử.
- [ ] Chạy một ca trên điện thoại qua Wi-Fi nội bộ. Thử hai nhân viên cập nhật cùng đơn, gửi lại thanh toán khi rớt mạng, quyền xem tệp ngoài xe và khởi động lại dịch vụ giữa hai ca.
- [ ] Đối chiếu ví dụ bán hai ly đạt 54.000 đồng và còn 960 g cà phê. Đối chiếu ca thiếu 20.000 đồng và thực giao ca sau 280.000 đồng.
- [ ] Diễn tập khôi phục và so kết quả với mục tiêu đề xuất trong requirements.md (mất tối đa một giờ dữ liệu, khôi phục trong bốn giờ). Ghi rõ giới hạn của bản sao trên cùng máy khi mô phỏng.
- [ ] Bàn giao bộ lệnh dựng, dừng, sao lưu, khôi phục, đổi phiên bản và danh sách biến cấu hình. Chốt phiên bản image tương thích CPU của VPS dự kiến. Có thể tiếp tục dùng bản thử local trong khi chờ kinh phí.

## Giai đoạn 2 — Triển khai VPS và chạy thật

Chỉ bắt đầu thuê dịch vụ khi có ngân sách và bản local đạt các điều kiện trên. Dùng số đo RAM, CPU, dung lượng PostgreSQL và dung lượng bộ giám sát ở giai đoạn 1 để chọn VPS. Tính thêm chi phí tên miền, sao lưu ngoài VPS và R2 theo mức sử dụng.

1. **Chuẩn bị VPS và tên miền.** Cài Docker Engine và Compose, cấu hình cập nhật hệ điều hành, SSH bằng khóa, tường lửa và volume dữ liệu. Chỉ cho phép các dịch vụ cần thiết nhận kết nối từ ngoài. Giới hạn giao diện giám sát cho người vận hành.
2. **Đưa bản phát hành lên.** Triển khai đúng image đã chốt, áp dụng bộ thay đổi PostgreSQL, tạo khóa phiên, khóa cho dữ liệu nhạy cảm và thông tin kết nối riêng. Cấu hình Caddy, DNS và Cloudflare với HTTPS được xác thực tới tận VPS (Full strict). Kiểm tra người dùng đi qua Cloudflare và lưu lượng trực tiếp tới máy chủ được giới hạn phù hợp.
3. **Kiểm tra các dịch vụ chỉ có trên Internet.** Trên bucket R2 riêng tư, thử gửi ảnh từ điện thoại, mở lại theo quyền, thu hồi quyền và đối chiếu tệp sau khôi phục. Thử quy tắc chống spam ở luồng đăng nhập và một loạt đơn hợp lệ trong giờ cao điểm. Nếu bật gửi email khôi phục, thử thư thật đến hộp thư của chủ. Kiểm tra bằng mạng di động ngoài Wi-Fi.
4. **Bảo vệ dữ liệu trước ca đầu.** Thiết lập sao lưu tự động ngoài VPS cho cả PostgreSQL và tệp, bảo vệ bản sao khỏi thao tác xóa ở nơi lưu chính. Cấu hình cảnh báo website ngừng phản hồi, ổ đĩa gần đầy, sao lưu lỗi hoặc quá hạn. Phục hồi thử vào môi trường riêng và đo lại mục tiêu một giờ/bốn giờ trên hạ tầng đã thuê.
5. **Mở bán có đối soát.** Tạo tài khoản thật và nạp dữ liệu chủ đã duyệt. Chạy thử với hai xe và một lượt giao nhận giữa hai ca. Đối chiếu số ly, tiền mặt, chuyển khoản, lượng nguyên liệu và số bàn giao với ghi nhận thực tế. Xác nhận xong mới mở rộng ra xe còn lại.
6. **Xử lý khi phát hành gặp lỗi.** Giữ bản ứng dụng chạy tốt gần nhất và sao lưu trước thay đổi cấu trúc. Nếu có lỗi ảnh hưởng thu tiền hoặc ghi tồn, tạm dừng ghi ở phần bị ảnh hưởng, bảo toàn giao dịch mới, chọn bản ứng dụng tương thích hoặc sửa dữ liệu có đối chiếu. Chỉ mở bán lại sau khi xác nhận số đơn, quỹ và tồn của ca đang chạy.

**Hoàn thành giai đoạn 2** khi hai vai trò dùng được từ điện thoại ngoài Internet qua HTTPS, nghiệm thu nghiệp vụ và đối soát ca thật đã đạt, tệp R2 và chống spam đã kiểm chứng, cảnh báo tới được người vận hành, đồng thời chủ chuỗi có hướng dẫn xử lý mất kết nối, lệch ca và phục hồi khi có sự cố.
