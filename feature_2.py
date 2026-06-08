inventory_stock = 10
total_revenue = 0

while True:
    try:
        quantity_input = int(input("Nhập số lượng hàng muốn mua: "))

    except ValueError:
        print("Số lượng hàng không hợp lệ. Vui lòng nhập lại")
        
    else:
        if quantity_input > 0:
            break
        
        print("Số lượng hàng muốn mua phải lớn hơn 0")
        
while True:
    try:
        price_input = int(input("Nhập vào giá sản phẩm: "))

    except ValueError:
        print("Số lượng hàng không hợp lệ. Vui lòng nhập lại")       
        
    else:
        if price_input > 0:
            break
        
        print("Đơn giá phải lớn hơn 0") 

def process_sale(quantity: int, price: int):
    if quantity > inventory_stock:
        print(f"Lỗi: Không đủ hàng trong kho. Tồn kho hiện tại chỉ còn {inventory_stock}")
        return
    
    return calculate_final_price(quantity, price)
    
def calculate_final_price(quantity: int, price: int):
    temp_total = quantity * price
    discount = 0.1 if temp_total >= 1000 else 0
    vat = temp_total * (1 - discount) * 0.08
    
    return temp_total, discount, vat

bill = process_sale(quantity_input, price_input)

if bill is not None:
    temp_total, discount, vat = bill
    final_total = temp_total * (1 - discount) + vat
    
    inventory_stock -= quantity_input
    total_revenue += final_total
    
    print("-> Hoá đơn chi tiết:")
    print(f"Số lượng: {quantity_input} | Đơn giá: ${price_input}")
    print(f"Tạm tính: ${temp_total}")
    print(f"Giảm giá ({int(discount * 100)}%): ${temp_total * discount}")
    print(f"Thuế VAT (8%): ${vat}")
    print(f"Tổng thanh toán: ${final_total}")
    print("Đã bán hàng thành công!")
    