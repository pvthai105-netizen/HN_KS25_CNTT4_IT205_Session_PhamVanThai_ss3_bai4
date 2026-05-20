#người dùng nhập vào luôn là kiểu str() 
# sau khi người dùng nhập thì kiểm tra xem có nhập rỗng không thì báo lỗi
# sau đó mới tới ép kiểu vì nêu ép kiểu ngay trên input hệ thống sẽ báo lỗi vì 
# hệ thống sẽ không chuyển dữ liệu từ khoảng trắng hay enter thành số mà đi check khi người dùng không nhập gì đc 
# và đặt trong vòng lặp đặt một biến cờ và cho trạng thái là true để có thể kết thúc vòng lặp khi người dùng nhập đúng thì cập nhật lại false là kết thúc 
# có 2 giải pháp là đặt cờ hoặc là đặt employee ngay từ đầu = 0 sau đó thì trong while cho employee <= 0 hệ thống sẽ tự kết thúc khi giá trị > 0
# và nên sử dụng cach đặt cờ vì nó tối ưu hơn về hiệu xuất và thao tác

print("---HỆ THỐNG KHAI BAO NHÂN SỰ MỚI---")
isConfirm = True
while isConfirm:
    user_input = input("Vui lòng nhập số lượng nhân sự mới trong tháng này: ").strip()
    if user_input == "":
        print("[LỖI] Số Lượng không hợp Lệ! Vui Lòng nhập một con số lớn hơn 0")
        continue
    total_employee = int(user_input)           
    if total_employee > 0:
        print(f"[THÀNH CÔNG] Đã ghi nhận yêu cầu cấp phát tài sản cho {total_employee} nhân sự mới")
        isConfirm = False
    else:
        print("[LỖI] Số Lượng không hợp Lệ! Vui Lòng nhập một con số lớn hơn 0")

print("---CHƯƠNG TRÌNH KẾT THÚC---")