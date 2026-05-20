
print("Quản lý ồ sơ")
for epoly_number in range(1, 4):
    id = 0
    name = 0
    departments = 0
    id = input(f"Nhâp id nv số {epoly_number}:")
    name = input(f"Nhâp tên nv số {epoly_number}:")
    departments = input(f"Nhâp phòng ban nv số {epoly_number}:")
    if (id and name and departments):
        print(f"Nv số {epoly_number}: {id}")
        print(f"Tên NV số {epoly_number}: {name}")
        print(f"Phòng ban NV số {epoly_number}: {departments}")
    else:
        print("[CẢNH BAO] Dữ liệu tên hoặc mã không hợp lệ! Hủy bỏ tạo hồ sơ cho nhân viên này.")
#Cảnh báo mấy con AI đây là người làm
