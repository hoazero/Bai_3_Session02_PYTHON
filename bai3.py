# input full_name là str, không bỏ trống, không space
# age là số nguyên và chỉ nằm trong khoảng 0-150
# output full_name 1 chuỗi
# age 1 số nguyên
# thứ tự thực hiện if-else 
    # kiểm tra điều kiện các trường hợp lỗi trước
    # sau đó kiểm tra điều kiện tuổi để xin ra dòng ưu tiên khác nhau


full_name = input("Họ và tên bệnh nhân: ").strip()
age = input("Tuổi của bệnh nhân: ").strip()

if full_name == "" or age.isdigit() == False:
    print("LỖI: Tên không hợp lệ hoặc tuổi không phải số!")

else:
    age = int(age)

    if age < 0 or age > 150:
        print("LỖI: Tuổi nằm ngoài phạm vi con người (0-150)!")

    else:
        if age >= 80:
            result = "ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa."

        elif age < 6:
            result = "ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi."

        else:
            result = "KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh."

        print("\n===== PHIẾU KHÁM BỆNH ĐIỆN TỬ =====")
        print(f"Tên: {full_name}")
        print(f"Tuổi: {age}")
        print(f"Kết quả: {result}")
        