# patient_name(int), input:Nhập họ và tên bệnh nhân (VD: Nguyen Van A)
# patient_age(int), input: Nhập tuổi bệnh nhân (VD: 25)
# spo2_level(int), input: Nhập nồng độ oxy SpO2 (%) (VD: 97)
# heart_rate(int), input: Nhập nhịp tim (bpm) (VD: 80)
# has_insurance(bool), input: Có thẻ BHYT không? (yes/no)

# === Pseudocode
# Nhập name, age, spo2, heart_rate, bhyt
# Chuyển age, spo2, heart_rate sang số
# bhyt = yes → True, no → False
# --TRIAGE
# Nếu spo2 < 90 hoặc heart_rate > 120 → RED
# Ngược lại nếu spo2 90-95 hoặc heart_rate 100-120 → YELLOW
# Còn lại → GREEN
# --FEE
# Nếu age < 6 hoặc age >= 80 → 0
# Ngược lại nếu có bhyt → 250k
# Còn lại → 500k
# In kết quả

patient_name = input("Nhập họ và tên bệnh nhân (VD: Nguyen Van A): ").strip()

patient_age = int(input("Nhập tuổi bệnh nhân (VD: 25): ").strip())

spo2_level = int(input("Nhập nồng độ oxy trong máu SpO2 (%) (VD: 97): ").strip())

heart_rate = int(input("Nhập nhịp tim (bpm) (VD: 80): ").strip())

insurance_input = input("Bạn có thẻ BHYT không? (Chỉ gõ 'yes' hoặc 'no'): ").strip().lower()

if insurance_input == "yes": has_insurance = True 
else: has_insurance = False

if spo2_level < 90 or heart_rate > 120:
    triage_level = "BÁO ĐỘNG ĐỎ (CẤP CỨU KHẨN)"
elif (90 <= spo2_level <= 95) or (100 <= heart_rate <= 120):
    triage_level = "BÁO ĐỘNG VÀNG (THEO DÕI SÁT)"
else:
    triage_level = "XANH (KHÁM THƯỜNG)"

BASE_FEE = 500000

if patient_age < 6 or patient_age >= 80:
    fee = 0
elif has_insurance:
    fee = 250000
else:
    fee = BASE_FEE

print("--------------------------------")
print("📄 PHIẾU KHÁM BỆNH ĐIỆN TỬ")
print("--------------------------------")

print(f"Họ và tên: {patient_name}")
print(f"Tuổi: {patient_age}")
print(f"SpO2: {spo2_level}%")
print(f"Nhịp tim: {heart_rate} bpm")
print(f"Phân luồng: {triage_level}")
print(f"Viện phí tạm ứng: {fee} VNĐ")

print("--------------------------------") 
print("🧾 SYSTEM LOG (TYPE CHECK)")
print("--------------------------------")

print(f"patient_name: {type(patient_name)}")
print(f"patient_age: {type(patient_age)}")
print(f"spo2_level: {type(spo2_level)}")
print(f"heart_rate: {type(heart_rate)}")
print(f"has_insurance: {type(has_insurance)}")
print(f"fee: {type(fee)}")