students = [
    {
        "student_id": "RA001",
        "name": "Nguyễn Văn A",
        "math_score": 8.5,
        "english_score": 7.0
    },
    {
        "student_id": "RA002",
        "name": "Trần Thị B",
        "math_score": 9.0,
        "english_score": 9.5
    }
]

def find_student_by_id(student_list,new_student_id):   
    for index,item in enumerate(student_list):
        if new_student_id == item["student_id"]:
            return index
    return -1
         
def validate_score(score_input):
    if score_input >= 0 and score_input <= 10 and score_input != "":
        return 1
    else: return 0


def display_students(student_list):
    if len(student_list) == 0:
        print("Danh sách học viên hiện đang trống.")
    else:     
        for index, item in enumerate(student_list,1):
            print(f"{index}. Mã: {item["student_id"]} | Tên: {item["name"]} | Toán: {item["math_score"]} | Anh: {item["english_score"]} ")


def add_student(student_list):
    while True:
        id = input("Mời nhập mã học viên: ")
        if find_student_by_id(students,id) != -1:
             print("Mã sinh viên đã tồn tại!")
             continue
        else: break
    while True:
        name = input("Tên Học viên: ")
        if len(name) == 0:
             print("Tên không được trống nhập lại!")
             continue
        else: break
    while True:
        try:
            math = int(input("Nhập Điểm Toán: "))    
            if validate_score(math): 
                break
            else:
                print("Điểm không hợp lệ, phải là số từ 0 đến 10")
                continue
        except ValueError:
            print("Điểm không hợp lệ, phải là số từ 0 đến 10")
            
    while True:
        try:
            english = int(input("Nhập Điểm Anh: "))    
            if validate_score(english): 
                break
            else:
                print("Điểm không hợp lệ, phải là số từ 0 đến 10")
                continue
        except ValueError:
            print("Điểm không hợp lệ, phải là số từ 0 đến 10")
    students.append({
        "student_id": id,
        "name": name,
        "math_score": math,
        "english_score": english 
    })

def update_score(student_list):
    while True:
        id = input("Mời nhập mã học viên: ")
        index = find_student_by_id(students,id)
        if index != -1:
            while True:
                try:
                    math = int(input("Nhập Điểm Toán: "))    
                    if validate_score(math): 
                        break
                    else:
                        print("Điểm không hợp lệ, phải là số từ 0 đến 10")
                        continue
                except ValueError:
                    print("Điểm không hợp lệ, phải là số từ 0 đến 10")     
            while True:
                try:
                    english = int(input("Nhập Điểm Anh: "))    
                    if validate_score(english): 
                        break
                    else:
                        print("Điểm không hợp lệ, phải là số từ 0 đến 10")
                        continue
                except ValueError:
                    print("Điểm không hợp lệ, phải là số từ 0 đến 10")
            students[index]["math_score"] = math
            students[index]["english_score"] = english
    
        else: 
            print(f"Không tìm thấy học viên mang mã {id}!")
        break

def get_rank(student_list, average_score):
    if average_score >= 8.0:
        print(f"Mã: {student_list["student_id"]} | Tên: {student_list["name"]} | ĐTB: {average_score} | Xếp loại: Giỏi")
    elif average_score >= 6.5:
        print(f"Mã: {student_list["student_id"]} | Tên: {student_list["name"]} | ĐTB: {average_score} | Xếp loại: Khá")
    elif average_score >= 5.0:
        print(f"Mã: {student_list["student_id"]} | Tên: {student_list["name"]} | ĐTB: {average_score} | Xếp loại: Trung bình")
    else:
        print(f"Mã: {student_list["student_id"]} | Tên: {student_list["name"]} | ĐTB: {average_score} | Xếp loại: Yếu")

        
        


while True:
    print("===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI ACADEMY =====")
    print("1. Hiển thị danh sách học viên")
    print("2. Thêm học viên mới")
    print("3. Cập nhật điểm thi theo mã học viên")
    print("4. Đánh giá học lực của toàn bộ học viên")
    print("5. Thoát chương trình")
    while True:
        try:
            choice = int(input("Lựa chọn của bạn: "))
            break
        except ValueError:
            print("Nhập giá trị 1 - 5")
    match choice:
        case 1:
            print("Bạn chọn hiển thị danh sách học viên")
            display_students(students)
        case 2:
            print("Bạn chọn thêm học viên mới")
            add_student(students)
        case 3:
            print("Bạn chọn cập nhật điểm thi theo mã học viên")
            update_score(students)
        case 4:
            average_score = 0
            for item in students:
                average_score = (item["math_score"] + item["english_score"])/2
                get_rank(item, average_score)
        case 5:
            break
        case _:
            print("Nhập giá trị 1 - 5")