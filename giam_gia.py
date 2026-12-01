from giam_gia import (
    discounted_price,
    apply_discount_in_place,
    discounted_copy,
    total_after_discount
)


# Kiểm tra 1: Công thức giảm giá và làm tròn
assert discounted_price(259000, 15) == 220000
assert discounted_price(99000, 15) == 84000
assert discounted_price(1490000, 15) == 1266000
assert discounted_price(1999, 15) == 1000

print("PASS 1: Tính giá và làm tròn")


# Kiểm tra 2: Giá sàn
assert discounted_price(1500, 15) == 1000
assert discounted_price(1500, 90) == 1000
assert discounted_price(1000, 90) == 1000

print("PASS 2: Kiểm tra giá sàn")


# Kiểm tra 3: Xem trước không thay đổi giá gốc
prices = [259000, 99000, 1490000, 1500]
result = discounted_copy(prices, 15)

assert result == [220000, 84000, 1266000, 1000]
assert prices == [259000, 99000, 1490000, 1500]
assert result is not prices
assert discounted_copy([], 15) == []

print("PASS 3: Tạo bản sao và giữ nguyên list gốc")


# Kiểm tra 4: Tổng tiền và áp dụng tại chỗ
prices = [259000, 99000, 1490000, 1500]

assert total_after_discount(prices, 15) == 1571000
assert prices == [259000, 99000, 1490000, 1500]

old_id = id(prices)

assert apply_discount_in_place(prices, 15) is None
assert prices == [220000, 84000, 1266000, 1000]
assert id(prices) == old_id

assert apply_discount_in_place([], 15) is None
assert total_after_discount([], 15) == 0

print("PASS 4: Tổng tiền và áp dụng tại chỗ")


# Kiểm tra 5: Phần trăm không hợp lệ
for percent in [0, 91, 95, -5]:
    prices = [259000, 99000]

    for function in [
        discounted_price,
        apply_discount_in_place,
        discounted_copy,
        total_after_discount
    ]:
        if function is discounted_price:
            data = 259000
        else:
            data = prices

        try:
            function(data, percent)
        except ValueError as error:
            assert str(error) == (
                "Phần trăm giảm phải từ 1 đến 90."
            )
        else:
            raise AssertionError(
                "Chưa xử lý phần trăm không hợp lệ"
            )

    assert prices == [259000, 99000]

    for function in (
        apply_discount_in_place,
        discounted_copy,
        total_after_discount
    ):
        try:
            function([], percent)
        except ValueError as error:
            assert str(error) == (
                "Phần trăm giảm phải từ 1 đến 90."
            )
        else:
            raise AssertionError(
                "Chưa kiểm tra percent khi list rỗng"
            )

print("PASS 5: Kiểm tra phần trăm không hợp lệ")

print("\nHoàn thành: 5/5 mục kiểm tra!")