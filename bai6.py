grade_book = [
    {"id": "SV01", "name": "Nguyễn Văn A", "info": (8.5, 7.0)},
    {"id": "SV02", "name": "Trần Thị B", "info": (6.0, 9.0)}
]


def find_student(book, student_id):
    """
    Tìm vị trí học sinh theo ID
    """
    for index in range(len(book)):
        if book[index]["id"] == student_id:
            return index
    return -1


def input_score(subject):
    """
    Nhập điểm hợp lệ từ 0 đến 10
    """
    while True:
        try:
            score = float(input(f"Nhập điểm {subject}: "))

            if 0 <= score <= 10:
                return score

            print("Điểm phải nằm trong khoảng 0-10!")

        except ValueError:
            print("Vui lòng nhập số hợp lệ!")


def display_grades(book):
    """
    Hiển thị bảng điểm
    """
    if len(book) == 0:
        print("Danh sách học sinh đang trống!")
        return

    print("\n--- BẢNG ĐIỂM HỌC SINH ---")
    print(
        f"{'Mã SV':<8}"
        f"{'Tên Học Sinh':<25}"
        f"{'Điểm Toán':<12}"
        f"{'Điểm Anh':<12}"
        f"{'ĐTB':<10}"
    )

    print("-" * 70)

    for student in book:
        math_score, english_score = student["info"]

        average = (
            math_score + english_score
        ) / 2

        print(
            f"{student['id']:<8}"
            f"{student['name']:<25}"
            f"{math_score:<12}"
            f"{english_score:<12}"
            f"{average:.2f}"
        )

    print("-" * 70)


def add_student(book):
    """
    Thêm học sinh mới
    """

    while True:

        student_id = input(
            "Nhập mã học sinh mới: "
        ).strip().upper()

        if find_student(book, student_id) != -1:
            print(
                f"Lỗi: Mã học sinh "
                f"{student_id} đã tồn tại!"
            )
            continue

        break

    while True:

        name = input(
            "Nhập tên học sinh: "
        ).strip()

        if name == "":
            print(
                "Tên học sinh không được để trống!"
            )
            continue

        break

    math_score = input_score("Toán")
    english_score = input_score("Anh")

    student = {
        "id": student_id,
        "name": name.title(),
        "info": (math_score, english_score)
    }

    book.append(student)

    print(
        f"Thành công: Đã thêm học sinh "
        f"{student_id} vào hệ thống!"
    )


def update_scores(book):
    """
    Cập nhật điểm học sinh
    """

    student_id = input(
        "Nhập mã học sinh cần cập nhật: "
    ).strip().upper()

    index = find_student(book, student_id)

    if index == -1:
        print("Không tìm thấy học sinh!")
        return

    math_score = input_score("Toán mới")
    english_score = input_score("Anh mới")

    # Tạo tuple mới
    book[index]["info"] = (
        math_score,
        english_score
    )

    print(
        f"Thành công: Đã cập nhật điểm "
        f"cho học sinh {student_id}!"
    )


def delete_student(book):
    """
    Xóa học sinh
    """

    student_id = input(
        "Nhập mã học sinh cần xóa: "
    ).strip().upper()

    index = find_student(book, student_id)

    if index == -1:
        print("Không tìm thấy học sinh!")
        return

    del book[index]

    print(
        f"Thành công: Đã xóa hồ sơ "
        f"học sinh {student_id} khỏi hệ thống!"
    )


def display_menu():

    print("\n=== HỆ THỐNG QUẢN LÝ ĐIỂM SỐ ===")
    print("1. Xem bảng điểm học sinh")
    print("2. Thêm hồ sơ học sinh mới")
    print("3. Cập nhật điểm số")
    print("4. Xóa hồ sơ học sinh")
    print("5. Thoát chương trình")
    print("================================")


def main():

    while True:

        display_menu()

        choice = input(
            "Chọn chức năng (1-5): "
        ).strip()

        if choice == "1":
            display_grades(grade_book)

        elif choice == "2":
            add_student(grade_book)

        elif choice == "3":
            update_scores(grade_book)

        elif choice == "4":
            delete_student(grade_book)

        elif choice == "5":
            print(
                "Cảm ơn bạn đã sử dụng hệ thống. "
                "Hẹn gặp lại!"
            )
            break

        else:
            print(
                "Lựa chọn không hợp lệ!"
            )


if __name__ == "__main__":
    main()