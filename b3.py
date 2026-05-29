# - I: 
#   + Lựa chọn menu (`choice`): Chuỗi ký tự '1' -> '5'.
#   + Thông tin sản phẩm: Mã SP, Tên SP (str); Giá bán, Số lượng (int).
# - O: 
#   + Danh sách sản phẩm định dạng theo yêu cầu nghiệp vụ hoặc thông báo trống.
#   + Thông báo: "Thêm sản phẩm thành công", báo trùng, hoặc báo không tìm thấy.
# - Giải pháp:
#   + Dữ liệu: Sử dụng List of Dictionaries.
#   + Chuẩn hóa: Dùng .strip().upper() xử lý khoảng trắng và chữ thường của mã SP.
#   + Kiểm tra số hợp lệ: Use .isdigit() kiểm tra chuỗi nhập vào có phải là số không. Sau đó ép sang int, kiểm tra > 0 để kiểm tra số dương.
#   + Menu: while True với match-case. Trường hợp mặc định case _ chặn lỗi chọn sai menu.
#   + Thêm: Duyệt danh sách kiểm tra trùng mã trước. Nếu không trùng và dữ liệu số hợp lệ thì gọi .append().
#   + Sửa, Xóa: Đặt cờ is_exist = False. Duyệt tìm mã, nếu thấy thì cho sửa hoặc xóa = .remove(). Nếu kết thúc vòng lặp cờ vẫn bằng `False` thì báo không tìm thấy.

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
    print('''===== HỆ THỐNG QUẢN LÝ SẢN PHẨM YODY =====
1. Hiển thị danh sách sản phẩm
2. Thêm sản phẩm mới
3. Cập nhật thông tin sản phẩm
4. Xóa sản phẩm theo mã
5. Thoát chương trình''')
    choice = input('Nhập lựa chọn của bạn(1-5): ')
    match choice:
        case '1':
            if not product_list:
                print('Danh sách trống')
            else:
                print("Danh sách sản phẩm hiện tại:")
                for i, product in enumerate(product_list):
                    print(f'{i + 1}. Mã SP: {product["product_id"]} | Tên: {product['product_name']} | Giá: {product['price']} | Số lượng: {product['quantity']}')
                print()
        case '2':
            print('\n--- THÊM SẢN PHẨM MỚI ---')
            new_id = input('Nhập mã sản phẩm: ').strip().upper()
            if not new_id:
                print('Mã sản phẩm không để trống!\n')
                continue
                
            is_duplicate = False
            for product in product_list:
                if product['product_id'] == new_id:
                    print('Mã sản phẩm bị trùng\n')
                    is_duplicate = True
                    break
            if is_duplicate:
                continue

            new_name = input('Nhập tên sản phẩm: ').strip()
            if not new_name:
                print('Tên sản phẩm không để trống!\n')
                continue
            
            price_input = input('Nhập giá sản phẩm: ').strip()
            if not price_input.isdigit():
                print('Giá không hợp lệ\n')
                continue
            new_price = int(price_input)
            if new_price <= 0:
                print('Giá không hợp lệ\n')
                continue
            
            qty_input = input('Nhập số lượng sản phẩm: ').strip()
            
            if not qty_input.isdigit():
                print('Số lượng không hợp lệ\n')
                continue
            new_qty = int(qty_input)
            if new_qty <= 0:
                print('Số lượng không hợp lệ\n')
                continue

            product_list.append({
                "product_id": new_id,
                "product_name": new_name,
                "price": new_price,
                "quantity": new_qty
            })
            print(f'Thêm sản phẩm có mã {new_id} thành công\n')

        case '3':
            print('\n--- CẬP NHẬT THÔNG TIN SẢN PHẨM ---')
            search_id = input('Nhập mã sản phẩm cần cập nhật: ').strip().upper()
            
            is_exist = False
            for product in product_list:
                if product['product_id'] == search_id:
                    is_exist = True
                    print(f"Đang cập nhật cho sản phẩm: {product['product_name']}")
                    
                    update_name = input('Nhập tên sản phẩm mới: ').strip()
                    if not update_name:
                        print('Tên không được để trống!\n')
                        break
                        
                    price_input = input('Nhập giá sản phẩm mới: ').strip()
                    if not price_input.isdigit() :
                        print('Giá không hợp lệ\n')
                        break
                    update_price = int(price_input)
                    if update_price <= 0:
                        print('Giá không hợp lệ\n')
                        break
                    
                    qty_input = input('Nhập số lượng tồn kho mới: ').strip()
                    if not qty_input.isdigit():
                        print('Số lượng không hợp lệ\n')
                        break
                    update_qty = int(qty_input)
                    if update_qty <= 0:
                        print('Số lượng không hợp lệ\n')
                        break
                        
                    product['product_name'] = update_name
                    product['price'] = update_price
                    product['quantity'] = update_qty
                    print(f'Cập nhật thông tin sản phẩm có mã {search_id} thành công!\n')
                    break
            
            if not is_exist:
                print('Không tìm thấy mã sản phẩm cần cập nhật!\n')

        case '4':
            print('\n--- XÓA SẢN PHẨM THEO MÃ ---')
            delete_id = input('Nhập mã sản phẩm cần xóa: ').strip().upper()
            
            is_exist = False
            for product in product_list:
                if product['product_id'] == delete_id:
                    product_list.remove(product)
                    is_exist = True
                    print(f'Xóa sản phẩm mã {delete_id} thành công!\n')
                    break
            if not is_exist:
                print('Không tìm thấy mã sản phẩm cần xoá!\n')

        case '5':
            print('\nThoát chương trình.')
            break
        case _:
            print('\nLựa chọn không hợp lệ, vui lòng nhập lại!\n')
            