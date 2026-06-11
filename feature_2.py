# list_product = (
#     {"id": "SP001",
#     "product_name": "Chuot khong day Logitech",
#     "price": 250000,
#     "quantity": 15,
#     "safety_stock": 20,
#     "total_inventory": 3750000}
# )
list_product = []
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

add_new_product()