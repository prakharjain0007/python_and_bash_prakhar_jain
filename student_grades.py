students = {}  # key: student name, value: grade

while True:
    print("\n1. Add student  2. Update grade  3. Show all  4. Exit")
    choice = input("Choose an option: ")

    if choice == "1":
        name = input("Student name: ").strip()
        if name in students:
            print("Student already exists. Use option 2.")
        else:
            students[name] = input("Grade: ").strip()
            print("Added", name)
    elif choice == "2":
        name = input("Student name: ").strip()
        if name in students:
            students[name] = input("New grade: ").strip()
            print("Updated", name)
        else:
            print("Student not found.")
    elif choice == "3":
        if students:
            for name, grade in students.items():
                print(name, ":", grade)
        else:
            print("No students yet.")
    elif choice == "4":
        break
    else:
        print("Invalid choice.")
