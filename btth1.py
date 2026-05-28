# Input: thông tin sản phẩm, thông tin được nhập vào 
# Ouput: Hệ thống hiển thị:
# Danh sách sản phẩm dạng bảng
# Tổng số lượng sản phẩm
# Tổng tiền giỏ hàng
# Thông báo thành công hoặc lỗi

cart_items = [
    ["P001", "Điện thoại iPhone 15", 1, 25000000],
    ["P002", "Ốp lưng Silicon", 2, 150000]
]

while True:

    print("\n========================================")
    print("      SHOPEE CART MANAGEMENT SYSTEM")
    print("========================================")

    print("1. Xem chi tiết giỏ hàng và tổng tiền")
    print("2. Thêm sản phẩm mới hoặc cộng dồn số lượng")
    print("3. Cập nhật số lượng sản phẩm")
    print("4. Xóa sản phẩm khỏi giỏ hàng")
    print("5. Thoát chương trình")

    try:
        choice = int(input("\nMời bạn chọn chức năng (1-5): "))
    except:
        print("Lựa chọn không hợp lệ.")
        continue

    if choice == 1:

        if len(cart_items) == 0:
            print("\nGiỏ hàng đang rỗng.")
            continue

        total_quantity = 0
        total_price = 0

        print("\n========== CHI TIẾT GIỎ HÀNG ==========")

        print("-" * 90)

        print(
            f"{'STT':<5}"
            f"{'Mã SP':<10}"
            f"{'Tên sản phẩm':<30}"
            f"{'SL':<8}"
            f"{'Đơn giá':<15}"
            f"{'Thành tiền'}"
        )

        print("-" * 90)

        stt = 1

        for item in cart_items:

            product_id = item[0]
            product_name = item[1]
            quantity = item[2]
            price = item[3]

            amount = quantity * price

            total_quantity += quantity
            total_price += amount

            print(
                f"{stt:<5}"
                f"{product_id:<10}"
                f"{product_name:<30}"
                f"{quantity:<8}"
                f"{price:<15,}"
                f"{amount:,}"
            )

            stt += 1

        print("-" * 90)

        print(f"Tổng số lượng sản phẩm: {total_quantity}")
        print(f"Tổng tiền thanh toán: {total_price:,} VNĐ")

    elif choice == 2:

        print("\n========== THÊM SẢN PHẨM ==========")

        product_id = input("Nhập mã sản phẩm: ").upper()
        product_name = input("Nhập tên sản phẩm: ")

        try:
            quantity = int(input("Nhập số lượng: "))
            price = int(input("Nhập đơn giá: "))
        except:
            print("Số lượng và đơn giá phải là số.")
            continue

        if quantity <= 0 or price < 0:
            print("Số lượng và đơn giá không hợp lệ.")
            continue

        found = False

        for item in cart_items:

            if item[0] == product_id:

                item[2] += quantity

                found = True

                print("Đã cộng dồn số lượng sản phẩm.")

                break

        if found == False:

            cart_items.append([
                product_id,
                product_name,
                quantity,
                price
            ])

            print("Thêm sản phẩm thành công.")

    elif choice == 3:

        print("\n========== CẬP NHẬT SỐ LƯỢNG ==========")

        product_id = input("Nhập mã sản phẩm: ").upper()

        try:
            new_quantity = int(input("Nhập số lượng mới: "))
        except:
            print("Số lượng phải là số.")
            continue

        if new_quantity <= 0:
            print("Số lượng phải lớn hơn 0.")
            continue

        found = False

        for item in cart_items:

            if item[0] == product_id:

                item[2] = new_quantity

                found = True

                print("Cập nhật số lượng thành công.")

                break

        if found == False:
            print("Mã sản phẩm không tồn tại trong giỏ hàng.")

    elif choice == 4:

        print("\n========== XÓA SẢN PHẨM ==========")

        product_id = input("Nhập mã sản phẩm cần xóa: ").upper()

        found = False

        for item in cart_items:

            if item[0] == product_id:

                cart_items.remove(item)

                found = True

                print("Xóa sản phẩm thành công.")

                break

        if found == False:
            print("Mã sản phẩm không tồn tại trong giỏ hàng.")

    elif choice == 5:

        print("\nCảm ơn bạn đã sử dụng chương trình.")
        break

    else:
        print("Lựa chọn phải từ 1 đến 5.")