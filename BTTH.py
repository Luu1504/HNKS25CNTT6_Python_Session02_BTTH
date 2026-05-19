name = input("Nhập tên bệnh nhân: ")
birth_year = int(input("Nhập năm sinh: "))
number_of_sick_days = int(input("Nhập số ngày bị bệnh: "))
body_temperature = float(input("Nhập nhiệt độ cơ thể (°C): "))
examination_cost = float(input("Nhập chi phí khám: "))

if name.strip() == "":
    print("Tên không hợp lệ")
elif birth_year < 1900 or birth_year > 2026:
    print("Năm sinh không hợp lệ")
elif number_of_sick_days < 0:
    print("Số ngày bị bệnh không hợp lệ")
elif body_temperature < 30 or body_temperature > 45:
    print("Nhiệt độ cơ thể không hợp lệ")
elif examination_cost <= 0:
    print("Phí khám bệnh không hợp lệ")
else:

    age = 2026 - birth_year
    surcharge = examination_cost * 0.1
    total = examination_cost + surcharge

    if body_temperature > 38 and number_of_sick_days > 3:
        classify = "Nguy Hiểm"
    elif body_temperature > 38:
        classify = "Sốt cao"
    elif body_temperature > 37.5:
        classify = "Sốt nhẹ"
    else:
        classify = "Bình thường"

    if classify == "Nguy Hiểm":
        if age > 60:
            prioritize = "Cấp cứu"
        else:
            prioritize = "Ưu tiên cao"
    else:
        prioritize = "Bình thường"

    cost = "Cao" if total > 500000 else "Thấp"

    print("\n----- KẾT QUẢ -----")
    print(f"Tên: {name}")
    print(f"Nhiệt độ: {body_temperature}")
    print(f"Số ngày bệnh: {number_of_sick_days}")
    print()
    print(f"Tình trạng: {classify}")
    print(f"Mức độ ưu tiên: {prioritize}")
    print()
    print(f"Tổng chi phí: {total} VNĐ")
    print(f"Mức chi phí: {cost}")