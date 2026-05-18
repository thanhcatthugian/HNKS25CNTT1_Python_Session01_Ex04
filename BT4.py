patient_id = str(input("Mã bệnh nhân: "))

patient_temp = float(input("Nhiệt độ cơ thể bệnh nhân: "))

heart_rate = int(input("Nhịp tim: "))

print("--- Kết quả chuẩn hóa dữ liệu ---")

print(f"Mã bệnh nhân: {patient_id}")

print(f"Nhiệt độ cơ thể: {patient_temp} độ C")

print(f"=> Kiểu dữ liệu hệ thống ghi nhận: ",type(patient_temp))

print(f"Nhịp tim: {heart_rate} nhịp/phút")

print(f"=> Kiểu dữ liệu hệ thống ghi nhận: ",type(heart_rate))

# input: patient_id(str),patient_temp(float),heart_rate(int)
#  output: mã bệnh nhân, nhiệt độ, kiểu dữ liệu của nhiệt đô, nhịp tim, kiểu dữ liệu nhịp tim
# nên ép kiểu lúc nhập -> dễ dò lỗi hơn 