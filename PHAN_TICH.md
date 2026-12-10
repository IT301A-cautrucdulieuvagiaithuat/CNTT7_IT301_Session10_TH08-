# Phân tích và thiết kế: công thức khuyến mãi Haravan

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem giá khuyến mãi | Lựa chọn `1` | Công thức hiện tại và từng sản phẩm: mã, tên, giá gốc -> giá mới | - |
| Đổi công thức | Lựa chọn `2`, công thức dạng hậu tố | `Đã áp dụng: <công thức>` | `Lỗi: <thông báo>`; công thức cũ được giữ |
| Thử công thức | Lựa chọn `3`, giải pháp `1/2`, công thức, giá nguyên | `Kết quả: <giá có đơn vị đ>` | `Lỗi: <thông báo>` hoặc `Lựa chọn không hợp lệ.` |
| Đo so sánh | Lựa chọn `4` | Thời gian của hai giải pháp cho 1.000, 2.000, 4.000 phần | - |
| Thoát | Lựa chọn `5` | `Đã lưu công thức. Tạm biệt!` | - |

## 2. Luồng chương trình

1. Tạo `Shop` với công thức mặc định `gia`.
2. In menu và đọc lựa chọn.
3. Với lựa chọn `1`, gọi `promo_prices()` rồi dùng `money()` để định dạng.
4. Với lựa chọn `2`, gọi `set_formula()`; lỗi `ValueError` được in ra và công thức cũ không đổi.
5. Với lựa chọn `3`, chọn giải pháp, nhập công thức và giá; gọi `eval_v1()` hoặc `eval_v2()`.
6. Với lựa chọn `4`, gọi `benchmark(SIZES)` để in thời gian đo.
7. Lựa chọn `5` thoát; lựa chọn khác in thông báo không hợp lệ.

## 3. Hai giải pháp

### Giải pháp 1

`eval_v1()` dùng `to_tokens()` để chuyển toàn bộ công thức thành danh sách token. Nó duyệt danh sách bằng ngăn xếp; gặp số thì đẩy vào, gặp toán tử thì lấy hai toán hạng phía trên và đưa kết quả trở lại ngăn xếp. Sau khi duyệt, ngăn xếp phải còn đúng một phần tử.

### Giải pháp 2

`eval_v2()` duyệt trực tiếp các phần từ của chuỗi bằng `text.split()`, kiểm tra và chuyển số ngay trong vòng lặp. Cách này bỏ bước tạo danh sách token trung gian nhưng vẫn dùng ngăn xếp hậu tố. Hai giải pháp có cùng thứ tự lỗi và kết quả.

## 4. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ (Big-O, số đo) | O(n), có thêm chi phí tạo danh sách token | O(n), không tạo danh sách token trung gian |
| Bộ nhớ phụ | O(n) cho token và O(n) cho ngăn xếp | O(n) cho ngăn xếp |
| Độ dễ đọc | Rõ, tách bậc phân tích và tính toán | Gọn, xử lý trong một lượt |
| Dễ bảo trì | Tái dùng `to_tokens()` và `apply()` | Phải đồng bộ quy tắc phân tích với `to_tokens()` |
| Phù hợp công thức dài | Tốt | Tốt hơn nhờ ít cấp phân bổ |

Phiên bản Python, máy đo: Python 3.14.5, Windows, AMD Ryzen 7 8745H.

| n | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---|---|
| 1.000 | 0.317 | 0.257 |
| 2.000 | 0.620 | 0.450 |
| 4.000 | 1.239 | 0.887 |

Lựa chọn và lý do: Chọn giải pháp 2 làm mặc định cho chức năng nghiệp vụ và thử công thức vì nhanh hơn rõ rệt, dùng ít bộ nhớ phụ và vẫn giữ đúng cùng kết quả/lỗi. Giải pháp 1 được giữ lại để minh họa cách phân tách token rõ ràng và để so sánh.
