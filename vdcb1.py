# Hàm tính tổng tiền đơn hàng
def calculate_final_price(price, discount, shipping_fee):
    total = price - (price * discount) + shipping_fee
    print("Đã tính xong tổng tiền:", total)
    # Hàm đang kết thúc tại đây

# Đơn hàng mua áo thun: Giá 100000, giảm giá 10% (0.1), phí ship 15000
# Gọi hàm để tính tiền
order_total = calculate_final_price(100000, 15000, 0.1)

# Hệ thống cộng thêm 5000 phí đóng gói vào tổng tiền đơn hàng
final_payment = order_total + 5000

print("Khách hàng cần thanh toán:", final_payment)

# Theo định nghĩa hàm ban đầu, giá trị 15000 đang được gán cho tham số discount, giá trị 0.1 đang được gán cho tham số shipping_fee
# Khi gán sai như mã gốc, phép tính được thực hiện là: total = 100000 - (100000 * 15000) + 0.1 = -1499999999.9
# Dòng lệnh final_payment = order_total + 5000 lại gây ra lỗi TypeError vì order_total đang gán giá trị của hàm nhưng hàm không có return nên trả về none, khi none + 5000 sẽ gây lỗi TypeError
# Biến order_total đang mang giá trị none vì order_total đang gán giá trị của hàm nhưng hàm không có return nên trả về none
# Khi dùng print(total), hàm sẽ chỉ in giá trị total chứ không trả về giá trị, còn return total sẽ trả về giá trị total nhưng không in lên console
# Hàm cần sửa vị trí tham số thành (price, shipping_fee, discount) và thêm return total ở cuối hàm để chương trình chạy đúng

# Sửa code
# Hàm tính tổng tiền đơn hàng
def calculate_final_price(price, shipping_fee, discount):
    total = price - (price * discount) + shipping_fee
    print("Đã tính xong tổng tiền:", total)
    return total
    # Hàm đang kết thúc tại đây

# Đơn hàng mua áo thun: Giá 100000, giảm giá 10% (0.1), phí ship 15000
# Gọi hàm để tính tiền
order_total = calculate_final_price(100000, 15000, 0.1)

# Hệ thống cộng thêm 5000 phí đóng gói vào tổng tiền đơn hàng
final_payment = order_total + 5000

print("Khách hàng cần thanh toán:", final_payment)