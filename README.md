# Kế hoạch cá nhân – VIETSEA

App quản lý việc, mục tiêu và tài chính cá nhân. Chạy trên trình duyệt, cài được lên điện thoại và máy tính như một ứng dụng.

## Có gì trong app

- **Tổng quan:** ảnh đại diện, logo, các số liệu chính về việc, mục tiêu và tiết kiệm trong tháng.
- **Việc:** chia thành việc Cá nhân và việc Công ty, có hạn chót, mức ưu tiên và nhóm. Việc tự xếp theo Quá hạn, Hôm nay, Ngày mai, Tuần này.
- **Mục tiêu:** mỗi mục tiêu có hạn chót, được chia thành các giai đoạn nhỏ, tiến độ hiện bằng vòng tròn. Bước nào chưa làm kịp thì tự dồn sang giai đoạn sau để làm bù, kèm nhắc nhở.
- **Tài chính:** thu chi chia theo 6 hũ (55% thiết yếu, 10% đầu tư, 10% tiết kiệm, 10% hưởng thụ, 10% phát triển, 5% cho đi). Hũ nào sắp hết hoặc vượt mức thì app báo. Tiền tiết kiệm phải giữ tối thiểu 10%. Có so sánh với tháng trước.
- Hai giao diện sáng và tối, chuyển bằng nút gạt.

## Hai phiên bản

| | Bản trên Claude | Bản này (GitHub) |
|---|---|---|
| Việc, mục tiêu, tài chính 6 hũ, so sánh tháng | Có | Có |
| Đồng bộ giữa điện thoại và máy tính | Có | Không, mỗi máy lưu riêng |
| Lịch hẹn từ Google Calendar | Có | Không |
| Chụp hóa đơn, chụp ghi chú để lấy thông tin | Có | Không |
| Claude lập kế hoạch cho từng giai đoạn của mục tiêu | Có | Không, tự thêm bước |
| Dùng khi không có mạng | Không | Có |

Dữ liệu của hai bản tách riêng, không tự chuyển qua lại.

## Cách dùng

**Trên máy tính:** bấm nút **Code → Download ZIP** trên trang GitHub, giải nén, rồi mở tệp `index.html` bằng Chrome hoặc Edge.

**Cài như ứng dụng trên điện thoại:** app cần chạy trên một địa chỉ web (https), ví dụ qua GitHub Pages. Kho này đang để riêng tư, nên với tài khoản GitHub miễn phí thì chưa bật được GitHub Pages. Có hai cách:
1. Chuyển kho sang công khai rồi bật Pages (Settings → Pages → Branch: main). Ai có link cũng xem được code, nhưng dữ liệu của anh vẫn chỉ nằm trên máy anh.
2. Đưa thư mục lên một dịch vụ lưu trữ web khác, như Netlify hoặc Cloudflare Pages.

Mở địa chỉ đó trên điện thoại, chọn **Thêm vào Màn hình chính** (trên iPhone dùng Safari, trên Android dùng Chrome).

## Sao lưu dữ liệu

Bản này lưu dữ liệu ngay trong trình duyệt của từng máy. Xóa dữ liệu trình duyệt là mất dữ liệu app. Cuối trang có nút **Tải tệp sao lưu** và nút **Khôi phục từ tệp**, nên tải tệp sao lưu mỗi tuần.

## Cập nhật từ bản Claude

`index.html` được tạo từ bản trên Claude bằng lệnh:

```
python3 build.py <đường-dẫn-index.html-bản-Claude>
```

Script này bỏ các phần cần Claude, rồi thêm phần cài đặt ứng dụng, phần chạy không cần mạng và phần sao lưu.
