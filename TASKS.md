# Công việc triển khai chuỗi xe cà phê

Nguồn nghiệp vụ: [requirements.md](./requirements.md). Kế hoạch hai giai đoạn: [PLAN.md](./PLAN.md). Quy ước triển khai: [AGENTS.md](./AGENTS.md).

Mỗi dòng là một việc có thể giao bằng mã. Cột “Sau” liệt kê các việc cần hoàn thành trước. Với việc nghiệp vụ, bàn giao cả thao tác trên giao diện lẫn xử lý thực tế ở máy chủ. Đánh dấu hoàn thành khi đạt phép kiểm ở cột cuối. Ghi lệnh đã chạy hoặc kết quả kiểm tra thủ công cạnh task khi hoàn thành.

## Giai đoạn 1 — Chạy local

### Dựng nền chạy thử

| Việc | Sau | Đầu ra | Kiểm tra hoàn thành |
|---|---|---|---|
| [ ] L01 | — | Khởi tạo Go-Gin và một ứng dụng Next.js/React; thêm Dockerfile phát hành, Compose chung/local, cấu hình mẫu và hướng dẫn chạy. | Từ checkout sạch, build và khởi động hai dịch vụ; trang web và API kiểm tra trạng thái đều phản hồi. |
| [ ] L02 | L01 | Thêm PostgreSQL, volume, kiểm tra sẵn sàng và công cụ migration đánh phiên bản. | Áp dụng migration từ DB trống, chạy lại an toàn; khởi động lại vẫn giữ dữ liệu. |
| [ ] L03 | L01 | Dựng Caddy HTTPS cho tên miền local, chuyển /api/* tới Gin, phần còn lại tới Next.js. Viết hướng dẫn truy cập qua Wi-Fi. | Mở cả trang và API cùng tên miền với chứng chỉ tin cậy; trình duyệt không cần truy cập cổng backend. |
| [ ] L04 | L01 | Dựng kho S3 local riêng tư, cấu hình backend với endpoint, bucket và khóa theo môi trường. | Backend ghi, đọc, xóa tệp mẫu; khởi động lại vẫn đọc được tệp đã lưu, truy cập ẩn danh bị từ chối. |
| [ ] L05 | L02, L03 | Tài khoản, phiên qua HTTPS, hai vai trò và điều hướng sau đăng nhập; tạo tài khoản mẫu bằng lệnh local riêng. | Chủ và nhân viên vào đúng giao diện; đăng xuất làm phiên hết hiệu lực. Nhân viên chưa được phân ca thấy lý do. |
| [ ] L06 | L05 | Quản trị hồ sơ nhân viên, đổi username, khóa/mở, cấp lại mật khẩu, xác thực lại khi chủ xem mật khẩu; hồ sơ liên hệ và luồng khôi phục chủ. Giới hạn yêu cầu đăng nhập/khôi phục tại Gin. | Đặt lại hoặc khóa làm phiên cũ mất hiệu lực. Nhật ký có người thực hiện, không chứa bí mật. Thử khôi phục bằng dữ liệu local, kiểm tra yêu cầu quá ngưỡng. CC-02. |

### Quản trị và nhận ca

| Việc | Sau | Đầu ra | Kiểm tra hoàn thành |
|---|---|---|---|
| [ ] L07 | L06 | Quản lý xe, lịch sử điểm bán, giờ hoạt động, ca và phân người theo xe. | Hai xe có lịch độc lập; một xe chỉ có một ca bán đang mở, nhiều nhân viên được cùng ca. CC-01. |
| [ ] L08 | L07 | Chấm công vào/ra và luồng chủ duyệt sửa công có lý do. | Danh tính từ phiên; nhân viên không thể ghi giờ thay người khác. NV-01, CC-03. |
| [ ] L09 | L07 | Quản lý món, biến thể, giá theo hiệu lực và giảm giá theo xe, thời gian. | Chủ xem được giá cuối; nhân viên không sửa được giá hoặc chính sách. CC-04. |
| [ ] L10 | L09 | Danh mục nguyên liệu, bao bì, quy đổi, định lượng theo cỡ/món thêm, công thức theo phiên bản và sản lượng mẻ. | Xem được lượng xuất cho một ly; phân biệt tiêu hao nguyên liệu thô và bán thành phẩm. CC-05. |
| [ ] L11 | L10 | Nhà cung cấp, nhận/trả hàng, nhập trực tiếp, chuyển nguồn–đích, nhận thực tế, cảnh báo và điều chỉnh tồn. | Tổng lượng được bảo toàn khi chuyển hoặc nhận thiếu; phân biệt chưa kiểm đếm và đã xác nhận 0. CC-06. |
| [ ] L12 | L07, L11 | Mở ca trên điện thoại, nhập tiền thực đếm, kiểm hàng và xác nhận chênh lệch. Hoàn thiện bộ dữ liệu hai xe, hai ca kế tiếp, giá, công thức và lượng cấp. | Nhân viên thấy đúng xe; nhận ca lần đầu từ số cấp, ghi lại lý do nếu lệch. NV-02. |

### Bán hàng và đối soát

| Việc | Sau | Đầu ra | Kiểm tra hoàn thành |
|---|---|---|---|
| [ ] L13 | L09, L12 | Lập đơn, chọn món/tùy chọn, bán nhanh, pha và giao ly. Lưu xe, điểm bán, giá và phiên bản công thức áp dụng. | Pha xong trừ đúng tồn một lần. Hai người cùng sửa đơn thấy xung đột. NV-03. |
| [ ] L14 | L13 | Thu mặt/chuyển khoản/kết hợp, theo dõi trả trước, ghi doanh thu khi giao và in phiếu nếu có thiết bị. | Gửi lại xác nhận sau rớt mạng giữ đúng một khoản thu; hai ly theo NT-03 đạt 54.000 đồng, tồn 960 g. |
| [ ] L15 | L14 | Yêu cầu hủy/hoàn từ xe, chủ duyệt, liên kết tiền hoàn và hao hụt với đơn gốc. | Hủy trước pha không trừ kho; hủy sau pha chỉ ghi một phần tiêu hao. Kiểm tra đơn đã thu một phần. |
| [ ] L16 | L14 | Sổ thu chi, nộp tiền từ xe về chủ, chi phí, công nợ nhà cung cấp và phiếu đối chiếu. | Chuyển tiền nội bộ không tăng doanh thu; truy được phiếu từ khoản thu, chi hoặc dư nợ. CC-07. |
| [ ] L17 | L15, L16 | Bàn giao cuối ca và xác nhận của người nhận; xử lý đơn đang mở, hàng trả, hao hụt và ca cuối ngày. | NT-04 ra thiếu 20.000 đồng và tiền giao 280.000 đồng; ca sau thấy đúng tiền và hàng thực giao. NV-04. |
| [ ] L18 | L08, L16 | Bảng lương theo giờ/ca/tháng, phụ cấp, thưởng, tạm ứng, duyệt và ghi nhận chi lương. | Từ bảng lương truy được công đã duyệt; ghi nhận chi trả lại không nhân đôi chi phí. CC-03, NT-07. |
| [ ] L19 | L04, L07 | Báo sự cố có ảnh, chủ xử lý, nhân viên xem kết quả; kiểm tra quyền đọc tệp tại từng lần truy cập. | Hoàn thành NT-06, tài khoản ngoài phạm vi không tải được ảnh. CC-08, NV-05. |
| [ ] L20 | L19 | Hồ sơ thiết bị theo xe, giấy tờ, hợp đồng, tệp và lịch bảo trì/hết hạn. | Chủ tìm được tệp và hạng mục sắp đến hạn; di chuyển thiết bị giữ lịch sử. CC-08. |
| [ ] L21 | L15, L16, L17, L18, L19 | Tổng quan chủ, báo cáo và xuất dữ liệu theo xe, điểm, món, ca, nhân viên và kỳ. | Doanh thu theo điểm và xe khớp kể cả khi xe chuyển điểm; truy được chứng từ, ca lệch và sự cố từ tổng quan. CC-07, NT-05. |

### Vận hành và nghiệm thu local

| Việc | Sau | Đầu ra | Kiểm tra hoàn thành |
|---|---|---|---|
| [ ] L22 | L04, L14 | Tác vụ sao lưu DB và tệp, bảo vệ khóa phục hồi, hướng dẫn phục hồi vào volume mới. | Phục hồi dữ liệu thử độc lập; ghi thời điểm bản sao và thời gian khôi phục, đối chiếu quỹ, tồn, tệp. |
| [ ] L23 | L14, L22 | Thu số liệu API, lỗi, thời gian lưu đơn, lần sao lưu gần nhất bằng Prometheus; đóng gói biểu đồ Grafana. | Tạo giao dịch và bản sao thử, thấy số liệu cập nhật; biểu đồ tồn tại khi dựng lại. |
| [ ] L24 | L17, L20, L21, L23 | Nghiệm thu toàn bộ bản build phát hành qua Caddy. Ghi kết quả từng NT-01 đến NT-07, phiên bản và lỗi còn mở. | Chạy hai ca, hai xe, thử qua điện thoại/LAN khi ngắt Internet, ngoại lệ phân quyền và gửi lại. Sau phục hồi đối chiếu thêm bảng lương, ảnh và quyền truy cập. |
| [ ] L25 | L24 | Đóng gói bản đã thử, Compose cho VPS, hướng dẫn dựng/dừng/khôi phục/quay về bản tương thích và biến cấu hình. | Diễn tập quay lại bản cũ giữ được đơn mới. Ghi số đo tài nguyên, kiến trúc CPU hỗ trợ, mức đạt mục tiêu mất tối đa 1 giờ dữ liệu và khôi phục trong 4 giờ. |

## Giai đoạn 2 — Chạy thật trên Internet

Chỉ thực hiện các thao tác trên hạ tầng thật khi đã hoàn tất local, chủ dự án có ngân sách và giao triển khai. Nếu chưa có VPS, tên miền hoặc thiết bị thực để xác minh, giữ task tương ứng ở trạng thái mở.

| Việc | Sau | Đầu ra | Kiểm tra hoàn thành |
|---|---|---|---|
| [ ] P01 | L25 | Chốt cấu hình và chi phí từ số đo local; chuẩn bị VPS Linux, SSH bằng khóa, firewall, volume, Docker Engine và Compose. | Xác nhận máy đúng cấu hình, dịch vụ nội bộ chỉ truy cập được từ phạm vi dự kiến. |
| [ ] P02 | P01 | Triển khai image đã nghiệm thu, migration và bí mật riêng; cấu hình tên miền, Caddy, Cloudflare Proxy và Full (strict). | HTTPS hoạt động qua 4G/5G, hạn chế truy cập trực tiếp tới origin, hai vai trò vào đúng giao diện. |
| [ ] P03 | P02 | Cấu hình R2 riêng tư, chống spam ở Cloudflare và kênh khôi phục thật nếu bật. | Thử gửi và đọc ảnh đúng quyền, xác nhận thu hồi quyền, kiểm tra giới hạn đăng nhập và bán hàng hợp lệ giờ cao điểm. |
| [ ] P04 | P03 | Sao lưu ngoài VPS độc lập với nơi lưu chính; theo dõi máy Linux, cảnh báo ổ đĩa, bản sao quá hạn và website mất kết nối từ bên ngoài. | Thực nhận cảnh báo thử; phục hồi DB và tệp vào môi trường riêng, đo và xác nhận mục tiêu 1 giờ/4 giờ. |
| [ ] P05 | P04 | Tạo tài khoản, nạp tồn, quỹ, thực đơn, định lượng và ca đã được chủ xác nhận. Chạy thật giới hạn hai xe và hai ca liên tiếp. | Đối chiếu phiếu bán, tiền mặt, chuyển khoản, hàng cuối ca, tiền giao nhận; ghi nhận kết quả cùng chủ chuỗi. |
| [ ] P06 | P05 | Bàn giao vận hành và mở rộng các xe sau khi chủ xác nhận. Chuẩn bị phương án tạm dừng ghi và quay về phiên bản tương thích khi phát hành lỗi. | Người vận hành tra được giao dịch chưa rõ kết quả, xử lý ca lệch, tìm bản sao và thực hiện đúng quy trình phục hồi mà vẫn bảo toàn giao dịch mới. |
