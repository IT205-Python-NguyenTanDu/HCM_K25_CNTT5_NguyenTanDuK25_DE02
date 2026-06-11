menu=(
    "1. Hiển thị danh sách kho hàng",
    "2. Khai báo sản phẩm",
    "3. Cập nhật số lượng và giá vốn",
    "4. Xóa sản phẩm khỏi danh mục",
    "5. Tìm kiếm sản phẩm",
    "6. Thống kê trạng thái kho hàng",
    "7. Phân loại trạng thái tự động",
    "8. Thoát chương trình"
)

list_product = [
    {"id": "SP001",
     "name_product": "Chuot khong day logitech",
     "price": 250000,
     "quantity": 15,
     "safety_stock": 20,
     "total_inventory": 3750000
    }     
]


def show_menu():
    print("-"*50)
    print("DANH SÁCH KHO HÀNG".center(50))
    print("-"*50)
    for item in menu:
        print(item)
    print("-"*50)


def display_list_warehouse(list_product):
    if len(list_product)==0:
        print("Danh sách chưa có sản phẩm nào")
        return
    print(f"{'Mã sản phẩm'}<:{20} | {'Tên sản phẩm'}:<{30} | {'Đơn giá'}:<{20} | {'Số lượng tồn kho'}:<{10} | {'Định mức tồn kho'}:<{20} | {'Tổng giá trị tồn kho'}:<{40}")
    print("-"*50)
    for product in list_product:
        print(f"{product['id']}<:{20} | {product['product_name']}:<{30} | {product['price']}:<{20} | {product['quantity']}:<{10} | {product['safety_stock']}:<{20} | {product['total_inventory']}:<{40}")
    print("-"*50)

def add_new_product():
    new_id = input("Nhập mã sản phẩm: ").strip()
    if new_id == "":
        print("Không được bỏ trống!")

    new_name = input("Nhập tên sản phẩm: ").strip()
    if new_name == "":
        print("Không được bỏ trống!")

    new_price = input("Nhập đơn giá sản phẩm: ").strip()
    if new_price == "":
        print("Không được bỏ trống!")
    new_price = int(new_price)

    new_quantity = input("Nhập số lượng sản phẩm: ").strip()
    if new_quantity == "":
        print("Không được bỏ trống!")
    new_quantity = int(new_quantity)

    new_safety_stock = input("Nhập định mức tối thiểu: ").strip()
    if new_safety_stock == "":
        print("Không được bỏ trống!")

    new_total_inventory = new_quantity * new_price 

    product = {
        "id": new_id,
        "product_name": new_name,
        "price": new_price,
        "quantity": new_quantity,
        "safety_stock": new_safety_stock,
        "total_inventory":new_total_inventory
    }

    list_product.append(product)


def update_price_and_quantity():
    if len(list_product)==0:
        print("Danh sách chưa có sản phẩm nào")
        return

    search_id = input("Nhập mã sản phẩm cần cập nhật: ")
    for product in list_product:
        if search_id == product['id']:
            new_price = input("Nhập đơn giá sản phẩm: ").strip()
            if new_price == "":
                print("Không được bỏ trống!")
            new_price = int(new_price)

            new_quantity = input("Nhập số lượng sản phẩm: ").strip()
            if new_quantity == "":
                print("Không được bỏ trống!")
            new_quantity = int(new_quantity)

            new_total_inventory = new_quantity * new_price

            product["price"]=new_price,
            product["quantity"]=new_quantity,
            product["total_inventory"]=new_total_inventory
            print("Cập nhật thành công!")
            break
    else:
        print("Không tìm thấy sản phẩm!")

def main():
    while True:
        show_menu()
        user_choice = input("Nhập lựa chọn của bạn: ").strip()
        if user_choice == "":
            print("Không được bỏ trống!")
        match user_choice:
            case "1":
                display_list_warehouse(list_product)
            case "2":
                add_new_product()
            case "3":
                update_price_and_quantity()
            case "4":
                pass
            case "5":
                pass
            case "6":
                pass
            case "7":
                pass
            case "8":
                print("Thoát chương trình!")
                break
            case "_":
                print("Lựa chọn không hợp lệ!\nVui lòng chọn (1-8)")

if __name__ == "__main__":
    main()