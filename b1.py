# Câu 1:
# Hàm được định nghĩa:
# calculate_final_price(price, discount, shipping_fee)
#
# Nhưng khi gọi:
# calculate_final_price(100000, 15000, 0.1)
#
# => 100000 được gán cho price
# => 15000 được gán cho discount
# => 0.1 được gán cho shipping_fee

# Câu 2:
# Công thức thực tế chương trình đang tính:
#
# total = 100000 - (100000 * 15000) + 0.1
#
# => total = 100000 - 1500000000 + 0.1
# => total = -1499999999.9
#
# Nguyên nhân:
# 15000 đáng lẽ là phí ship nhưng lại bị truyền vào
# tham số discount, khiến phép giảm giá bị sai hoàn toàn.

# Câu 3:
# Dòng:
# final_payment = order_total + 5000
# gây lỗi TypeError vì order_total là None.

# Câu 4:
# order_total nhận giá trị None vì hàm chỉ dùng print()
# mà không dùng return.
#
# Khi một hàm không có return, Python tự động trả về None.

# Câu 5:
# print(total):
# - Chỉ hiển thị kết quả ra màn hình.
# - Không trả dữ liệu về nơi gọi hàm.
#
# return total:
# - Trả kết quả về nơi gọi hàm.
# - Có thể lưu vào biến để tiếp tục xử lý.

# Câu 6:
# Cần sửa:
# - Truyền đúng thứ tự tham số:
#   price, discount, shipping_fee
# - Dùng return total thay vì print(total)


def calculate_final_price(price, discount, shipping_fee):
    total = price - (price * discount) + shipping_fee
    return total


# Giá sản phẩm: 100000
# Giảm giá: 10% = 0.1
# Phí ship: 15000
order_total = calculate_final_price(100000, 0.1, 15000)

# Cộng thêm phí đóng gói
final_payment = order_total + 5000

print("Khách hàng cần thanh toán:", final_payment)