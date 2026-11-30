# Yêu cầu website quản lý nội bộ chuỗi xe cà phê mang đi

**Bản 1.2 · 30/11/2026 · Bàn giao cho đội IT**

## 1. Phạm vi và cách vào làm việc

Một website phục vụ một chuỗi xe cà phê, dùng chung một địa chỉ đăng nhập. Hệ thống có đúng hai vai trò và hai giao diện nghiệp vụ cố định. Mỗi tài khoản có một vai trò. Sau khi đăng nhập, **Chủ chuỗi** vào màn hình điều hành toàn chuỗi, **Nhân viên** vào màn hình ca làm tại xe được phân. Các tác vụ pha chế, thu tiền và bàn giao nằm trong cùng giao diện nhân viên.

Khi bàn giao để chạy thật, IT cung cấp tài khoản chủ và nạp dữ liệu vận hành thực tế đã được chủ xác nhận cho ca đầu tiên (xe, điểm bán, nhân viên, ca, món, giá và các số đầu kỳ đã biết). Chủ có thể bổ sung hoặc chỉnh sửa trực tiếp trong giao diện quản trị bất cứ lúc nào. Đăng nhập lần đầu đi thẳng vào công việc như các lần sau. Nếu thiếu dữ liệu, chỉ nghiệp vụ phụ thuộc hiển thị lý do cụ thể. Ví dụ nhân viên chưa được phân ca vẫn vào được tài khoản và thấy thông báo để liên hệ chủ. Số tồn chưa kiểm đếm phải hiển thị riêng với số tồn bằng 0 đã xác nhận.

## 2. Giao diện Chủ chuỗi

Trang đầu hiển thị xe đang hoạt động, doanh thu trong ngày, ca chờ bàn giao, chênh lệch quỹ hoặc tồn và sự cố cần xử lý. Từ từng số tổng hợp, chủ mở được xe, ca và chứng từ liên quan.

| Mã | Phạm vi | Chủ chuỗi có thể thực hiện |
|---|---|---|
| CC-01 | Địa điểm, xe và giờ hoạt động | Khai báo địa điểm hoặc xe mới, gắn xe với điểm bán theo thời gian, sửa giờ mở/đóng theo ngày, tạm ngừng hoạt động và phân ca. Di chuyển xe giữ nguyên địa điểm trên các đơn đã bán. |
| CC-02 | Tài khoản và nhân viên | Tạo, đổi tên đăng nhập, đặt lại mật khẩu, khóa/mở tài khoản nhân viên. Quản lý hồ sơ, phân nhân viên theo xe và ca. Giữ mã nhân viên ổn định để truy được lịch sử khi đổi tên hoặc nghỉ việc. |
| CC-03 | Giờ công và lương | Đối chiếu lịch phân ca với giờ vào/ra thực tế. Duyệt điều chỉnh có lý do. Tính lương theo giờ/ca/tháng, phụ cấp, thưởng và tạm ứng; chốt bảng lương và đối chiếu lần chi trả. |
| CC-04 | Thực đơn, giá và giảm giá | Quản lý món, cỡ ly, tùy chọn, món thêm, giá bán và ngày hiệu lực. Thiết lập điều kiện, mức giảm, thời gian và xe áp dụng. Xem trước giá cuối; lưu giá và mức giảm thực tế trên đơn. |
| CC-05 | Công thức | Khai định lượng nguyên liệu và bao bì theo món, cỡ và món thêm, quy đổi đơn vị mua sang đơn vị dùng. Lưu phiên bản có ngày hiệu lực. Với trà ủ hoặc nguyên liệu sơ chế theo mẻ, theo dõi lượng thực thu để tránh trừ nguyên liệu thô hai lần. |
| CC-06 | Tồn kho, xuất nhập hàng | Quản lý nhà cung cấp, mua/nhận, trả hàng, nhập trực tiếp tại xe, cấp từ điểm tập kết và chuyển giữa các xe. Theo dõi tồn, mức cảnh báo, hàng đang giao và hao hụt. Đối chiếu số nhân viên kiểm đếm, duyệt điều chỉnh bằng chứng từ có lý do. |
| CC-07 | Thu chi và báo cáo | Theo dõi doanh thu, giảm giá, hoàn tiền, tiền mặt, chuyển khoản, giá vốn, lãi gộp, chi phí và công nợ. So sánh theo xe, điểm bán, món, ca, nhân viên và kỳ; xuất báo cáo. Duyệt hủy/hoàn, đối chiếu tiền bàn giao và truy về giao dịch gốc. |
| CC-08 | Sự cố, giấy tờ và thiết bị | Nhận báo cáo từ xe, ghi hướng xử lý, cập nhật trạng thái và kết quả. Quản lý hợp đồng, giấy tờ điểm bán, tài sản gắn với xe, thời hạn và lịch bảo trì. |

Chỉ tài khoản Chủ chuỗi được chỉnh danh mục, cấu hình, giá, công thức, chính sách giảm giá, giờ hoạt động và lương. Theo quy tắc tài khoản nội bộ đã chốt, chủ có thể xem mật khẩu nhân viên sau khi xác thực lại. Nhân viên được thông báo về quyền này khi đặt mật khẩu. Mật khẩu tạm phải đổi trước khi làm việc. Chủ thiết lập được email chính, số điện thoại và email khôi phục trong hồ sơ quản trị.

## 3. Giao diện Nhân viên

Màn hình ưu tiên điện thoại, luôn hiển thị xe, điểm bán và ca hiện tại. Nếu được phân nhiều ca, nhân viên chọn trong lịch của chính mình.

| Mã | Tác vụ | Nhân viên thực hiện |
|---|---|---|
| NV-01 | Chấm công cá nhân | Ghi giờ vào và giờ ra cho chính mình. Hệ thống lấy danh tính từ phiên đăng nhập, lưu giờ thực tế, xe và ca. Nhân viên báo sai sót để chủ duyệt điều chỉnh. |
| NV-02 | Nhận ca | Đếm tiền mặt, kiểm tồn nguyên liệu và bao bì, đối chiếu bàn giao trước hoặc số cấp đầu ca. Xác nhận số thực nhận và ghi lý do nếu lệch. |
| NV-03 | Pha chế, bán hàng, thu tiền | Chọn món, cỡ, tùy chọn, xem giá và mức giảm chủ đã cấu hình. Theo dõi đơn theo số tại xe, pha, giao ly, thu tiền mặt/chuyển khoản/kết hợp và in phiếu nếu có thiết bị. Có thao tác bán nhanh cho một người vừa bán vừa pha. Gửi yêu cầu cho chủ khi cần hoàn tiền hoặc xử lý món đã pha bị hủy. |
| NV-04 | Bàn giao cuối ca | Kiểm lại nguyên liệu, bao bì, tiền thực đếm và đơn còn mở. Ghi tiền nộp về, tiền lẻ và hàng để lại xe, hàng trả, hao hụt, chênh lệch và ghi chú. Ca sau xác nhận số thực nhận bằng tài khoản người nhận. Nếu là ca cuối ngày, lưu trạng thái chờ chủ hoặc ca kế tiếp xác nhận. |
| NV-05 | Báo sự cố | Gửi mô tả, thời điểm, xe, ca, ảnh nếu có và liên kết đơn hoặc thiết bị liên quan. Ví dụ máy pha hỏng, thiếu nguyên liệu hoặc khách đã chuyển khoản nhưng chưa đối soát được. Xem tiến độ xử lý báo cáo mình đã gửi. |

## 4. Dữ liệu, phân quyền và đối soát

- Phân biệt giờ hoạt động của xe, lịch ca được phân và giờ công thực tế từng người. Một xe có một ca bán đang mở tại một thời điểm. Nhiều nhân viên có thể cùng làm ca đó và chấm công độc lập.
- Kiểm tra quyền tại máy chủ cho từng thao tác, tệp và báo cáo. Nhân viên chỉ thao tác trên ca/xe được phân và hồ sơ chấm công của mình. Khóa tài khoản hoặc đặt lại mật khẩu phải thu hồi phiên đang mở. Ghi nhật ký thao tác nhạy cảm, bảo vệ khóa giải mã và loại mật khẩu khỏi nhật ký, danh sách và tệp xuất.
- Ghi doanh thu theo món đã giao, thực thu theo thời điểm nhận tiền và xuất nguyên liệu một lần khi pha xong. Tách món hủy trước pha khỏi món đã pha phải ghi hao hụt. Đổi giá hay công thức giữ nguyên giao dịch cũ. Báo cáo chỉ rõ phần còn thiếu giá vốn.
- Đối chiếu tiền mặt trước bàn giao bằng tiền đầu ca cộng thu mặt trừ chi mặt và hoàn tiền mặt. Sau khi trừ số nộp về chủ, số còn giữ được chuyển sang bàn giao sau. Chuyển khoản đối soát riêng. Xuất chuyển nội bộ bảo toàn tổng lượng tại nguồn, đích và đang chuyển. Chứng từ đã ghi sổ được sửa bằng phiếu điều chỉnh.
- Khi mất kết nối, hiển thị trạng thái gửi và cho tra lại kết quả. Gửi lại đơn, thanh toán hoặc bàn giao chỉ ghi nhận một lần. Hai người cùng sửa đơn phải thấy xung đột. Sao lưu cả dữ liệu và tệp, kiểm tra khôi phục bằng cách đối chiếu tồn và quỹ. Mục tiêu đề xuất là mất tối đa một giờ dữ liệu và khôi phục trong bốn giờ.

## 5. Nghiệm thu tại xe

| Mã | Thao tác kiểm thử | Kết quả bắt buộc |
|---|---|---|
| NT-01 | Đăng nhập lần đầu bằng chủ và nhân viên đã được phân ca. | Chủ thấy tổng quan chuỗi, nhân viên thấy đúng ca và có thể chấm công, nhận ca, bán món ngay bằng dữ liệu đã bàn giao. |
| NT-02 | Hai nhân viên cùng ca chấm công. Một người thử ghi giờ ra cho người kia, đổi giá hoặc mở báo cáo lương qua yêu cầu trực tiếp. | Giờ công mỗi người gắn với tài khoản của họ. Máy chủ từ chối cả ba thao tác ngoài quyền. |
| NT-03 | Chủ thêm xe và điểm bán, đặt giờ hoạt động, phân ca, cấp 1 kg cà phê và đặt giảm giá 10% cho món giá 30.000 đồng tại xe. Nhân viên nhận ca rồi bán hai ly, mỗi ly dùng 20 g. Gửi lại xác nhận do gián đoạn mạng. | Đơn có doanh thu 54.000 đồng sau khi giao, tồn xe còn 960 g. Mỗi khoản thu và lần xuất chỉ ghi một lần. |
| NT-04 | Đầu ca có 500.000 đồng. Thu mặt 700.000, thu chuyển khoản 200.000, chi mặt 100.000. Đếm cuối ca được 1.080.000 và nộp về chủ 800.000. | Quỹ mặt dự kiến trước bàn giao là 1.100.000 đồng, thiếu 20.000 có ghi lý do. Ca sau xác nhận thực nhận 280.000 đồng cùng lượng nguyên liệu còn lại. |
| NT-05 | Xe A đổi điểm giữa ca, xe B tiếp tục bán tại điểm cũ. Mở báo cáo theo xe và theo điểm, sau đó nhân viên A thử mở đơn của B ngoài phạm vi phân công. | Tổng doanh thu theo hai cách lọc khớp nhau. Đơn trước khi di chuyển giữ đúng điểm bán cũ. Máy chủ từ chối quyền xem đơn B. |
| NT-06 | Nhân viên gửi ảnh máy xay hỏng tại xe. Chủ mở sự cố, ghi phương án xử lý và xác nhận hoàn tất. | Chủ thấy báo cáo đúng xe, ca, người gửi và thời điểm. Nhân viên theo dõi được kết quả ngay trên giao diện ca làm. |
| NT-07 | Chủ điều chỉnh công có lý do, chốt lương và ghi phiếu chi. Khôi phục bản sao thử rồi đối chiếu ca, kho, quỹ và tệp sự cố. | Bảng lương truy được về giờ công và phiếu chi, chi phí chỉ tính một lần. Dữ liệu và tệp đã sao lưu đọc được theo đúng quyền. |

## 6. Bàn giao

IT bàn giao website với hai giao diện trên, tài khoản chủ, dữ liệu vận hành đã đối chiếu, hướng dẫn ngắn theo vai trò và kết quả kiểm thử. Chạy thử trọn một lượt giao nhận giữa hai ca liên tiếp và so sánh báo cáo ít nhất hai xe. Trước khi chạy thật, chủ xác nhận danh sách xe, lịch ca, thực đơn, định lượng, tồn và tiền ban đầu, cách tính lương, phương thức thu tiền và thiết bị tại xe.
