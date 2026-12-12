# Phân tích và thiết kế: xoay vòng lượt ưu tiên

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `rotate_v1(drivers, k)` | `drivers`: list tên tài xế; `k`: số nguyên lượt xoay | List mới, xoay sang trái `k`; `k` âm tương đương xoay sang phải | Hàng rỗng → `[]`; `k % n` xử lý `k` bằng `n`, lớn hơn `n` hoặc âm; không sửa `drivers` |
| `rotate_v2(drivers, k)` | `drivers`: list tên tài xế; `k`: số nguyên lượt xoay | Cùng kết quả với `rotate_v1`, trả về list mới | Hàng rỗng → `[]`; `k % n` xử lý các trường hợp đặc biệt; không sửa `drivers` |
| `next_round_message(drivers, k)` | `drivers`: list tên tài xế; `k`: số nguyên | Chuỗi có tên người ưu tiên và tối đa hai người kế tiếp | Hàng rỗng → `"Chưa có tài xế nào trong hàng."`; một người → `"tiếp theo: "` (trống) |

## 2. Giải pháp 1

Ý tưởng:

Chuẩn hóa `k` bằng `k % n`, rồi mô phỏng từng lượt: lấy phần tử đầu bằng `pop(0)` và đưa xuống cuối bằng `append`. Trước đó sao list để không sửa danh sách gốc.

Minh họa trên ví dụ ở mục 1:

Với `["An", "Bình", "Chi", "Dũng", "Em"]` và `k = 2`: lượt 1 được `["Bình", "Chi", "Dũng", "Em", "An"]`, lượt 2 được `["Chi", "Dũng", "Em", "An", "Bình"]`.

Mã giả:

```text
if danh_sach_rong: trả về []
steps = k mod số phần tử
sao_chép = danh_sach mới
lap steps lần:
    lay phần tử đầu của sao_chép
    thêm phần tử đó xuống cuối
trả về sao_chép
```

## 3. Giải pháp 2

Ý tưởng:

Tính đúng vị trí bắt đầu sau xoay: `steps = k % n`. Kết quả là hai lát cắt ghép lại: phần từ `steps` đến cuối trước, rồi phần từ đầu đến `steps` sau. Không dịch từng phần tử.

Minh họa trên ví dụ ở mục 1:

Với `k = 2`, lát cắt thứ nhất là `["Chi", "Dũng", "Em"]`, lát cắt thứ hai là `["An", "Bình"]`; ghép lại được `["Chi", "Dũng", "Em", "An", "Bình"]`. Với `k = -1`, `steps = n - 1`, phần cuối lên đầu.

Mã giả:

```text
if danh_sach_rong: trả về []
steps = k mod số phần tử
trả về danh_sach[steps:] + danh_sach[:steps]
```

## 4. Đo thời gian và số thao tác

| Kích thước | Giải pháp 1 (giây) | Giải pháp 2 (giây) | Số thao tác GP1 | Số thao tác GP2 |
|---|---|---|---|---|
| 10.000, k = 9.999 | 0.069052 | 0.000666 | 99.980.001 tham chiếu dịch | 20.000 tham chiếu sao chép/ghép |
| 20.000, k = 19.999 | 0.140689 | 0.000324 | 399.960.001 tham chiếu dịch | 40.000 tham chiếu sao chép/ghép |
| 40.000, k = 39.999 | 0.591174 | 0.000545 | 1.599.920.001 tham chiếu dịch | 80.000 tham chiếu sao chép/ghép |

Phiên bản Python và máy đo: Python 3.14.5 (64-bit), Windows 10, Intel(R) Core(TM) i7-8750H @ 2.20GHz, RAM 15.9 GB. Đo bằng `timeit.timeit(..., number=1)` với cùng một list và `k = n - 1`.

Cách đếm: sau chuẩn hóa, GP1 dịch `(n - 1)` tham chiếu cho mỗi lượt; GP2 sao chép phần đầu và phần cuối rồi ghép thành list mới, tương ứng khoảng `2n` tham chiếu viết/copy.

## 5. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Thời gian (Big-O) | Sau chuẩn hóa `k`: `O(n + k*n)`, trường hợp xấu `O(n²)` do `pop(0)` dịch phần còn lại | `O(n)` để tạo các lát cắt và list mới |
| Bộ nhớ phụ (Big-O) | `O(n)` vì có list sao chép | `O(n)` vì trả về list mới |
| Kết quả đo | Chậm rõ rệt khi `n` tăng; 40.000 phần tử xấp xỉ 0.591 giây | Ổn định và rất nhanh ở cả ba kích thước |
| Dễ đọc, dễ bảo trì | Rất trực quan, gần mô tả “lấy đầu đưa cuối” | Ngắn gọn, dễ đọc nếu đã hiểu lát cắt |
| Phù hợp với bối cảnh | Chỉ phù hợp dữ liệu nhỏ hoặc demo mô phỏng từng lượt | Phù hợp dữ liệu lớn đến 100.000 tài xế và yêu cầu 1 giây |

**Giải pháp được chọn và lý do:** Chọn giải pháp 2 cho `next_round_message`. Nó cho cùng kết quả, nhưng thời gian `O(n)` thay vì `O(n²)` ở trường hợp xấu. Với 100.000 tài xế và gần 100.000 lượt, giải pháp lát cắt đáp ứng giới hạn 1 giây và không làm thay đổi danh sách gốc.

## 6. Chạy tay

| Bước | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Dữ liệu ban đầu | `["An", "Bình", "Chi", "Dũng", "Em"]` | Dùng lát cắt tại vị trí `7 % 5 = 2` |
| Sau lượt 1 | `["Bình", "Chi", "Dũng", "Em", "An"]` | Chưa thực hiện từng lượt |
| Sau lượt 2 (kết quả) | `["Chi", "Dũng", "Em", "An", "Bình"]` | `["Chi", "Dũng", "Em"] + ["An", "Bình"]` |
| Sau lượt 7 (cùng chu kỳ) | Kết quả sau 2 lượt, vì 7 ≡ 2 (mod 5) | Cùng lát cắt vì 7 % 5 = 2 |

Số tham chiếu phải dịch: giải pháp 1 dịch `7 % 5 = 2` lượt, mỗi lượt dịch `5 - 1 = 4` tham chiếu, tổng là `8`; giải pháp 2 không dịch từng phần tử, chỉ sao chép/ghép lại 5 tham chiếu của hai lát cắt và tạo list kết quả.
