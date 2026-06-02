order_list = [
    "GE001 - PENDING",
    "GE002 - ASSIGNED",
    "GE003 - DELIVERING"
]

while True:
    print("\n===== HỆ THỐNG ĐIỀU PHỐI GRAB EXPRESS =====")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Gán tài xế cho đơn hàng")
    print("3. Cập nhật trạng thái giao hàng")
    print("4. Hủy đơn hàng")
    print("5. Thoát chương trình")
    
    choice = input("Vui lòng chọn chức năng (1-5): ").strip()
    
    if choice == "1":
        print("\n----------------------------------------------")
        if not order_list:
            print("Danh sách đơn hàng hiện đang trống.")
        else:
            print("Danh sách đơn hàng hiện tại:")
            for index, order in enumerate(order_list, start=1):
                print(f"{index}. {order}")
        print("----------------------------------------------")
                
    elif choice == "2":
        target_id = input("Nhập mã đơn hàng cần gán tài xế: ").strip().upper()
        found = False
        
        for i in range(len(order_list)):
            parts = order_list[i].split(" - ")
            order_code = parts[0].strip()
            status = parts[1].strip()
            
            if order_code == target_id:
                found = True
                if status == "PENDING":
                    order_list[i] = f"{order_code} - ASSIGNED"
                    print(f"Thành công: Đã gán tài xế cho đơn hàng {order_code}. Trạng thái cập nhật thành ASSIGNED.")
                else:
                    print("Chỉ có thể gán tài xế cho đơn hàng đang chờ xử lý.")
                break
                
        if not found:
            print("Không tìm thấy mã đơn hàng.")
            
    elif choice == "3":
        target_id = input("Nhập mã đơn hàng cần cập nhật trạng thái: ").strip().upper()
        found = False
        
        for i in range(len(order_list)):
            parts = order_list[i].split(" - ")
            order_code = parts[0].strip()
            status = parts[1].strip()
            
            if order_code == target_id:
                found = True
                if status == "ASSIGNED":
                    order_list[i] = f"{order_code} - DELIVERING"
                    print(f"Thành công: Đơn hàng {order_code} đã chuyển sang trạng thái DELIVERING.")
                elif status == "DELIVERING":
                    order_list[i] = f"{order_code} - COMPLETED"
                    print(f"Thành công: Đơn hàng {order_code} đã chuyển sang trạng thái COMPLETED.")
                elif status == "PENDING":
                    print("Đơn hàng chưa được gán tài xế, không thể chuyển sang trạng thái giao hàng.")
                elif status == "COMPLETED":
                    print("Đơn hàng đã hoàn tất, không thể cập nhật tiếp.")
                elif status == "CANCELLED":
                    print("Đơn hàng đã bị hủy, không thể cập nhật.")
                break
                
        if not found:
            print("Không tìm thấy mã đơn hàng.")
            
    elif choice == "4":
        target_id = input("Nhập mã đơn hàng cần hủy: ").strip().upper()
        found = False
        
        for i in range(len(order_list)):
            parts = order_list[i].split(" - ")
            order_code = parts[0].strip()
            status = parts[1].strip()
            
            if order_code == target_id:
                found = True
                if status in ["PENDING", "ASSIGNED"]:
                    order_list[i] = f"{order_code} - CANCELLED"
                    print(f"Thành công: Đơn hàng {order_code} đã được hủy thành công (CANCELLED).")
                elif status == "DELIVERING":
                    print("Đơn hàng đang được giao, không thể hủy.")
                elif status == "COMPLETED":
                    print("Đơn hàng đã hoàn tất, không thể hủy.")
                elif status == "CANCELLED":
                    print("Đơn hàng đã được hủy trước đó.")
                break
                
        if not found:
            print("Không tìm thấy mã đơn hàng.")
            
    elif choice == "5":
        print("Thoát chương trình")
        break
        
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")