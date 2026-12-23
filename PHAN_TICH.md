# Phân tích và thiết kế: xếp sản phẩm Điện Máy Xanh

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem sản phẩm theo giá | `sub: str` (`"1"`, `"2"`, `"3"`) | Danh sách `"<MA> \| <tên> \| <giá> nghìn"` theo giá tăng dần (cùng giá mã nhỏ trước, Bẫy 1) + `"Số phép so sánh: <k>"` | Menu phụ sai → `"Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 3."`; không sửa danh sách gốc (Bẫy 5) |
| 2. Thêm sản phẩm | `code: str`, `name: str`, `price_text: str` | `"Đã thêm <MA>"` | Sai mã → `"Lỗi: Mã phải có dạng DMX và 3 chữ số"`; trùng mã → `"Lỗi: Mã đã có: <MA>"`; tên trống → `"Lỗi: Tên sản phẩm không được để trống"`; giá sai/thập phân/ngoài `10..100000` → `"Lỗi: Giá phải là số nguyên từ 10 đến 100000"` (Bẫy 3) |
| 3. Đo thời gian ba thuật toán | Không nhập (`sizes = (500, 1000, 2000)`) | Bảng `n \| selection (ms) \| bubble (ms) \| insertion (ms)` | Dữ liệu dựng ngoài phần tính giờ bằng `random.Random(5)`; mỗi thuật toán xếp trên bản chép (Bẫy 4) |
| 4. Thoát | Không nhập | `"Tạm biệt!"` | Menu chính ngoài `1–4` → `"Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4."` |

## 2. Luồng chương trình (cả menu phụ)

```text
1. Khởi tạo products = make_products()   # 5 sản phẩm mẫu
2. Lặp vô hạn:
   - Gọi show_menu(), đọc choice (1-4)
   - Bọc trong try ... except ValueError as error -> in "Lỗi: <error>"
   - 1: in menu phụ (1. Selection, 2. Bubble, 3. Insertion), đọc sub:
        + nếu sub in ("1","2","3") -> gọi sort_products(products, ALGORITHMS[int(sub)-1])
          in từng sản phẩm và "Số phép so sánh: <k>"
        + ngược lại -> in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 3."
   - 2: nhập mã, tên, giá -> add_product(...) -> in "Đã thêm <MA>"
   - 3: in tiêu đề và chạy bench((500, 1000, 2000))
   - 4: in "Tạm biệt!" rồi break
   - khác: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4."
```

## 3. Chạy tay ba thuật toán trên 5 sản phẩm

Khoá so sánh: `(giá, mã)`. Ban đầu:
`[1290(104), 690(101), 890(107), 690(102), 2190(110)]`

- **Selection sort:**
  - `i = 0`: so 4 lần, chọn min `690(101)` đổi với `i = 0` → `[690(101), 1290(104), 890(107), 690(102), 2190(110)]`
  - `i = 1`: so 3 lần, chọn min `690(102)` đổi với `i = 1` → `[690(101), 690(102), 890(107), 1290(104), 2190(110)]`
  - `i = 2`: so 2 lần, giữ `890(107)`
  - `i = 3`: so 1 lần, giữ `1290(104)`
  → Tổng: `4 + 3 + 2 + 1 =` **`10` phép so sánh**.

- **Bubble sort (có cờ dừng sớm):**
  - Vòng 1 (4 phép so): đổi được → `[690(101), 890(107), 690(102), 1290(104), 2190(110)]`
  - Vòng 2 (3 phép so): đổi `(890, 690)` → `[690(101), 690(102), 890(107), 1290(104), 2190(110)]`
  - Vòng 3 (2 phép so): không có lần đổi chỗ nào → **dừng sớm!**
  → Tổng: `4 + 3 + 2 =` **`9` phép so sánh**.

- **Insertion sort:**
  - `i = 1` (`690(101)`): so `1290 > 690` (1) → dời phải → `[690(101), 1290(104), ...]`
  - `i = 2` (`890(107)`): so `1290 > 890` (1), `690 > 890` sai (2) → `[690(101), 890(107), 1290(104), ...]`
  - `i = 3` (`690(102)`): so `1290 > 690` (1), `890 > 690` (2), `690(101) > 690(102)` sai (3) → `[690(101), 690(102), 890(107), 1290(104), ...]`
  - `i = 4` (`2190(110)`): so `1290 > 2190` sai (1)
  → Tổng: `1 + 2 + 3 + 1 =` **`7` phép so sánh**.

*(Kiểm chứng Bẫy 2 trên 100 sản phẩm: đã xếp `4950 / 99 / 99`; xếp ngược `4950 / 4950 / 4950`.)*

## 4. Bảng số đo trên máy của bạn

| n | selection (ms) | bubble (ms) | insertion (ms) |
|---|---|---|---|
| 500 | 40.1 | 46.9 | 17.0 |
| 1000 | 158.7 | 179.7 | 71.1 |
| 2000 | 615.4 | 794.7 | 282.8 |

Phiên bản Python, máy đo: Python 3.13.12, Windows 11 (NT 10.0.26200), hạt giống `random.Random(5)`.

## 5. Nhận xét

- **Tốc độ tăng khi `n` gấp đôi:** cả ba thuật toán đều tăng khoảng **4 lần** (`selection`: `40.1 → 158.7 → 615.4 ms`, `~3,9×`; `bubble`: `46.9 → 179.7 → 794.7 ms`, `~3,8–4,4×`; `insertion`: `17.0 → 71.1 → 282.8 ms`, `~4,0–4,2×`), khẳng định cả ba đều có độ phức tạp **`O(n²)`** trên dữ liệu ngẫu nhiên.
- **So sánh thực tế:** Insertion sort nhanh nhất trong ba cách (ở `n = 2.000`, nhanh hơn Selection `~2,2×` và Bubble `~2,8×`) vì dừng vòng trong sớm khi gặp phần tử nhỏ hơn và chỉ dời ô thay vì hoán đổi 3 bước.
- **Vì sao số phép so sánh là thước đo tốt hơn thời gian chạy?** Vì thời gian chạy phụ thuộc phần cứng, tải CPU, phiên bản Python và dễ dao động giữa các lần đo; còn số phép so sánh **chỉ phụ thuộc vào thuật toán và dữ liệu đầu vào**, giúp so sánh công bằng, chính xác và lặp lại được trên mọi máy.
