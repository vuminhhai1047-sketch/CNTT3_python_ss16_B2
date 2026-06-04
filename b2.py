

# Bạn không thay thế được Panadol vì nó phải gán lại giá trị nữa không được replace trực tiếp như thế
# new_prescription = old_prescription nó ko tạo ra một llisst mới , mà chỉ làm cho hai biến cùng tham chiếu đến 1 đối tượng list duy nhất trong bộ nhớ
#    - old_prescription.copy()
#    - old_prescription[:]
#    - list(old_prescription)
# new_prescription = old_prescription.copy()
# new_prescription[0] = new_prescription[0].replace("Panadol", "Paracetamol")
# new_prescription.append("Oresol")



# Danh sách thuốc ngày hôm qua (Lịch sử bệnh án cần giữ nguyên)
yesterday_prescription = ["Panadol", "Vitamin C", "Amoxicillin"]

# Hàm tạo và cập nhật đơn thuốc cho ngày mới
def update_prescription(old_prescription):
    # Lập trình viên cố gắng sao chép đơn thuốc sang ngày mới
    new_prescription = old_prescription.copy()
    # Cố gắng đổi tên thuốc ở vị trí đầu tiên (index 0) từ Panadol thành Paracetamol
    new_prescription[0] = new_prescription[0].replace("Panadol", "Paracetamol")
    # Thêm thuốc mới cho ngày hôm nay
    new_prescription.append("Oresol")
    return new_prescription
    
# Hệ thống chạy cấp thuốc cho ngày hôm nay
today_prescription = update_prescription(yesterday_prescription)
print("Đơn thuốc hôm qua:", yesterday_prescription)
print("Đơn thuốc hôm nay:", today_prescription)