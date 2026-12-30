# PHÂN TÍCH VÀ THIẾT KẾ: KỲ NGHỈ K ĐÊM RẺ NHẤT

## 1. Input / Output

Giá đêm tính bằng nghìn đồng; ngày nhận phòng trong chương trình được đánh số từ 0.

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về hợp lệ | Trường hợp đặc biệt |
|---|---|---|---|
| `window_totals(nightly, k)` | `nightly: list[int]`, `k: int` | `list[int]`, mỗi tổng ứng với một ngày nhận phòng, dài `n-k+1` | `k > n` hoặc bảng giá rỗng với `k > 0`: `[]`; `k <= 0`: `ValueError("số đêm phải lớn hơn 0")`; `k=1`: trả dãy tổng bằng bảng giá; `k=n`: một tổng |
| `cheapest_stay(nightly, k)` | `nightly: list[int]`, `k: int` | `tuple[int, int]`: `(ngày nhận phòng, tổng giá thấp nhất)` | Nếu bằng giá, lấy ngày sớm nhất; nếu không đủ đêm trả `None`; `k <= 0` báo `ValueError` |
| `stays_within(nightly, k, budget)` | `nightly: list[int]`, `k: int`, `budget: int` | `list[int]`: mọi ngày nhận phòng có giá `<= budget`, tăng dần | Bằng ngân sách vẫn được chọn; không đủ đêm hoặc không có ngày vừa ngân sách: `[]`; `k <= 0` báo `ValueError` |
| `stay_report(nightly, k, budget)` | `nightly: list[int]`, `k: int`, `budget: int` | `list[str]` chứa đúng hai dòng: kỳ nghỉ rẻ nhất và các ngày vừa ngân sách | Không đủ đêm: một dòng `"{k} đêm: bảng giá chỉ có {n} đêm"`; không có ngày vừa ngân sách: `"nhận ngày không có ngày nào"`; `k <= 0` báo `ValueError` |

## 2. Quy trình bốn bước của Lesson 01

**Bước 1 — Cách làm ban đầu.** Với từng ngày nhận phòng `d`, tính `sum(nightly[d:d+k])`, sau đó tìm tổng nhỏ nhất và liệt kê các ngày không vượt ngân sách. Mỗi ngày cần cộng lại khoảng `k` phần tử, nên chậm khi `n` và `k` lớn.

**Bước 2 — Chỉ ra việc lặp thừa.** Hai kỳ nghỉ bắt đầu tại `d` và `d+1` có chung `k-1` đêm. Tính lại mọi đêm khiến phần dữ liệu chung bị cộng lặp.

**Bước 3 — Bỏ phần tính trùng.** Tính tổng `k` đêm đầu một lần. Mỗi lần chuyển sang ngày kế tiếp, cộng giá đêm mới và trừ giá đêm vừa ra khỏi kỳ nghỉ: `total += nightly[i] - nightly[i-k]`. Lưu tổng của từng cửa sổ. Duyệt tổng để chọn giá nhỏ nhất; chỉ cập nhật khi **nhỏ hơn** để giữ ngày sớm nhất lúc hòa giá.

**Bước 4 — Đối chiếu.** So từng tổng cửa sổ với cách vét cạn dùng `sum(nightly[d:d+k])`; chạy dữ liệu nhỏ và ngẫu nhiên, kiểm tra hòa giá, k=1, k=n, k>n, k<=0, ngân sách bằng giá và kiểm thử hiệu năng.

## 3. Thuật toán `window_totals`

- **B1:** Nếu `k <= 0`, phát sinh `ValueError("số đêm phải lớn hơn 0")`.
- **B2:** Đặt `n = len(nightly)`. Nếu `k > n`, trả `[]`.
- **B3:** Tính tổng cửa sổ đầu: `total = sum(nightly[:k])` và khởi tạo `totals = [total]`.
- **B4:** Cho `i` chạy từ `k` đến `n-1`. Cập nhật `total = total + nightly[i] - nightly[i-k]`.
- **B5:** Thêm `total` vào `totals` sau mỗi lần dịch cửa sổ.
- **B6:** Trả về `totals` có `n-k+1` phần tử.

### Lưu đồ

```mermaid
flowchart TD
    A[Bắt đầu: nightly, k] --> B{k <= 0?}
    B -- Có --> C[Báo ValueError]
    B -- Không --> D{k > len(nightly)?}
    D -- Có --> E[Trả danh sách rỗng]
    D -- Không --> F[Tính tổng k đêm đầu và thêm vào totals]
    F --> G{i còn nhỏ hơn n?}
    G -- Có --> H[Cộng nightly i, trừ nightly i-k]
    H --> I[Thêm tổng mới vào totals, tăng i]
    I --> G
    G -- Không --> J[Trả totals]
```

## 4. Chạy tay k = 3

`nightly = [800, 800, 950, 1200, 1200, 800, 750, 750, 800, 950, 1300, 1300, 850, 700]`.

Cửa sổ đầu `d = 0`: `800 + 800 + 950 = 2550` (nghìn đồng).

| Lần trượt | i | Đêm thêm `nightly[i]` | Đêm bớt `nightly[i-3]` | Tổng mới | Ngày nhận phòng |
|---:|---:|---:|---:|---:|---:|
| 1 | 3 | 1200 | 800 | 2950 | 1 |
| 2 | 4 | 1200 | 800 | 3350 | 2 |
| 3 | 5 | 800 | 950 | 3200 | 3 |
| 4 | 6 | 750 | 1200 | 2750 | 4 |
| 5 | 7 | 750 | 1200 | 2300 | 5 |
| 6 | 8 | 800 | 800 | 2300 | 6 |

Các cửa sổ tiếp theo: nhận ngày 7 = 2500; ngày 8 = 3050; ngày 9 = 3550; ngày 10 = 3450; ngày 11 = 2850.

Kết quả đầy đủ của `window_totals(nightly, 3)`: **[2550, 2950, 3350, 3200, 2750, 2300, 2300, 2500, 3050, 3550, 3450, 2850]**.

Hai ngày 5 và 6 cùng có giá 2300 nên `cheapest_stay` trả **(5, 2300)**. Ngân sách 2500 lấy các ngày **5, 6, 7** vì điều kiện là `<=`.

## 5. Bộ dữ liệu kiểm thử

Bảng sau ghi kết quả tính tay và kết quả chạy của mã sửa. Giá đều là nghìn đồng.

| Bẫy / đầu vào | Kết quả mong đợi (tính tay) | Kết quả chạy thật |
|---|---|---|
| Bằng giá: `cheapest_stay([500,300,300,500,300,300],2)` | Ngày 1, giá 600 (ngày 4 cũng 600, nhưng muộn hơn) | `(1, 600)` |
| k lớn hơn n: `window_totals([800,900],3)`, `cheapest_stay([800,900],3)` | `[]`, `None` | `[]`, `None` |
| Bảng rỗng: `stay_report([],2,2000)` | `["2 đêm: bảng giá chỉ có 0 đêm"]` | `["2 đêm: bảng giá chỉ có 0 đêm"]` |
| k không hợp lệ: `window_totals([800],0)` | `ValueError("số đêm phải lớn hơn 0")` | `ValueError("số đêm phải lớn hơn 0")` |
| k = 1: `window_totals([800,900,700],1)` | `[800,900,700]` | `[800,900,700]` |
| k = n: `window_totals([800,900,700],3)` | `[2400]` | `[2400]` |
| Bằng ngân sách: `stays_within([800,900,700],2,1600)` | `[1]` vì 900 + 700 = 1600 | `[1]` |
| Dữ liệu mẫu: `stay_report(nightly,3,2500)` | Rẻ nhất ngày 5, giá 2300; ngày vừa ngân sách 5, 6, 7 | Hai dòng tương ứng: `3 đêm rẻ nhất: nhận ngày 5, tổng 2300`; `Vừa ngân sách 2500: nhận ngày 5, 6, 7` |
| Dữ liệu lớn: n=365000, k=90000 | Hoàn thành trong 2 giây, tổng tối ưu không vượt tổng cửa sổ đầu | Đạt kiểm thử `test_365000_dem_trong_2_giay` |

## 6. Độ phức tạp và số phép cộng

Gọi `n` là số đêm, `k` là số đêm mỗi kỳ nghỉ, số kỳ nghỉ hợp lệ là `m = n-k+1`.

**Tính lại mỗi cửa sổ:** `m` cửa sổ, mỗi cửa sổ cộng `k` giá. Thời gian **O(mk)**, trong trường hợp xấu là **O(nk)**. Nếu chỉ tìm kỳ nghỉ rẻ nhất thì có thể giữ O(1) bộ nhớ phụ; nếu lưu mọi tổng dùng O(m).

**Cửa sổ trượt:** Tổng đầu tiên tính trong O(k), rồi thực hiện `m-1` lần cập nhật O(1). Tổng thời gian **O(k + m) = O(n)**, bộ nhớ **O(m)** cho danh sách các tổng. `cheapest_stay` duyệt danh sách một lượt, tổng thời gian O(n). `stays_within` cũng O(n). `stay_report` gọi hai hàm này nên vẫn O(n), dù tạo danh sách tổng hai lần.

Với `n = 365.000`, `k = 90.000`, có **275.001** cửa sổ:

- Tính lại: mỗi cửa sổ `sum` của 90.000 phần tử, tương đương khoảng **24.750.090.000 lần xử lý giá**, hoặc **24.749.814.999 phép cộng** nếu tính một tổng k phần tử cần k-1 phép cộng.
- Trượt: cửa sổ đầu cần **89.999 phép cộng**, sau đó dịch **275.000** lần, mỗi lần **1 phép cộng và 1 phép trừ**. Tổng **364.999 phép cộng và 275.000 phép trừ** (không tính thao tác ghi kết quả).

Do đó thời gian chuyển từ hàng chục tỷ phép xử lý xuống khoảng vài trăm nghìn phép toán. Mã không gọi `sum()` trên từng cửa sổ khi trượt.

## 7. Kiểm tra chương trình

Chạy `python ky_nghi_re_nhat.py` khớp cả 8 dòng mẫu trong đề. Chạy `pytest -q` với tệp `test_ky_nghi_re_nhat.py` gốc: **6 passed in 0.16s** trong môi trường kiểm thử; thời gian trên máy khác có thể thay đổi.
