# 1. PHÂN TÍCH VÀ ĐỀ XUẤT GIẢI PHÁP

# Phân tích Input/Output
# - Input:
#   + Tuổi (age): Số nguyên.
#   + Huyết áp tâm thu (systolic): Số nguyên.
#   + Đường huyết (blood_sugar): Số nguyên.
# - Output: Thông báo lỗi nếu có số âm, hoặc in ra kết quả duyệt "ĐỦ ĐIỀU KIỆN PHẪU THUẬT" / "TỪ CHỐI PHẪU THUẬT" kèm lý do cụ thể.

# Đề xuất 2 giải pháp
# Để giải quyết bài toán này, mình có thể dùng 2 cách tiếp cận sau:
# Cách 1: Gộp điều kiện. Dùng các toán tử logic and/or để gom tất cả các điều kiện y khoa vào chung một dòng lệnh if.
# + Độ ngắn gọn của code: Code rất ngắn, viết ít dòng vì các điều kiện gom hết lại một chỗ.
# + Độ phức tạp khi đọc code: Thụt lề ít, nhìn code phẳng nhưng dòng lệnh if sẽ bị dài dòng, khó đọc vì chứa quá nhiều biểu thức so sánh.
# + Trải nghiệm người dùng & Giá trị y khoa: Tệ, vì khi từ chối phẫu thuật hệ thống chỉ có thể báo chung chung là không đủ điều kiện, bác sĩ không biết chính xác bệnh nhân bị trượt ở chỉ số nào .
# Cách 2: Điều kiện lồng nhau (Nested If). Tách riêng việc kiểm tra bẫy dữ liệu ở ngoài, sau đó lồng các câu lệnh if-else vào nhau để kiểm tra và bóc tách từng chỉ số y khoa một.
# + Độ ngắn gọn của code: Dài hơn Cách 1 do phải viết riêng câu lệnh rẽ nhánh cho từng chỉ số.
# + Độ phức tạp khi đọc code: Thụt lề nhiều tầng hơn, cấu trúc phân cấp rõ ràng.
# + Trải nghiệm người dùng & Giá trị y khoa: Rất tốt, hệ thống có thể chỉ ra chính xác lý do vì sao bệnh nhân bị từ chối, 
#   giúp bác sĩ có hướng xử lý kịp thời.

# Chốt lựa chọn: Chọn Cách 2.
# Lý do và trade-off: Chấp nhận đánh đổi là code sẽ dài hơn và thụt lề nhiều hơn một chút, nhưng đổi lại giá trị y khoa cực kỳ cao. 
# Trong bệnh viện, việc biết rõ lý do từ chối phẫu thuật (ví dụ do huyết áp hay đường huyết) là cực kỳ quan trọng 
# để bác sĩ điều trị phân phác đồ hạ huyết áp/đường huyết ngay cho bệnh nhân, đảm bảo an toàn tính mạng.


# 2. TRIỂN KHAI CODE PYTHON

age = int(input("Nhập tuổi bệnh nhân: "))
systolic = int(input("Nhập huyết áp tâm thu (mmHg): "))
blood_sugar = int(input("Nhập đường huyết (mg/dL): "))

if age < 0 or systolic < 0 or blood_sugar < 0:
    print("\nDữ liệu nhập vào không hợp lệ")
else:
    if age >= 75:
        print("\nTỪ CHỐI PHẪU THUẬT: Bệnh nhân từ 75 tuổi trở lên (Vượt giới hạn tuổi an toàn).")
    elif systolic < 90 or systolic > 140:
        print("\nTỪ CHỐI PHẪU THUẬT: Huyết áp tâm thu ngoài khoảng an toàn (90 - 140 mmHg).")
    elif blood_sugar >= 150:
        print("\nTỪ CHỐI PHẪU THUẬT: Chỉ số đường huyết vượt ngưỡng an toàn (Dưới 150 mg/dL).")
    else:
        print("\nĐỦ ĐIỀU KIỆN PHẪU THUẬT")