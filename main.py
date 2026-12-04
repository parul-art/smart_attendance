import csv

file = "attendance.csv"

# Create CSV file only if it does not exist
try:
    with open(file, "r") as f:
        pass

except FileNotFoundError:
    with open(file, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Roll No", "Name", "Date", "Status"])


# Mark Attendance
def mark_attendance():

    roll = input("Enter Roll Number: ")
    name = input("Enter Student Name: ").title()
    date = input("Enter Date (DD-MM-YYYY): ")
    status = input("Enter Present or Absent: ").title()

    if status not in ["Present", "Absent"]:
        print("Invalid Status!")
        return

    with open(file, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([roll, name, date, status])

    print("Attendance saved successfully!")


# View Students
def view_students():

    print("\n------ STUDENT LIST ------")

    students = {}

    with open(file, "r") as f:
        reader = csv.reader(f)
        next(reader)

        for row in reader:
            students[row[0]] = row[1]

    for roll, name in students.items():
        print(roll, "-", name)


# Attendance Report
def attendance_report():

    roll = input("Enter Roll Number: ")

    total = 0
    present = 0
    absent = 0
    name = ""

    with open(file, "r") as f:
        reader = csv.reader(f)
        next(reader)

        for row in reader:

            if row[0] == roll:
                name = row[1]
                total += 1

                if row[3] == "Present":
                    present += 1
                else:
                    absent += 1

    if total == 0:
        print("No record found!")
        return

    percentage = (present / total) * 100

    print("\n------ ATTENDANCE REPORT ------")
    print("Name:", name)
    print("Roll Number:", roll)
    print("Total Classes:", total)
    print("Present:", present)
    print("Absent:", absent)
    print(f"Attendance: {percentage:.2f}%")

    if percentage >= 75:
        print("Status: GOOD")
    else:
        print("Status: LOW ATTENDANCE")


# Main Menu
while True:

    print("\n==============================")
    print("   SMART ATTENDANCE TRACKER")
    print("==============================")

    print("1. Mark Attendance")
    print("2. View Students")
    print("3. Attendance Report")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        mark_attendance()

    elif choice == "2":
        view_students()

    elif choice == "3":
        attendance_report()

    elif choice == "4":
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")
        