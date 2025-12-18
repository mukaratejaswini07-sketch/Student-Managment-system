from student import Student

DATA_FILE = "data.txt"

def add_student():
    roll = input("Enter Roll Number: ")
    name = input("Enter Name: ")
    marks = int(input("Enter Marks: "))

    student = Student(roll, name, marks)

    with open(DATA_FILE, "a") as file:
        file.write(student.to_string())

    print("Student added successfully!")


def display_students():
    try:
        with open(DATA_FILE, "r") as file:
            records = file.readlines()

        if not records:
            print("No records found.")
            return

        print("\nRoll | Name | Marks | Grade")
        print("-" * 30)
        for record in records:
            roll, name, marks, grade = record.strip().split(",")
            print(f"{roll} | {name} | {marks} | {grade}")

    except FileNotFoundError:
        print("No data file found.")


def search_student():
    roll_no = input("Enter Roll Number to search: ")

    with open(DATA_FILE, "r") as file:
        for record in file:
            roll, name, marks, grade = record.strip().split(",")
            if roll == roll_no:
                print("\nStudent Found:")
                print(f"Roll: {roll}")
                print(f"Name: {name}")
                print(f"Marks: {marks}")
                print(f"Grade: {grade}")
                return

    print("Student not found.")


def delete_student():
    roll_no = input("Enter Roll Number to delete: ")
    found = False

    with open(DATA_FILE, "r") as file:
        records = file.readlines()

    with open(DATA_FILE, "w") as file:
        for record in records:
            roll = record.split(",")[0]
            if roll != roll_no:
                file.write(record)
            else:
                found = True

    if found:
        print("Student deleted successfully!")
    else:
        print("Student not found.")
