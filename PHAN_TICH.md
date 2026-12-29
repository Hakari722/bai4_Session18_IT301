# Phân tích và thiết kế: thứ tự lên máy bay Vietjet

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem thứ tự lên máy bay | Không nhập thêm dữ liệu | Danh sách đánh số theo thứ tự ưu tiên: i. MÃ | Nhóm | ghế GHẾ | Danh sách trống: Không còn khách chờ; không làm đổi danh sách check-in gốc |
| 2. Check-in hành khách | Mã vé (str), nhóm (str), ghế (str) | Chuẩn hóa mã vé viết hoa, nhóm đúng chuẩn, ghế viết hoa và thêm vào cuối, in Đã check-in MÃ | Mã sai: Lỗi: Mã vé phải có dạng VJ và 4 chữ số; vé đã check-in: Lỗi: Hành khách đã check-in: MÃ; nhóm sai: Lỗi: Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường; ghế sai: Lỗi: Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F; ghế trùng: Lỗi: Ghế GHẾ đã có người |
| 3. Mời khách lên máy bay | Số khách k (str) | Xóa k khách đầu theo thứ tự ưu tiên khỏi danh sách chờ, in Mời lên máy bay: MÃ, MÃ | Hết khách chờ: Không còn khách chờ; k ngoài 1 đến n hoặc không phải số nguyên: Lỗi: Số khách phải từ 1 đến n |
| Menu chính | Lựa chọn chức năng (str, kỳ vọng 1–4) | Gọi chức năng 1–3; chọn 4 in Còn n khách chờ. Tạm biệt! và thoát | Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4. |

## 2. Luồng chương trình

1. Khởi tạo danh sách hành khách chờ bằng make_passengers() gồm 6 khách mẫu theo thứ tự check-in.
2. Vào vòng lặp vô hạn: in menu chính và đọc lựa chọn của người dùng.
3. Nếu chọn 1: gọi boarding_order(passengers) để lấy bản sao đã sắp xếp bằng Insertion sort; nếu rỗng in Không còn khách chờ, ngược lại in từng khách kèm số thứ tự.
4. Nếu chọn 2: đọc mã vé, nhóm, ghế; gọi check_in để kiểm tra định dạng mã VJ + 4 chữ số, kiểm tra trùng mã vé, chuẩn hóa nhóm và ghế, kiểm tra trùng ghế trước khi thêm vào cuối danh sách. Bắt ValueError để in Lỗi: kèm thông báo.
5. Nếu chọn 3: nếu danh sách chờ rỗng thì in Không còn khách chờ; ngược lại đọc số khách mời, gọi board để kiểm tra k từ 1 đến n, lấy k mã đứng đầu theo boarding_order và xóa khỏi danh sách chờ. Bắt ValueError để in Lỗi: kèm thông báo.
6. Nếu chọn 4: in Còn n khách chờ. Tạm biệt! và thoát vòng lặp.
7. Lựa chọn khác 1–4: in Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4. và quay lại đầu vòng lặp.

## 3. Khóa so sánh ba tiêu chí

Mỗi hành khách được ánh xạ thành bộ khóa ba phần tử: (hạng nhóm, -hàng ghế, chữ ghế).

- Tiêu chí 1 (nhóm ưu tiên tăng dần): Hỗ trợ đặc biệt ứng với 0, SkyBoss ứng với 1, Thường ứng với 2. Giá trị nhỏ hơn đứng trước.
- Tiêu chí 2 (hàng ghế giảm dần): đổi dấu thành -hàng ghế. Vì Python so sánh tuple theo thứ tự tăng dần, số hàng lớn hơn (ví dụ 31) có giá trị âm nhỏ hơn (-31 < -12) nên được xếp lên trước hàng nhỏ.
- Tiêu chí 3 (chữ ghế tăng dần): giữ nguyên ký tự A–F, so sánh theo thứ tự bảng chữ cái (ví dụ 31A đứng trước 31F).

## 4. Insertion sort: giải thuật, lưu đồ, chạy tay

### Giải thuật từng bước

1. Tạo bản sao rows từ passengers để không làm thay đổi danh sách check-in gốc.
2. Lặp chỉ số i từ 1 đến len(rows) - 1:
   - Lưu phần tử đang xét current = rows[i] và khóa current_key = _boarding_key(current).
   - Đặt j = i - 1.
   - Trong khi j >= 0 và _boarding_key(rows[j]) > current_key: dịch rows[j] sang phải (rows[j + 1] = rows[j]) và giảm j đi 1.
   - Chèn current vào đúng vị trí tìm được: rows[j + 1] = current.
3. Trả về danh sách rows đã sắp xếp.

### Lưu đồ

```mermaid
flowchart TD
    A[Bat dau: sao chep rows tu passengers] --> B[i = 1]
    B --> C{i < len rows?}
    C -- Khong --> J[Tra ve rows]
    C -- Co --> D[current = rows i, key = khoa current, j = i - 1]
    D --> E{j >= 0 va khoa rows j > key?}
    E -- Co --> F[rows j+1 = rows j, j = j - 1]
    F --> E
    E -- Khong --> G[rows j+1 = current]
    G --> H[i = i + 1]
    H --> C
```

### Chạy tay trên 6 khách mẫu

Ban đầu: VJ1001 (Thường, 12C), VJ1002 (SkyBoss, 2A), VJ1003 (Thường, 31F), VJ1004 (Hỗ trợ đặc biệt, 18B), VJ1005 (Thường, 31A), VJ1006 (SkyBoss, 1C).

| Bước (i) | Phần tử đang chèn (khóa) | Danh sách sau bước |
|---|---|---|
| 1 | VJ1002 (1, -2, A) | VJ1002, VJ1001, VJ1003, VJ1004, VJ1005, VJ1006 |
| 2 | VJ1003 (2, -31, F) | VJ1002, VJ1003, VJ1001, VJ1004, VJ1005, VJ1006 |
| 3 | VJ1004 (0, -18, B) | VJ1004, VJ1002, VJ1003, VJ1001, VJ1005, VJ1006 |
| 4 | VJ1005 (2, -31, A) | VJ1004, VJ1002, VJ1005, VJ1003, VJ1001, VJ1006 |
| 5 | VJ1006 (1, -1, C) | VJ1004, VJ1002, VJ1006, VJ1005, VJ1003, VJ1001 |
