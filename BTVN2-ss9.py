# Phân tích :
# express_orders.insert(0, "GE100-FAST")
# - Sau khi chạy thì đơn hàng "GE100-FAST" được đưa lên đầu danh sách
# express_orders[1] = "GE102-UPDATED"
# - Sửa nhầm đơn hàng "GE101" do vừa thêm "GE100-FAST" vào đầu list nên đơn hàng "GE101" có index=1
# express_orders.pop(3)
# - Dòng này xóa sai do thêm mới một đơn hàng vào đầu nên mỗi đơn hàng lùi lại 1 index
# - Phương thức pop() k truyền index sẽ lấy phần tử cuối cùng của list
# current_order = express_orders.pop()
# - Dòng này sai do lấy đơn hàng cuối cùng chứ không phải đơn hàng đầu tiên

# Code hoàn chỉnh :
express_orders = ["GE101", "GE102-WRONG", "GE103-CANCEL"]
express_orders.append("GE104")
express_orders.insert(0, "GE100-FAST")

express_orders[2] = "GE102-UPDATED"

express_orders.pop(3)

current_order = express_orders.pop(0)

print("Danh sách đơn hàng còn lại:", express_orders)
print("Đơn hàng đang giao:", current_order)