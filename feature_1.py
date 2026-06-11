# list_product = (
#     {"id": "SP001",
#     "product_name": "Chuot khong day Logitech",
#     "price": 250000,
#     "quantity": 15,
#     "safety_stock": 20,
#     "total_inventory": 3750000}
# )
list_product = []
    
def display_list_warehouse(list_product):
    if len(list_product)==0:
        print("Danh sách chưa có sản phẩm nào")
        return
    print(f"{'Mã sản phẩm'}<:{20} | {'Tên sản phẩm'}:<{30} | {'Đơn giá'}:<{20} | {'Số lượng tồn kho'}:<{10} | {'Định mức tồn kho'}:<{20} | {'Tổng giá trị tồn kho'}:<{40}")
    print("-"*50)
    for product in list_product:
        print(f"{product['id']}<:{20} | {product['product_name']}:<{30} | {product['price']}:<{20} | {product['quantity']}:<{10} | {product['safety_stock']}:<{20} | {product['total_inventory']}:<{40}")
    print("-"*50)

display_list_warehouse(list_product)