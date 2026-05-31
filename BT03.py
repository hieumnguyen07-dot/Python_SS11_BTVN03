product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 15
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 10
    }
]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ SẢN PHẨM YODY =====")
    print("1. Hiển thị danh sách sản phẩm")
    print("2. Thêm sản phẩm mới")
    print("3. Cập nhật thông tin sản phẩm")
    print("4. Xóa sản phẩm theo mã")
    print("5. Thoát chương trình")
    
    choice = input("Nhập lựa chọn của bạn (1-5): ").strip()
    
    if choice == "1":
        if not product_list:
            print("Danh sách sản phẩm hiện đang trống.")
        else:
            print("Danh sách sản phẩm hiện tại:")
            for index, prod in enumerate(product_list, start=1):
                print(f"{index}. Mã SP: {prod['product_id']} | Tên: {prod['product_name']} | Giá: {prod['price']} | Số lượng: {prod['quantity']}")

    elif choice == "2":
        raw_id = input("Nhập mã sản phẩm: ")
        product_id = raw_id.strip().upper()
        
        if not product_id:
            print("Mã sản phẩm không được để trống!")
            continue
            
        is_duplicate = any(prod["product_id"] == product_id for prod in product_list)
        if is_duplicate:
            print("Mã sản phẩm bị trùng!")
            continue
            
        product_name = input("Nhập tên sản phẩm: ").strip()
        raw_price = input("Nhập giá sản phẩm: ").strip()
        raw_quantity = input("Nhập số lượng sản phẩm: ").strip()
        
        if not (raw_price.isdigit() and int(raw_price) > 0 and raw_quantity.isdigit() and int(raw_quantity) > 0):
            print("Giá/Số lượng không hợp lệ!")
            continue
            
        new_product = {
            "product_id": product_id,
            "product_name": product_name,
            "price": int(raw_price),
            "quantity": int(raw_quantity)
        }
        product_list.append(new_product)
        print("Thêm sản phẩm thành công!")
        
    elif choice == "3":
        raw_id = input("Nhập mã sản phẩm cần cập nhật: ")
        product_id = raw_id.strip().upper()
        
        target_product = None
        for prod in product_list:
            if prod["product_id"] == product_id:
                target_product = prod
                break
                
        if target_product is None:
            print("Không tìm thấy mã sản phẩm cần cập nhật!")
            continue
            
        new_name = input("Nhập tên sản phẩm mới: ").strip()
        raw_price = input("Nhập giá sản phẩm mới: ").strip()
        raw_quantity = input("Nhập số lượng tồn kho mới: ").strip()
        
        if not (raw_price.isdigit() and int(raw_price) > 0 and raw_quantity.isdigit() and int(raw_quantity) > 0):
            print("Giá/Số lượng không hợp lệ!")
            continue
            
        target_product["product_name"] = new_name
        target_product["price"] = int(raw_price)
        target_product["quantity"] = int(raw_quantity)
        print("Cập nhật thông tin sản phẩm thành công!")
        
    elif choice == "4":
        raw_id = input("Nhập mã sản phẩm cần xóa: ")
        product_id = raw_id.strip().upper()

        target_product = None
        for prod in product_list:
            if prod["product_id"] == product_id:
                target_product = prod
                break
                
        if target_product is None:
            print("Không tìm thấy mã sản phẩm cần xoá!")
            continue
            
        product_list.remove(target_product)
        print(f"Đã xóa thành công sản phẩm có mã {product_id} ra khỏi hệ thống.")
        
    elif choice == "5":
        print("Thoát chương trình.")
        break
        
    else:
        print('"Lựa chọn không hợp lệ", vui lòng nhập lại!')