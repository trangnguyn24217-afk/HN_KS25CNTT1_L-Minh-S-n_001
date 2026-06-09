list_staff = [
    {
        "id": "NV001",
        "name": "Nguyen Van A",
        "salary": 400000,          # Mức lương cơ bản
        "date_work": 25,           # Số ngày công
        "produce_salary": 1500000, # Số tiền trợ cấp
        "total_salary": 11500000,  # Tổng số lương
        "level": "Khá"
    }
]

def menu():
    print("""
        ==== HỆ THỐNG QUẢN NHÂN VIÊN ====
        1. Hiện thị danh sách nhân viên.
        2. Tiếp nhận nhân viên mới.
        3. Cập nhật thông tin và ngày công.
        4. Xoá nhân viên.
        5. Tìm kiếm nhân viên.
        6. Thống kê lương và nhân sự.
        7. Phân loại thu nhập tự động.
        8. Thoát chương trình.
        =================================
        """)

# Hàm phân loại thu nhập 
def checkLevel(total_salary):
    if total_salary < 9000000:
        return "Thấp"
    elif total_salary >= 9000000 and total_salary < 15000000:
        return "Trung bình"
    elif total_salary >= 15000000 and total_salary < 30000000:
        return "Khá"
    elif total_salary >= 30000000:
        return "Cao"

# Hàm tính tổng lương cho nhân viên
def calculatorSalary(salary, date_work, produce_salary):
    total = (salary * date_work) + produce_salary
    return total

# Hàm hiển thị danh sách nhân viên
def showListStaff(list_staff):
    print("==== DANH SÁCH THÔNG TIN NHÂN VIÊN ====")
    for index, value in enumerate(list_staff):
        print(f"{index + 1} | Mã NV: {list_staff[index]["id"]} | Họ tên: {list_staff[index]["name"]} | Lương ngày: {list_staff[index]["salary"]} VNĐ | Số ngày công: {list_staff[index]["date_work"]} | Phụ cấp: {list_staff[index]["produce_salary"]} VNĐ | Tổng thu nhập: {list_staff[index]["total_salary"]} VNĐ | Phân loại thu nhập: {list_staff[index]["level"]}")
        
# Hàm tiếp nhận nhân viên
def addStaff(list_staff):
    print("--- TIẾP NHẬN NHÂN VIÊN ---")
    id = input("Mời nhập mã định danh cho nhân viên mới bắt đầu bằng kí tự (NV___): ").strip().upper()
    name = input("Mời nhập nhân viên mới: ").strip()
    salary = int(input("Mời nhập mức lương cơ bản của nhân viên: "))
    date_work = int(input("Mời nhập số ngày công: "))
    produce_salary = int(input("Mời nhập số tiền phụ cấp: "))
    result = calculatorSalary(salary, date_work, produce_salary)
    level = checkLevel(result)
    new_staff = {
        "id": id,
        "name": name,
        "salary": salary,
        "date_work": date_work,
        "produce_salary": produce_salary,
        "total_salary": result,
        "level": level
    }
    list_staff.append(new_staff)
    print("Đã tiếp nhân viên viên thành công !")

# Hàm cập nhật thông tin và ngày công
def updateInforStaff(list_staff):
    findId = input("Mời nhập mã định danh của nhân viên cần cập nhật: ").strip().upper()
    found = False
    for i in range(len(list_staff)):
        if findId == list_staff[i]["id"]:
            found = True
            while True:
                print("""
                    ==== HỆ THỐNG CẬP NHẬT THÔNG TIN ====
                    1. Cập nhật lương cơ bản.
                    2. Cập nhật số ngày công.
                    3. Cập nhật tiền phụ cấp.
                    4. Trở lại chương trình
                    """)
                mini_choose = int(input("Mời nhập lựa chọn: "))
                match mini_choose:
                    case 1:
                        new_salary = int(input("Mời nhập mức lương cơ bản mới: "))
                        list_staff[i]["salary"] = new_salary
                        print("Cập nhật mức lương cơ bản thành công !")
                    case 2: 
                        newDate = int(input("Mời nhập số ngày công mới: "))
                        list_staff[i]["date_work"] = newDate
                        print("Cập nhật số ngày công thành công !")
                    case 3: 
                        newProduce = int(input("Mời nhập số tiền phụ cấp mới: "))
                        list_staff[i]["produce_salary"] = newProduce
                        print("Cập nhật số tiền phụ cấp thành công !")
                    case 4: 
                        print("Chương trình cập nhật kết thúc !")
                        break
                    case _:
                        print("Kí tự không hợp lệ. Vui lòng nhập lại !!!")
        if not found:
            print("Không có mã định danh này trong hệ thống !!")
            return

# Hàm xoá nhân viên
def deleteStaff(list_staff):
    findId = input("Mời nhập mã định danh của nhân viên cần xoá: ")
    found = False
    for i in range(len(list_staff)):
        if findId == list_staff[i]["id"]:
            found = True
            while True:
                mini_choose = input("Bạn có chắc muốn xoá nhân viên này không ? (Y/N): ").upper().strip()
                match mini_choose:
                    case "Y":
                        del list_staff[i]["id"]
                    case "N":
                        break
                    case _:
                        print("Kí tự không hợp lệ. Vui lòng nhập lại !")
        if not found:
            print("Không tìm thấy mã định danh của nhân viên trong hệ thống !")
            return
        
# Hàm tìm kiếm nhân viên
def findStaff(list_staff):
    searchStaff = input("Mời nhập tên của nhân viên hoặc mã định danh cần tìm: ").strip()
    found = False
    print("Thông tin của người dùng: ")
    for i in range(len(list_staff)):
        if searchStaff == list_staff[i]["id"].lower() or searchStaff == list_staff[i]["name"]:
            found = True
            print(f"Mã NV: {list_staff[i]["id"]} | Họ tên: {list_staff[i]["name"]} | Lương: {list_staff[i]["salary"]} | Số ngày công: {list_staff[i]["date_work"]} | Phụ cấp: {list_staff[i]["produce_salary"]} | Tổng số tiền lương: {list_staff[i]["total_salary"]} | Phân loại thu nhập: {list_staff[i]["level"]}.")
        if not found:
            print("Không có mã định danh này trong hệ thống !")
            return

def level_Staff(list_staff):
    count_high = 0
    count_medium = 0
    count_lower = 0
    count_lowest = 0
    for i in range(len(list_staff)):
        if list_staff[i]["level"] == "Cao":
            count_high += 1
        elif list_staff[i]["level"] == "Khá":
            count_medium += 1
        elif list_staff[i]["level"] == "Trung bình":
            count_lower += 1
        elif list_staff[i]["level"] == "Thấp":
            count_lowest += 1
    print(f"Bảng xếp hạng có: Cao - {count_high} , Khá - {count_medium}, Trung bình - {count_lower}, Thấp - {count_lowest}")
    
while True:
    menu()
    choose = int(input("Mời nhập lựa chọn: "))
    match choose:
        case 1: # Hiện thị danh sách nhân viên
            showListStaff(list_staff)
        case 2: # Tiếp nhân nhân viên 
            addStaff(list_staff)
        case 3: # Cập nhật thông tin và ngày công
            updateInforStaff(list_staff)
        case 4: # Xoá nhân viên 
            deleteStaff(list_staff)
        case 5:
            findStaff(list_staff)
        case 6: 
            level_Staff(list_staff)
        case 8:
            print("Chương trình kết thúc !!!")
            break
        case _:
            print("Kí tự không hợp lệ. Vui lòng nhập lại !!!!")
        