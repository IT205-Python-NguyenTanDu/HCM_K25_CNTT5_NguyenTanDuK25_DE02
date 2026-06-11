list_product = [
    {"id": "SP001",
     "name_product": "Chuot khong day logitech",
     "price": 250000,
     "quantity": 15,
     "safety_stock": 20,
     "total_inventory": 3750000
    }
     
]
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

update_price_and_quantity()
print(list_product)