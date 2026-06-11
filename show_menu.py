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
def show_menu():
    print("-"*50)
    print("DANH SÁCH KHO HÀNG".center(50))
    print("-"*50)
    for item in menu:
        print(item)
    print("-"*50)

show_menu()