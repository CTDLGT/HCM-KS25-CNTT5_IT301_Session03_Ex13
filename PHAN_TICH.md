# Phân tích và thiết kế: số cách ghép thẻ quà tặng

Bản tham khảo có hỗ trợ AI. Bản nộp AI-0 cần do người học tự thực hiện.

## 1. Input / Output

| Hàm | Đầu vào | Kết quả và trường hợp biên |
|---|---|---|
| `clean_values` | Danh sách mệnh giá | Danh sách số nguyên dương tăng dần, mỗi mệnh giá xuất hiện một lần. Đầu vào rỗng hoặc toàn giá trị không hợp lệ cho danh sách rỗng. |
| `count_pay_ways_v1`, `count_pay_ways_v2` | Số tiền nguyên và danh sách mệnh giá | Số tổ hợp ghép đúng tiền. Số tiền âm trả 0, số tiền 0 trả 1, số tiền dương không ghép được trả 0. |
| `pay_ways_message` | Số tiền nguyên và danh sách mệnh giá | Số tiền không dương trả thông báo không hợp lệ. Số tiền dương trả thông báo không có cách hoặc báo số cách kèm danh sách mệnh giá đã lọc. |

## 2. Giải pháp 1 · Đệ quy có nhớ

Một trạng thái gồm chỉ số mệnh giá và số tiền còn lại. Thử dùng 0 thẻ, 1 thẻ, 2 thẻ và tiếp tục cho đến khi vượt số tiền, sau đó cộng kết quả của các mệnh giá còn lại. Lưu kết quả theo trạng thái để tái sử dụng.

Với 100 và thẻ 10, 20, 50, phân nhóm theo số thẻ 50 được 6 cách khi dùng 0 thẻ, 3 cách khi dùng 1 thẻ và 1 cách khi dùng 2 thẻ.

```text
đếm(i, còn_lại)
    nếu còn_lại bằng 0 thì trả 1
    nếu i đã hết mệnh giá thì trả 0
    thử từng số lượng q của mệnh giá i mà q × thẻ[i] ≤ còn_lại
    cộng đếm(i + 1, còn_lại - q × thẻ[i]) cho các lựa chọn
    lưu và trả tổng
```

- **Điểm dừng** — Ghép đủ thì trả 1. Hết mệnh giá mà vẫn thiếu thì trả 0.
- **Cách ghép** — Cộng số cách của các nhóm có số lượng thẻ hiện tại khác nhau.
- **Tiến về điểm dừng** — Chỉ số mệnh giá tăng mỗi lần. Với k mệnh giá có tối đa k + 1 tầng của hàm đếm, tức tối đa 7 tầng với bộ thẻ đo, cộng thêm khung hàm gọi bên ngoài.

## 3. Giải pháp 2 · Bảng một chiều

Dùng `ways[t]` để lưu số cách ghép t từ các mệnh giá đã xét. Với một thẻ c, duyệt tiền tăng dần để `ways[t - c]` đã chứa các cách được phép dùng c nhiều lần. Xét thẻ ở vòng ngoài giúp từng tổ hợp chỉ được đếm một lần.

Với 100 và thẻ 10, 20, 50, ô 100 lần lượt là 1, 6 và 10 sau ba lượt. Lượt thẻ 50 cộng thêm 4 từ ô 50 đã cập nhật.

```text
tạo bảng từ 0 đến số tiền, ban đầu bằng 0
ways[0] = 1
với mỗi mệnh giá c
    với mỗi số tiền t từ c đến số tiền cần ghép
        ways[t] = ways[t] + ways[t - c]
trả ways[số tiền cần ghép]
```

Vòng lặp điền bảng trực tiếp nên không phát sinh tầng đệ quy theo số tiền.

## 4. Đo thời gian và số lời gọi

Python 3.12.9, Windows 11 x64, Intel Core i7-1355U. Đo bằng `timeit.repeat` với 5 lượt, 30 lần gọi mỗi lượt, lấy lượt nhanh nhất chia 30. Bộ thẻ là 1, 2, 5, 10, 20, 50. Mỗi lần gọi tạo cache mới. Đếm riêng bằng `cache_info()`; tổng lời gọi bằng `hits + misses`.

| Tiền (nghìn) | Số cách | Đệ quy (giây/lần) | Bảng (giây/lần) | Đệ quy (lời gọi) | Trúng cache | Tính mới |
|---:|---:|---:|---:|---:|---:|---:|
| 50 | 451 | 0.000120063 | 0.000007410 | 1.310 | 1.003 | 307 |
| 100 | 4.562 | 0.000366917 | 0.000016730 | 4.789 | 4.182 | 607 |
| 150 | 21.422 | 0.000708760 | 0.000026763 | 10.447 | 9.540 | 907 |
| 200 | 69.118 | 0.001190117 | 0.000034923 | 18.276 | 17.069 | 1.207 |
| 1.000 | 103.119.386 | 0.028350513 | 0.000586613 | 439.372 | 433.365 | 6.007 |

Giải pháp bảng không gọi đệ quy. Đây là số đo hai hàm đếm, chưa gồm định dạng thông báo.

## 5. So sánh

A là số tiền dương, k là số mệnh giá hợp lệ khác nhau và n là số phần tử đầu vào. Hai cách đều làm sạch trong O(n log n) thời gian và O(n) bộ nhớ. Bảng dưới mô tả riêng phần đếm với k ≥ 1.

| Tiêu chí | Đệ quy có nhớ | Bảng một chiều |
|---|---|---|
| Thời gian | O(kA²) chặn trên. O(kA) trạng thái, mỗi trạng thái thử tối đa A + 1 số lượng. | O(kA) qua các mệnh giá và ô tiền. |
| Bộ nhớ phụ | O(kA) cho cache, O(k) tầng đệ quy. | O(A) cho bảng. |
| Kết quả đo | 1,190 ms ở mức 200 nghìn. | 0,035 ms ở mức 200 nghìn. |
| Dễ đọc và bảo trì | Cách chia nhóm theo số lượng thẻ dễ hình dung. Cần quản lý trạng thái cache. | Hai vòng lặp ngắn. Cần giữ đúng chiều duyệt số tiền. |
| Phù hợp với ứng dụng | Chạy được với 1.000 nghìn và giới hạn độ sâu theo số mệnh giá. | Dùng ít bộ nhớ phụ và cho thời gian thấp hơn trên mọi mức đã đo. |

Chọn bảng một chiều cho `pay_ways_message` vì thời gian thấp hơn trên các mẫu đã đo và dùng O(A) bộ nhớ cho phép đếm.

## 6. Chạy tay số tiền 40 với thẻ 10 và 20

Đệ quy dùng chỉ số bắt đầu từ 0. Sau trạng thái (0, 40), các nhánh được xử lý theo thứ tự:

| Trạng thái với thẻ 20 | Lời gọi ở chỉ số 2 theo thứ tự | Số cách |
|---|---|---:|
| (1, 40) | (2, 40), (2, 20), (2, 0) | 1 |
| (1, 30) | (2, 30), (2, 10) | 0 |
| (1, 20) | (2, 20), (2, 0) | 1 |
| (1, 10) | (2, 10) | 0 |
| (1, 0) | Dừng ngay | 1 |

Tổng cộng 3. Đệ quy thuần phải tính lại (2, 20), (2, 0) và (2, 10). Bản có nhớ lấy kết quả từ cache khi gặp lại.

Bảng bắt đầu bằng `ways[0] = 1`. Với thẻ 10, cập nhật lần lượt các ô 10 đến 40, những ô thay đổi là 10, 20, 30, 40, mỗi ô thành 1. Với thẻ 20, cập nhật các ô 20 đến 40, những ô thay đổi là 20, 30, 40, lần lượt thành 2, 2, 3.

## 7. Kết quả chạy

| Lệnh hoặc phép thử | Mong đợi | Thực tế |
|---|---|---|
| `python -B kiem_tra.py` | Đạt 6 mục | Đạt 6/6, gồm kiểm tra 1.000 nghìn trong 2 giây. |
| `python -B the_qua.py` | In đúng 6 dòng theo đề | Hai ví dụ 100 đều có 10 cách. 35 không ghép được. 60 có 2 cách. 0 báo không hợp lệ. 1.000 có 103.119.386 cách. |
| Kiểm tra thêm bằng `python -B -` | Tiền âm hoặc tiền dương với danh sách rỗng trả 0. Tiền 0 với danh sách rỗng trả 1. Lọc bỏ giá trị sai kiểu. | Hai hàm đếm và hàm làm sạch đều đạt các phép thử. |
