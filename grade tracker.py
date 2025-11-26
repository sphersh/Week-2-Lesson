# Student Grade Tracker

# Dictionary to store student data
students = {}

def add_student():
    name = input("Enter student name: ")
    if name in students:
        print(f"{name} already exists!")
    else:
        students[name] = {}
        print(f"{name} added successfully!")

def add_grade():
    name = input("Enter student name: ")
    if name not in students:
        print(f"{name} not found!")
        return
    subject = input("Enter subject name: ")
    try:
        grade = float(input("Enter grade: "))
        students[name][subject] = grade
        print(f"Grade added for {name} in {subject}.")
    except ValueError:
        print("Invalid grade. Please enter a number.")

def view_student():
    name = input("Enter student name: ")
    if name not in students:
        print(f"{name} not found!")
        return
    print(f"\nGrades for {name}:")
    total = 0
    count = 0
    for subject, grade in students[name].items():
        print(f"{subject}: {grade}")
        total += grade
        count += 1
    if count > 0:
        print(f"Average grade: {total / count:.2f}")
    else:
        print("No grades recorded yet.")

def view_all_students():
    if not students:
        print("No students added yet!")
        return
    for name in students:
        print(f"\n{name}:")
        if students[name]:
            for subject, grade in students[name].items():
                print(f"  {subject}: {grade}")
            average = sum(students[name].values()) / len(students[name])
            print(f"  Average: {average:.2f}")
        else:
            print("  No grades recorded.")

def menu():
    while True:
        print("\nStudent Grade Tracker")
        print("1. Add Student")
        print("2. Add Grade")
        print("3. View Student")
        print("4. View All Students")
        print("5. Exit")
        choice = input("Enter choice: ")
        
        if choice == "1":
            add_student()
        elif choice == "2":
            add_grade()
        elif choice == "3":
            view_student()
        elif choice == "4":
            view_all_students()
        elif choice == "5":
            print("Exiting program...")
            break
        else:
            print("Invalid choice! Try again.")

# Run the program
menu()
