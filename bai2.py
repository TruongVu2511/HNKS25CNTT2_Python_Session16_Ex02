# Danh sách thuốc ngày hôm qua (Lịch sử bệnh án cần giữ nguyên)
yesterday_prescription = ["Panadol", "Vitamin C", "Amoxicillin"]

# Hàm tạo và cập nhật đơn thuốc cho ngày mới
def update_prescription(old_prescription):
    # Lập trình viên cố gắng sao chép đơn thuốc sang ngày mới
    new_prescription = old_prescription[:]
    # Cố gắng đổi tên thuốc ở vị trí đầu tiên (index 0) từ Panadol thành Paracetamol
    new_prescription[0] = new_prescription[0].replace("Panadol", "Paracetamol")
    # Thêm thuốc mới cho ngày hôm nay
    new_prescription.append("Oresol")
    return new_prescription
    
# Hệ thống chạy cấp thuốc cho ngày hôm nay
today_prescription = update_prescription(yesterday_prescription)
print("Đơn thuốc hôm qua:", yesterday_prescription)
print("Đơn thuốc hôm nay:", today_prescription)



# 1. Tại sao new_prescription.append("Oresol") lại làm thay đổi cả yesterday_prescription?
# Dòng lệnh:
# new_prescription = old_prescription
# không tạo ra một bản sao mới, mà chỉ gán tham chiếu: cả hai biến cùng trỏ đến cùng một vùng nhớ chứa danh sách.
# Vì vậy, khi bạn thêm "Oresol" vào new_prescription, thực chất bạn cũng đang thêm vào old_prescription → dẫn đến yesterday_prescription bị thay đổi.

# 2. Cách tạo bản sao độc lập của List
# Có nhiều cách để copy một list mà không ảnh hưởng đến list gốc, ví dụ:

# Slicing:
# new_prescription = old_prescription[:]
# list() constructor:
# new_prescription = list(old_prescription)
# Ngoài ra còn có copy() hoặc copy.deepcopy() (dùng cho list lồng nhau), nhưng với người mới học thì 2 cách trên là đơn giản nhất.

# 3. Tại sao lệnh .replace() không có tác dụng?
# .replace() là hàm của chuỗi (string). Chuỗi trong Python là immutable (không thay đổi trực tiếp).

# Khi gọi:
# new_prescription[0].replace("Panadol", "Paracetamol")
# nó trả về một chuỗi mới "Paracetamol", nhưng bạn không gán lại cho phần tử trong list.
# Do đó, giá trị "Panadol" vẫn giữ nguyên.

# 4. Cú pháp cần sửa
# Để cập nhật phần tử thực sự, phải gán lại:
# new_prescription[0] = new_prescription[0].replace("Panadol", "Paracetamol")