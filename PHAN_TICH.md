# Phân tích và thiết kế: giảm giá hàng loạt

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về / báo lỗi trong các bẫy |
|---|---|---|---|
| `discounted_price(price, percent)` | price: int, percent: int | Giá sau giảm kiểu int | Giá tối thiểu 1000 đồng, percent không hợp lệ báo ValueError |
| `apply_discount_in_place(prices, percent)` | prices: list[int], percent: int | None, thay đổi trực tiếp list gốc | List rỗng trả về None, percent sai báo ValueError trước khi sửa list |
| `discounted_copy(prices, percent)` | prices: list[int], percent: int | List mới chứa giá sau giảm | Giữ nguyên list gốc, list rỗng trả về [], percent sai báo ValueError |
| `total_after_discount(prices, percent)` | prices: list[int], percent: int | Tổng giá sau giảm kiểu int | List rỗng trả về 0, percent sai báo ValueError |

Cả bốn hàm đều kiểm tra percent trong khoảng từ
1 đến 90. Nếu không hợp lệ thì báo lỗi:

Phần trăm giảm phải từ 1 đến 90.

Các hàm đều sử dụng chung discounted_price để
đảm bảo quy tắc làm tròn và giá sàn giống nhau.

## 2. Công thức làm tròn xuống đến nghìn đồng

Công thức tính bằng phép toán số nguyên:

```python
new_price = (price * (100 - percent) // 100000) * 1000
```

Kiểm tra giá sàn:

```python
new_price = max(1000, new_price)
```

| Giá gốc | Giảm 15% | Sau làm tròn |
|---|---|---|
| 259.000 | 220.150 | 220.000 |
| 99.000 | 84.150 | 84.000 |
| 1.500 | 1.275 | 1.000 |

Phép chia lấy phần nguyên // giúp làm tròn xuống
đến nghìn đồng và tránh sai số của số thực.

Nếu giá sau khi làm tròn nhỏ hơn 1.000 đồng,
hàm max sẽ nâng giá lên mức tối thiểu 1.000 đồng.

## 3. Hình các list trong bộ nhớ sau mỗi hàm

### a. apply_discount_in_place

Trước khi gọi hàm:

prices ----> [259000, 99000, 1490000, 1500]

Sau khi gọi hàm:

prices ----> [220000, 84000, 1266000, 1000]

result ----> None

Số list trong bộ nhớ: 1.

Hàm thay đổi trực tiếp các phần tử của list gốc,
không tạo thêm list mới và trả về None.

Bộ nhớ phụ: O(1).

### b. discounted_copy

Trước khi gọi hàm:

prices ----> [259000, 99000, 1490000, 1500]

Sau khi gọi hàm:

prices ----> [259000, 99000, 1490000, 1500]

result ----> [220000, 84000, 1266000, 1000]

Số list trong bộ nhớ: 2.

Hai biến prices và result trỏ đến hai list
khác nhau. List giá gốc không bị thay đổi.

Không được sử dụng result = prices vì khi đó
hai biến cùng trỏ đến một list trong bộ nhớ.

Bộ nhớ bổ sung: O(n).

### c. total_after_discount

Trước khi gọi hàm:

prices ----> [259000, 99000, 1490000, 1500]

Sau khi gọi hàm:

prices ----> [259000, 99000, 1490000, 1500]

total ----> 1571000

Số list trong bộ nhớ: 1.

Hàm chỉ sử dụng biến total để cộng dồn giá
sau giảm của từng sản phẩm.

Không thay đổi list gốc và không tạo list mới.

Bộ nhớ phụ: O(1).

## 4. Độ phức tạp

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---|---|
| `discounted_price` | O(1) | O(1) |
| `apply_discount_in_place` | O(n) | O(1) |
| `discounted_copy` | O(n) | O(n) |
| `total_after_discount` | O(n) | O(1) |

Trong đó n là số lượng sản phẩm trong gian hàng.
Bộ nhớ trong bảng tính cả list kết quả được tạo mới.

- discounted_price: Thực hiện một số phép tính
  và so sánh cố định.

- apply_discount_in_place: Duyệt list một lần
  và thay đổi trực tiếp từng phần tử.

- discounted_copy: Duyệt list một lần và tạo
  thêm list mới chứa n phần tử.

- total_after_discount: Duyệt list một lần
  và sử dụng biến total để cộng dồn.

Với gian hàng có 200.000 sản phẩm, hàm
discounted_copy tạo thêm một list chứa
200.000 phần tử.

Vì sao màn hình "Áp dụng" không dùng
discounted_copy rồi gán đè:

Nếu sử dụng discounted_copy rồi gán đè:

```python
prices = discounted_copy(prices, percent)
```

Chương trình vẫn phải tạo một list mới chứa
toàn bộ n sản phẩm, gây tốn O(n) bộ nhớ.

Ngoài ra, việc gán đè chỉ làm biến prices trỏ
đến list mới chứ không sửa trực tiếp list cũ.

Sử dụng apply_discount_in_place giúp thay đổi
trực tiếp list ban đầu và chỉ tốn O(1) bộ nhớ phụ.

## 5. Số lần kiểm tra percent; list có bị giảm giá dở dang không

Với gian hàng có 200.000 sản phẩm,
hàm discounted_copy gọi discounted_price
200.000 lần.

Do đó, điều kiện kiểm tra percent bên trong
discounted_price được thực hiện 200.000 lần.

Trong code triển khai, discounted_copy còn
kiểm tra percent một lần trước vòng lặp.

Tổng số lần kiểm tra là:

200.000 + 1 = 200.001 lần.

Điều này không làm thay đổi Big-O vì mỗi lần
kiểm tra chỉ tốn O(1) thời gian.

Tổng thời gian vẫn là O(n).

