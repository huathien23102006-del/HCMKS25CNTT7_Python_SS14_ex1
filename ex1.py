# Câu 1: Giá trị 15000 và 0.1 đang được gán cho tham số nào?
# Hàm được định nghĩa:
# def calculate_final_price(price, discount, shipping_fee):

# Thứ tự tham số là:
# price
# discount
# shipping_fee

# Nhưng khi gọi:
# calculate_final_price(100000, 15000, 0.1)

# Python sẽ gán theo vị trí:
# price = 100000
# discount = 15000
# shipping_fee = 0.1
# => 15000 được gán cho discount
# => 0.1 được gán cho shipping_fee

# Câu 2: Vì sao công thức cho ra số âm khổng lồ?
# Công thức:
# total = price - (price * discount) + shipping_fee

# Thay giá trị thực tế vào:
# total = 100000 - (100000 * 15000) + 0.1

# Tính:
# 100000 * 15000 = 1,500,000,000

# Nên:
# total = 100000 - 1,500,000,000 + 0.1
# total = -1,499,900,000 + 0.1
# total = -1499899999.9

# Nguyên nhân là 15000 (phí ship) bị hiểu nhầm thành tỷ lệ giảm giá, khiến chương trình tính:
# 100000 * 15000

# thay vì:
# 100000 * 0.1

# Câu 3: Vì sao dòng này gây lỗi?
# final_payment = order_total + 5000

# Lỗi:
# TypeError: unsupported operand type(s) for +: 'NoneType' and 'int'

# Xuất hiện vì:
# order_total

# đang có giá trị:
# None

# mà Python không thể cộng:
# None + 5000
# Câu 4: Biến order_total đang mang giá trị gì?
# order_total = calculate_final_price(...)

# Hàm hiện tại:
# def calculate_final_price(price, discount, shipping_fee):
#     total = price - (price * discount) + shipping_fee
#     print("Đã tính xong tổng tiền:", total)

# Hàm chỉ có:
# print(...)

# mà không có:
# return

# Trong Python, nếu hàm không có return thì mặc định:
# return None

# Do đó:
# order_total = None

# Câu 5: Khác nhau giữa print(total) và return total
# print(total)
# print(total)
# Chỉ hiển thị kết quả ra màn hình.
# Không trả giá trị cho nơi gọi hàm.

# Kết quả:
# 100
# None
# return total
# return total
# Trả kết quả về nơi gọi hàm.
# Có thể lưu vào biến và tiếp tục tính toán.

# Kết quả:
# 100
# Câu 6: Cần sửa hàm như thế nào?

# Thay:
# print("Đã tính xong tổng tiền:", total)

# bằng:
# return total

# để hàm trả về kết quả cho biến:
# order_total

# Hàm tính tổng tiền đơn hàng
def calculate_final_price(price, discount, shipping_fee):
    total = price - (price * discount) + shipping_fee
    return total

# Giá 100000, giảm giá 10%, phí ship 15000
order_total = calculate_final_price(100000, 0.1, 15000)

# Cộng thêm phí đóng gói
final_payment = order_total + 5000

print("Khách hàng cần thanh toán:", final_payment)