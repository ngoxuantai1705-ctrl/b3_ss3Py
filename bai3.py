

# Code python
print("===== TECHCORP HR ONBOARDING SYSTEM =====")

# Lặp đúng 3 nhân viên
for employee_index in range(1, 4):

    print(f"\n--- Nhập thông tin nhân viên thứ {employee_index} ---")

    # Nhập dữ liệu
    employee_id = input("Nhập mã nhân viên: ")
    employee_name = input("Nhập họ và tên nhân viên: ")
    department = input("Nhập phòng ban công tác: ")

    # =========================================
    # KIỂM TRA EDGE CASE
    # - Bỏ trống dữ liệu
    # - Chỉ chứa khoảng trắng
    # =========================================

    if employee_id.strip() == "" or employee_name.strip() == "":

        print("\n[CẢNH BÁO] Dữ liệu tên hoặc mã không hợp lệ!")
        print("Hủy bỏ tạo hồ sơ cho nhân viên này.")

    else:
        # =========================================
        # IN PHIẾU HỒ SƠ NHÂN SỰ
        # =========================================

        print("\n========== HỒ SƠ NHÂN SỰ ĐIỆN TỬ ==========")

        print(f"Mã nhân viên : {employee_id}")
        print(f"Họ và tên    : {employee_name}")
        print(f"Phòng ban    : {department}")

        print("==========================================")


# Kết thúc chương trình
print("\nĐã hoàn tất onboarding cho 3 nhân sự.")
print("Chương trình kết thúc.")

