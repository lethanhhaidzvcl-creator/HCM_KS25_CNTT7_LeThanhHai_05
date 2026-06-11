def menu():
    print("="*60)
    print("===Danh sách lựa chọn===")
    print("1. Hiển thị danh sách công việc")
    print("2. Thêm mới công việc")
    print("3. Cập nhật tiến độ thực tế")
    print("4. Xóa công việc khỏi dự án")
    print("5. Tìm kiếm công việc")
    print("6. Thống kê trạng thái tiến độ")
    print("7. Phân loại tiến độ tự động")
    print("8. Thoát chương trình")
    
def get_validate_input(prompt, input_type: str = "str"):
    while True:
        user_input = input(prompt)
        if not user_input:
            print("Danh sách hiện đang trống! Nhập lại!")
            continue
        
        if input_type == "int":
            try:
                value = int(user_input)
                if value <0:
                    print("Dữ liệu nhập vào không được nhỏ hơn 0! Nhập lại!")
                    continue
                return value
                
            except ValueError:
                print("Lựa chọn của bạn không hợp lệ! Nhập lại!")
                continue
        return user_input
    
def display_list(employees):
    if not employees:
        print("Danh sách hiện đang trống")
        return
    print(f"{"Mã TS":<5} | {"Tên công việc":<25} | {"Nhân viên":<15} | {"Ngày dự kiến":<15} | {"Ngày thực tế":<15}")
    
    for employee in employees:
        print(f"{employee.get('id'):<5} | {employee.get('job_name'):<25} | {employee.get('name'):<15} | {employee.get('expected_date'):<15} | {employee.get('completion_date'):<15}")
    
def add_employee(employees):
    while True:
        id_player = get_validate_input("Nhập vào id muốn thêm: ")
        for employee in employees:
            if id_player.upper() == employee.get("id").upper():
                print("ID đã bị trùng! Nhập lại!")
                break
            
        else:
            add_job_name = get_validate_input("Nhập vào tên công việc: ")
            add_name = get_validate_input("Nhập vào tên mới: ")
            add_expected_date = get_validate_input("Nhập vào ngày dự kiến: ", "int")
            add_completion_date = get_validate_input("Nhập ngày hoàn thành: ", "int")
            
            new_employee = {
                "id": id_player,
                "job_name": add_job_name,
                "name": add_name,
                "expected_date": add_expected_date,
                "completetion": add_completion_date
            }
            employees.append(new_employee)
            print("Thêm nhân viên thành công!")
            break
    
    
def update_list(employees):
    if not employees:
        print("Danh sách hiện đang trống")
        return
    id_update = get_validate_input("Nhập id cần cập nhật: ")
    for employee in employees:
        if id_update.upper() == employee.get("id").upper():
            print("Đã tìm nhân viên cần cập nhật!")
            name_update = get_validate_input("Nhập tên cần mới: ")
            expected_date_update = get_validate_input("Nhập ngày dự kiến mới: ", "int")
            completion_date_update = get_validate_input("Nhập ngày hoàn thành mới: ", "int")
            employee.update({
                "name": name_update,
                "expected_date": expected_date_update,
                "completion_date": completion_date_update
            })
            print("Đã cập nhật nhân viên thành công!")
            break
        
def remove_employee(employees):
    if not employees:
        print("Danh sách hiện đang trống")
        return
    id_remove = get_validate_input("Nhập id cần xóa: ")
    for employee in employees:
        if id_remove.upper() == employee.get("id").upper():
            print("Đã tìm thấy nhân viên muốn xóa!")
            employees.remove(employee)
            print("Đã xóa nhân viên thành công!")
            break
        
def search_employee(employees):
    if not employees:
        print("Danh sách hiện đang trống")
        return
    employee_search = get_validate_input("Nhập id hoặc tên cần tìm: ")
    find_employee = []
    for employee in employees:
        if employee_search.upper() == employee.get("id").upper() or employee_search.upper() in employee.get("name").upper():
            find_employee.append(employee)
        if not find_employee:
            print("Không tìm thấy nhân viên")
            break
        else:
            display_list(find_employee)
    
    
def main():
    employees = [
        {"id": "TS001", "job_name": "Thiet ke giao dien App", "name": "Nguyen Văn A", "expected_date": 10, "completion_date": 14}
    ]
    while True:
        menu()
        choice = input("Nhập lựa chọn của bạn (1-8): ")
        match choice:
            case "1":
                display_list(employees)
            case "2":
                add_employee(employees)
            case "3":
                update_list(employees)
            case "4":
                remove_employee(employees)
            case "5":
                search_employee(employees)
            case "6":
                pass
            case "7":
                pass
            case "8":
                print("Bạn đã thoát khỏi chương trình thành công!")
                break
            case _:
                print("Lựa chọn của bạn không hợp lệ!")
main()