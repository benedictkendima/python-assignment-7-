"""
Attendance Register

Task:
- Track attendance of students.
- Use a dictionary { "student_id": {"name": str, "present_days": list, "absent_days": list} }
- Functions to mark attendance, check history, and get reports.
- Use your head/logic to mark multiple students at once.
- Use **kwargs for flexible reporting (e.g., only_present=True).

// NOT FOR THIS ASSIGNMENT
Future OOP Extension:
- Student class with mark_present() and mark_absent().
- AttendanceRegister class that manages records.
"""

import datetime

attendance = {}

def register_student():
    """Register a student in the system using input."""
    student_id = input("Enter Student Id: ")
    name = input("Naame of student: ")
    if student_id not in attendance:
        attendance[student_id] = {"name": name, "present_days": [], "absent_days": []}
        print(f"{name} registered successfully, Id is {student_id}")
    else:
        print(f"Student with Id {student_id} exists.")

def mark_present():
    """Mark multiple students as present for today."""
    student_ids = input("Enter Student Id: ")
    for student_id in student_ids:
        student_id = student_id.strip()
        if student_id in attendance:
            if today not in attendance[student_id]["present_days"]:
                attendance[student_id]["present_days"].append(today)
            print(f"{attendance[student_id]['name']} marked present on {today}.")
        else:
            print(f"Student ID {student_id} not found.")

def mark_absent():
    """Mark multiple students as absent for today."""
    student_ids = input("Enter Student IDs to mark present (separated by commas): ").split(",")
    today = str(datetime.date.today())
    for student_id in student_ids:
        if student_id in attendance:
            if today not in attendance[student_id]["absent_days"]:
                attendance[student_id]["absent_days"].append(today)
            if today in attendance[student_id]["present_days"]:
                attendance[student_id]["present_days"].remove(today)
        else:
            print(f"Student {student_id} not found.")

def get_report(**kwargs):
    """Generate attendance report with optional filters."""
    report = {}
    only_present = kwargs.get("only_present", False)
    only_absent = kwargs.get("only_absent", False)
    for student_id, record in attendance.items():
        name = record["name"]
        if only_present:
            print(f"{name} → Present Days: {record['present_days']}")
        elif only_absent:
            print(f"{name} → Absent Days: {record['absent_days']}")
        else:
            print(f"{name} → Present: {record['present_days']}, Absent: {record['absent_days']}")
   
    return report
    
while True:
    print("1 ==== Register Student")
    print("2 ==== Mark Present")
    print("3 ==== Mark Absent")
    print("4 ==== Get Report")
    print("5 ==== Exit")

    choice = input("Choose an option: ")
    if choice == "1":
        register_student()
    elif choice == "2":
        mark_present()
    elif choice == "3":
        mark_absent()
    elif choice == "4":
        get_report()
    elif choice == "5":
        print("Good Bye")
        break
    else:
        print("Invalid choice.")

        


