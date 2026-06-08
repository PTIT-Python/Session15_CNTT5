inventory_stock = 100

def add_stock(amount):
    global inventory_stock
    inventory_stock += amount
    
    print(f"Đã nhập thành công {amount} sản phẩm")
    print(f"Tồn kho hiện tại: {inventory_stock}")
    
while True:
    try:
        stock_input = int(input("Nhập số lượng hàng muốn thêm: "))

    except ValueError:
        print("Số lượng hàng không hợp lệ. Vui lòng nhập lại")
    
    else:
        if stock_input > 0:
            add_stock(stock_input)
            break
        
        print("Số lượng hàng phải lớn hơn 0")
