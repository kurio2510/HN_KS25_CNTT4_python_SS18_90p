student_list = [
    {"id": "SV001", "name": "Nguyễn Văn A", "info": (8.5, 7.0, 9.0), "performance": "Giỏi"}
]

def tinh_avg(info):
    diem_toan, diem_ly, diem_hoa = info
    return (diem_toan + diem_ly + diem_hoa) / 3

def xep_hl(avg):
    if avg < 5:
        return "Yếu"
    elif avg < 7:
        return "Trung bình"
    elif avg < 8:
        return "Khá"
    elif avg < 10:
        return "Giỏi"
    
def hien_thi(info):
    if student_list == []:
        print("Danh sách rỗng!")
        return
    print("\n--------------------------------- BẢNG ĐIỂM HỌC SINH ---------------------------------")
    print("Mã SV | Tên Học Sinh         | Điểm Toán | Điểm Lý | Điểm Hóa | ĐTB | Xếp loại học lực")
    print("-" * 86)

    for student in info:
        avg = tinh_avg(student["info"])

        print(
            f"{student['id']:<6}| "
            f"{student['name']:<21}| "
            f"{student['info'][0]:<10}| "
            f"{student['info'][1]:<8}| "
            f"{student['info'][2]:<9}| "
            f"{avg:<2.2f}| "
            f"{student['performance']}"
        )
    print("-" * 86)
    
def add_student(grade):
    student_id = input("Nhập mã học sinh mới: ")
    found = False
    for student in grade:
        if student["id"] == student_id:
            print("Mã sinh viên đã tồn tại!")
            found = True
    
    if found == False:
        name = input("Nhập tên học sinh: ")
        diem_toan = float(input("Nhập điểm Toán: "))
        diem_ly = float(input("Nhập điểm Lý: "))
        diem_hoa = float(input("Nhập điểm Hóa: "))

        info = (diem_toan, diem_ly, diem_hoa)
        avg = tinh_avg(info)
        performance = xep_hl(avg)
        new_student = {
            "id": student_id,
            "name": name,
            "info": info,
            "ĐTB": avg,
            "performance": performance
        }
        grade.append(new_student)
        print(f"Thành công: Đã thêm học sinh {student_id} vào hệ thống!")
        return

def update_student(info):
    student_id = input("Nhập mã học sinh cần cập nhật: ")
    found = False
    for student in info:
        if student["id"] == student_id:
            print("Mã sinh viên đã tồn tại!")
            found = True
    if found == False:
        diem_toan = float(input("Nhập điểm toán mới: "))
        diem_ly = float(input("Nhập điểm lý mới: "))
        diem_hoa = float(input("Nhập điểm hóa mới: "))

        info = (diem_toan, diem_ly, diem_hoa)
        avg = tinh_avg(info)
        performance = xep_hl(avg)

        student["info"] = (diem_toan, diem_ly, diem_hoa)
        student["ĐTB"] = avg
        student["performance"] = performance
        print(f"Thành công: Đã cập nhật điểm cho học sinh {student_id}!")
        return

def delete_student(info):
    student_id = input("Nhập mã học sinh để xóa: ")
    found = False
    for student in info:
        if student["id"] == student_id:
            print("Mã sinh viên đã tồn tại!")
            found = True
        elif found == False:
            choice = input("Nhập 'y' hoặc 'n' để xác nhận xóa hay không: ").strip().lower()
            if choice == "y":
                info.remove(student)
                print(f"Thành công: Đã xóa hồ sơ học sinh {student_id} khỏi hệ thống!")
                return
            elif choice == "n":
                print("Xóa đã được hủy đang chuyển về menu!!")
                return
def search_student(info):
    student_find = input("Nhập mã hoặc tên học sinh: ").lower()
    found = False
    for student in info:
        if (student["id"].lower() == student_find or student_find in student["name"].lower()):
            avg = tinh_avg(student["info"])
            print(
                f"{student['id']:<6}| "
                f"{student['name']:<21}| "
                f"{student['info'][0]:<10}| "
                f"{student['info'][1]:<8}| "
                f"{student['info'][2]:<9}| "
                f"{avg:<2.2f}| "
                f"{student['performance']}"
            )
            found = True
    if not found:
        print("Không tìm thấy học sinh!")

def menu():
    while True:
        print("""
================================
1. Hiển thị danh sách sinh viên
2. Tiếp nhận sinh viên
3. Cập nhật kết quả học tập
4. Xoá sinh viên
5. Tìm kiếm sinh viên
6. Thống kê điểm TB
7. Phân loại học lực
8. Thoát
================================""")
        choice = int(input("Vui lòng lựa chọn chức năng: "))

        match choice:
            case 1:
                hien_thi(student_list)
            case 2:
                add_student(student_list)
            case 3:
                update_student(student_list)
            case 4:
                delete_student(student_list)
            case 5:
                search_student(student_list)
            # case 6:
            # case 7:
            case 8:
                print("Xin hẹn gặp lại bạn!!")
                return
            case _:
                print("Lựa chọn không hợp lệ")

menu()
