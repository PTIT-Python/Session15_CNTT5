'''
    Variable:
        inventory_stock = 100 (Số lượng sản phẩm ban đầu trong kho)
        total_revenue = 0.0 (Tổng doanh thu ban đầu)
    
    Function:
        Feature_1:
            add_stock(amount)
        
        Feature_2:
            process_sale(quantity)
            calculate_final_price(quantity, price)
            
        Feature_3:
            print_report()
'''

inventory_stock = 100
total_revenue = 0

def log_output(content):
    print("-"*20)
    print(content)
    print("-"*20)

def add_stock(amount):
    global inventory_stock
    inventory_stock += amount
    
    print(f"Đã nhập thành công {amount} sản phẩm")
    print(f"Tồn kho hiện tại: {inventory_stock}")

def process_sale(quantity: int, price: int):
    if quantity > inventory_stock:
        print(f"Lỗi: Không đủ hàng trong kho. Tồn kho hiện tại chỉ còn {inventory_stock}")
        return
    
    return calculate_final_price(quantity, price)
    
def calculate_final_price(quantity: int, price: int):
    temp_total = quantity * price
    discount = 0.1 if temp_total >= 1000 else 0
    vat = temp_total * (1 - discount) * 0.08
    
    return temp_total, discount, vat, "Hello"

def accept_user_input(content, error_message, validate_message):
    while True:
        try:
            user_input = int(input(f"{content}: "))

        except ValueError:
            print(f"{error_message}")
        
        else:
            if user_input > 0:
                return user_input
            
            print(validate_message)

def main():
    global inventory_stock
    global total_revenue
    while True:
        print(" TECHSTORE MANAGEMENT SYSTEM ".center(50, "="))
        print("1. Nhập thêm hàng vào kho")
        print("2. Bán hàng (Tính toán hoá đơn)")
        print("3. Xem báo cáo tổng quan")
        print("4. Thoát chương trình")
        print("="*50)
        
        user_choice = input("Chọn chức năng (1 - 4): ")
        
        match user_choice:
            case "1":
                stock_input = accept_user_input(
                    "Nhập số lượng hàng muốn thêm", 
                    "Số lượng hàng không hợp lệ. Vui lòng nhập lại", 
                    "Số lượng hàng phải lớn hơn 0"
                )
                add_stock(stock_input)
                
            case "2":
                quantity_input = accept_user_input(
                    "Nhập số lượng hàng muốn mua",
                    "Số lượng hàng không hợp lệ. Vui lòng nhập lại",
                    "Số lượng hàng muốn mua phải lớn hơn 0"
                )
                
                price_input = accept_user_input(
                    "Nhập vào giá sản phẩm",
                    "Số lượng hàng không hợp lệ. Vui lòng nhập lại",
                    "Đơn giá phải lớn hơn 0"
                )
                
                bill = process_sale(quantity_input, price_input)

                if bill is not None:
                    temp_total, discount, vat, _ = bill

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
            case "3":
                print("3")
            case "4":
                print("Thoát chương trình...")
                break
            case _:
                print("Không hợp lệ. Vui lòng nhập lại!!!")
        
if __name__ == "__main__":
    main()