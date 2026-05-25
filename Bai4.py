# =========================================
# HỆ THỐNG TIẾP NHẬN VÀ CHUẨN HÓA SINH HIỆU
# =========================================

print("=" * 55)
print("   HỆ THỐNG TIẾP NHẬN VÀ CHUẨN HÓA SINH HIỆU")
print("=" * 55)

# Nhập mã bệnh nhân
ma_benh_nhan = input("Nhập mã bệnh nhân: ")

# Nhập nhiệt độ dưới dạng String
nhiet_do_str = input("Nhập nhiệt độ cơ thể: ")

# Ép kiểu sang Float
nhiet_do = float(nhiet_do_str)

# Nhập nhịp tim dưới dạng String
nhip_tim_str = input("Nhập nhịp tim: ")

# Ép kiểu sang Integer
nhip_tim = int(nhip_tim_str)

# Hiển thị kết quả
print("\n")
print("=" * 55)
print("         THÔNG TIN SINH HIỆU BỆNH NHÂN")
print("=" * 55)

print(f"Mã bệnh nhân : {ma_benh_nhan}")

print(f"Nhiệt độ     : {nhiet_do}")
print(f"Kiểu dữ liệu : {type(nhiet_do)}")

print()

print(f"Nhịp tim     : {nhip_tim}")
print(f"Kiểu dữ liệu : {type(nhip_tim)}")

print("=" * 55)
print(" Chuẩn hóa dữ liệu thành công!")
print("=" * 55)