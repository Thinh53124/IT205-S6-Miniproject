stock_laptop = 0
stock_phone = 0
stock_tablet = 0

while True:
    print("   HỆ THỐNG QUẢN LÝ KHO HÀNG   ")
    print("="*30)
    print("1. Xem báo cáo tồn kho")
    print("2. Nhập kho")
    print("3. Xuất kho")
    print("4. Cảnh báo hàng tồn kho thấp")
    print("0. Thoát chương trình")
    
    choice = input("Nhập lựa chọn của bạn (0-4): ")
    
    if choice == "0":
        print("\nThoát chương trình. Tạm biệt!")
        break
        
    elif choice == "1":
        print("\n--- BÁO CÁO TỒN KHO CHI TIẾT ---")
        
        print(f"Laptop ({stock_laptop}): ", end="")
        for _ in range(stock_laptop):
            print("*", end="")
        print()
        
        print(f"Phone  ({stock_phone}): ", end="")
        for _ in range(stock_phone):
            print("*", end="")
        print()
        
        print(f"Tablet ({stock_tablet}): ", end="")
        for _ in range(stock_tablet):
            print("*", end="")
        print()

    elif choice == "2":
        print("\n--- NHẬP KHO HÀNG HÓA ---")
        print("1. Laptop\n2. Phone\n3. Tablet")
        item_choice = input("Chọn mặt hàng muốn nhập (1-3): ")
        
        if item_choice == "1" or item_choice == "2" or item_choice == "3":
            while True:
                try:
                    qty = int(input("Nhập số lượng cần thêm: "))
                    if qty >= 0:
                        break
                    print("Số lượng không hợp lệ, vui lòng nhập lại!")
                except ValueError:
                    print("Số lượng không hợp lệ, vui lòng nhập lại!")
            
            if item_choice == "1":
                stock_laptop += qty
            elif item_choice == "2":
                stock_phone += qty
            elif item_choice == "3":
                stock_tablet += qty
            print("=> Nhập kho thành công!\n")
        else:
            print("Lựa chọn mặt hàng không hợp lệ! Hủy giao dịch.\n")

    elif choice == "3":
        print("\n--- XUẤT KHO HÀNG HÓA ---")
        print("1. Laptop\n2. Phone\n3. Tablet")
        item_choice = input("Chọn mặt hàng muốn xuất (1-3): ")
        
        if item_choice == "1" or item_choice == "2" or item_choice == "3":
            while True:
                try:
                    qty = int(input("Nhập số lượng cần xuất: "))
                    if qty >= 0:
                        break
                    print("Số lượng không hợp lệ, vui lòng nhập lại!")
                except ValueError:
                    print("Số lượng không hợp lệ, vui lòng nhập lại!")
                
            if item_choice == "1":
                if qty > stock_laptop:
                    print("[LỖI] Không đủ hàng! (Tồn kho hiện tại:", stock_laptop, ")")
                else:
                    stock_laptop -= qty
                    print("=> Xuất kho thành công!\n")
            elif item_choice == "2":
                if qty > stock_phone:
                    print("[LỖI] Không đủ hàng! (Tồn kho hiện tại:", stock_phone, ")")
                else:
                    stock_phone -= qty
                    print("=> Xuất kho thành công!\n")
            elif item_choice == "3":
                if qty > stock_tablet:
                    print("[LỖI] Không đủ hàng! (Tồn kho hiện tại:", stock_tablet, ")")
                else:
                    stock_tablet -= qty
                    print("=> Xuất kho thành công!\n")
        else:
            print("Lựa chọn mặt hàng không hợp lệ! Hủy giao dịch.")

    elif choice == "4":
        print("\n--- HỆ THỐNG CẢNH BÁO TỒN KHO THẤP ---")
        has_warning = False
        
        if stock_laptop < 10 and stock_laptop > 0:
            print(f"[CẢNH BÁO] Mặt hàng Laptop sắp hết (Chỉ còn {stock_laptop} sản phẩm).")
            has_warning = True
        elif stock_laptop == 0 :
            print(f"[CẢNH BÁO] Đã hết hàng [Laptop] trong kho")
            has_warning = True


        if stock_phone < 10 and stock_phone > 0:
            print(f"[CẢNH BÁO] Mặt hàng Phone sắp hết (Chỉ còn {stock_phone} sản phẩm).")
            has_warning = True
        elif stock_phone == 0 :
            print(f"[CẢNH BÁO] Đã hết hàng [Phone] trong kho")
            has_warning = True

        if stock_tablet < 10 and stock_tablet > 0:
            print(f"[CẢNH BÁO] Mặt hàng Tablet sắp hết (Chỉ còn {stock_tablet} sản phẩm).")
            has_warning = True
        elif stock_tablet == 0 :
            print(f"[CẢNH BÁO] Đã hết hàng [Tablet] trong kho\n")
            has_warning = True
            
        if not has_warning:
            print("Tất cả các mặt hàng đều an toàn (Tồn kho >= 10).\n")

    else:
        print("Lựa chọn không hợp lệ! Vui lòng nhập lại số từ 0 đến 4.\n")