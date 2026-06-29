from file_handler import load_students, save_students

students = load_students()

while True:
    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        student_id = input("Enter Student ID: ")
        name = input("Enter Name: ")
        age = input("Enter Age: ")
        course = input("Enter Course: ")

        student = {
            "student_id": student_id,
            "name": name,
            "age": age,
            "course": course
        }

        students.append(student)
        print("Student Added Successfully!")

    elif choice == "2":
        if len(students) == 0:
            print("No Students Found")
        else:
            print("\n----- Student List -----")
            for student in students:
                print(f"ID     : {student['student_id']}")
                print(f"Name   : {student['name']}")
                print(f"Age    : {student['age']}")
                print(f"Course : {student['course']}")
                print("-" * 30)

    elif choice == "3":
        search_id = input("Enter Student ID to Search: ")

        found = False

        for student in students:
            if student["student_id"] == search_id:
                print("\n----- Student Found -----")
                print(f"ID     : {student['student_id']}")
                print(f"Name   : {student['name']}")
                print(f"Age    : {student['age']}")
                print(f"Course : {student['course']}")
                found = True
                break

        if not found:
            print("Student Not Found!")

    elif choice == "4":
        update_id = input("Enter Student ID to Update: ")

        found = False

        for student in students:
            if student["student_id"] == update_id:
                student["name"] = input("Enter New Name: ")
                student["age"] = input("Enter New Age: ")
                student["course"] = input("Enter New Course: ")

                print("Student Updated Successfully!")
                found = True
                break

        if not found:
            print("Student Not Found!")

    elif choice == "5":
        delete_id = input("Enter Student ID to Delete: ")

        found = False

        for student in students:
            if student["student_id"] == delete_id:
                students.remove(student)
                print("Student Deleted Successfully!")
                found = True
                break

        if not found:
            print("Student Not Found!")

    elif choice == "6":
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")