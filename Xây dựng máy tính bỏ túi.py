a = float(input("Nhập số a: "))
b = float(input("Nhập số b: "))
print("Kết quả các phép tính:")
print("Cộng: ", a + b)
print("Trừ: ", a - b)
print("Nhân: ", a * b)
if b == 0:
    print("Chia: không thể chia cho 0")
    print("Chia lấy nguyên: không thể chia cho 0")
    print("Chia lấy dư: không thể chia cho 0")
else:
    print("Chia: ", a / b)
    print("Chia lấy nguyên: ", a // b)
    print("Chia lấy dư: ", a % b) 

print("Lũy thừa: ", a ** b)
    
