import pandas as pd

# Create empty attendance table
df = pd.DataFrame(columns=["Date", "RollNo", "Name", "Status"])

while True:

    print("\n===== STUDENT ATTENDANCE TRACKER =====")
    print("1. Mark Attendance")
    print("2. View All Records")
    print("3. View Attendance by Date")
    print("4. Show Attendance Percentage")
    print("5. Exit")

    choice = input("Enter your choice: ")

    # 1. Mark Attendance
    if choice == "1":

        date = input("Enter date (DD-MM-YYYY): ")
        rollno = input("Enter Roll No: ")
        name = input("Enter Student Name: ")
        status = input("Enter Attendance (Present/Absent): ")

        new_record = {
            "Date": date,
            "RollNo": rollno,
            "Name": name,
            "Status": status
        }

        df = pd.concat(
            [df, pd.DataFrame([new_record])],
            ignore_index=True
        )

        print("Attendance marked successfully!")

    # 2. View all records
    elif choice == "2":

        print("\n===== ALL ATTENDANCE RECORDS =====")
        print(df.to_string(index=False))

    # 3. View attendance by date
    elif choice == "3":

        date = input("Enter date (DD-MM-YYYY): ")

        result = df[df["Date"] == date]

        if len(result) > 0:
            print("\n===== ATTENDANCE ON", date, "=====")
            print(result.to_string(index=False))
        else:
            print("No records found for this date.")

    # 4. Attendance percentage
    elif choice == "4":

        if len(df) == 0:
            print("No attendance records available.")

        else:
            students = df["Name"].unique()

            print("\n===== ATTENDANCE PERCENTAGE =====")

            for student in students:

                student_data = df[df["Name"] == student]

                total = len(student_data)

                present = len(
                    student_data[
                        student_data["Status"].str.lower() == "present"
                    ]
                )

                percentage = (present / total) * 100

                print(student, ":", round(percentage, 2), "%")

    # 5. Exit
    elif choice == "5":

        print("Thank you for using Attendance Tracker!")
        break

    else:

        print("Invalid choice! Please try again.")
