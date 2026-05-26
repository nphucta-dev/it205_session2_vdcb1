# Luồng thực thi của if-elif-else:
# Chương trình sẽ kiểm tra điều kiện từ trên xuống dưới.
# Khi gặp điều kiện đúng đầu tiên thì các điều kiện phía sau sẽ bị bỏ qua.

# Với heart_rate = 135:
# Điều kiện heart_rate > 100 đúng trước
# => Chương trình gán mức YELLOW
# => Khối RED không được kiểm tra nữa

# Nguyên nhân lỗi:
# Điều kiện >100 được đặt trước >120
# nên giá trị 135 bị bắt nhầm vào mức YELLOW.

# Triển khai code sửa lỗi
print("=== EMERGENCY TRIAGE SYSTEM ===")
heart_rate = int(input("Enter patient's heart rate (bpm): "))
# Hệ thống phân loại ưu tiên
if heart_rate > 120:
    print("Priority: RED - Critical condition! Immediate action required.")
elif heart_rate > 100:
    print("Priority: YELLOW - Abnormal. Monitor closely.")
elif heart_rate < 60:
    print("Priority: BLUE - Bradycardia. Require ultrasound.")
else:
    print("Priority: GREEN - Stable. Please wait in the Lobby.")

print("Triage process completed.")