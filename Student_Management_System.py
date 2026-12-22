
# ==========================================================
#          NEURO BYTE STUDENT MANAGEMENT SYSTEM
#                       VERSION 1.0
# ==========================================================


# ================= SHARED STUDENT DATABASE =================

students = [
    {
        "name": "Abebe Kebede",
        "id": 101,
        "age": 20,
        "gpa": 3.5,
        "scores": {
            "python": 85,
            "mathematics": 90,
            "database": 80
        }
    },
    {
        "name": "Sara Ahmed",
        "id": 102,
        "age": 21,
        "gpa": 3.8,
        "scores": {
            "python": 95,
            "mathematics": 88,
            "database": 92
        }
    }
]

administrator = {
    "name": "admin1",
    "a_id": 1
}
# ======================= MAIN MENU ==========================

while True:

    print("\n===================================")
    print("       NEURO BYTE SMS")
    print("===================================")

    print("1. Student")
    print("2. Administrator")
    print("3. Exit")

    choice = input("Enter your choice: ").strip()

    # ================= STUDENT PORTAL =======================

    if choice == "1":

        while True:

            print("\n========== STUDENT PORTAL ==========")
            print("1. View My Profile")
            print("2. View My Enrolled Courses")
            print("3. View My Scores")
            print("4. View My GPA")
            print("5. View My Academic Result")
            print("6. Back to Main Menu")

            student_choice = input("Enter your choice: ").strip()

            if student_choice in ["1", "2", "3", "4", "5"]:

                student_id_input = input("Enter Your Student ID: ").strip()

                if not student_id_input.isdigit():
                    print("Invalid Student ID.")
                    continue

                student_id = int(student_id_input)

                found = False

                for student in students:

                    if student["id"] == student_id:

                        found = True

                        if student_choice == "1":

                            print("\n========== MY PROFILE ==========")
                            print("Name:", student["name"])
                            print("ID:", student["id"])
                            print("Age:", student["age"])

                        elif student_choice == "2":

                            print("\n========== MY COURSES ==========")

                            for course in student["scores"]:
                                print(course)

                        elif student_choice == "3":

                            print("\n========== MY SCORES ==========")

                            for course in student["scores"]:
                                print(course, ":", student["scores"][course])

                        elif student_choice == "4":

                            print("Your GPA:", student["gpa"])

                        elif student_choice == "5":

                            total = 0
                            number_of_courses = 0

                            for course in student["scores"]:
                                total = total + student["scores"][course]
                                number_of_courses = number_of_courses + 1

                            if number_of_courses > 0:

                                average = total / number_of_courses

                                print("\nYour Average:", average)

                                if average >= 90:
                                    grade = "A"
                                elif average >= 80:
                                    grade = "B"
                                elif average >= 70:
                                    grade = "C"
                                elif average >= 60:
                                    grade = "D"
                                else:
                                    grade = "F"

                                print("Your Grade:", grade)

                                if average >= 60:
                                    print("Status: PASS")
                                else:
                                    print("Status: FAIL")

                            else:
                                print("No course marks available.")

                        break

                if found == False:
                    print("Student Not Found.")

            elif student_choice == "6":
                break

            else:
                print("Invalid Choice. Please Try Again.")


    # ================= ADMINISTRATOR PORTAL =================

    elif choice == "2":

        while True:

            print("\n========== ADMINISTRATOR LOGIN ==========")
            print("1. Login With Admin Name")
            print("2. Login With Admin ID")
            print("3. Back to Main Menu")

            login_choice = input("Enter your choice: ").strip()

            logged_in = False

            if login_choice == "1":

                admin_name = input("Enter Admin Name: ").strip()

                if admin_name == administrator["name"]:
                    logged_in = True
                else:
                    print("Administrator Not Found.")

            elif login_choice == "2":

                admin_id = input("Enter Admin ID: ").strip()

                if admin_id == str(administrator["a_id"]):
                    logged_in = True
                else:
                    print("Administrator Not Found.")

            elif login_choice == "3":
                break

            else:
                print("Invalid Choice.")
                continue

            if logged_in == True:

                print("Login Successful!")

                while True:

                    print("\n========== ADMIN PORTAL ==========")
                    print("1. Register Student")
                    print("2. Display All Students")
                    print("3. Search Student")
                    print("4. Update Student")
                    print("5. Delete Student")
                    print("6. Student Ranking")
                    print("7. Class Reports")
                    print("8. Exit Admin Portal")

                    admin_choice = input("Enter your choice: ").strip()


                    # ============== REGISTER STUDENT =============

                    if admin_choice == "1":

                        print("\n========== REGISTER STUDENT ==========")

                        student_id_input = input("Enter Student ID: ").strip()

                        if not student_id_input.isdigit():
                            print("Student ID Must Be a Number.")
                            continue

                        new_id = int(student_id_input)

                        if new_id <= 0:
                            print("Student ID Must Be Positive.")
                            continue

                        duplicate = False

                        for student in students:

                            if student["id"] == new_id:
                                duplicate = True
                                break

                        if duplicate == True:
                            print("Student ID Already Exists.")
                            continue

                        new_name = input("Enter Student Name: ").strip()

                        if new_name == "":
                            print("Name Cannot Be Empty.")
                            continue

                        age_input = input("Enter Student Age: ").strip()

                        if not age_input.isdigit():
                            print("Age Must Be a Number.")
                            continue

                        new_age = int(age_input)

                        if new_age <= 0:
                            print("Age Must Be Positive.")
                            continue

                        print("\nEnter Course Names or Codes.")
                        print("Example: python, mathematics, database")
                        print("Or: cs01, cs02, cs03")

                        course_input = input("Enter Courses: ").strip()

                        course_list = course_input.split(",")

                        new_scores = {}

                        for course in course_list:

                            course = course.strip()

                            if course == "":
                                continue

                            duplicate_course = False

                            for existing_course in new_scores:

                                if existing_course.lower() == course.lower():
                                    duplicate_course = True
                                    break

                            if duplicate_course == True:
                                print("Duplicate Course:", course)
                                continue

                            while True:

                                mark_input = input(
                                    "Enter mark for " + course + ": "
                                ).strip()

                                if mark_input.isdigit():

                                    mark = int(mark_input)

                                    if mark >= 0 and mark <= 100:
                                        new_scores[course] = mark
                                        break

                                print("Enter a whole-number mark from 0 to 100.")

                        if len(new_scores) == 0:
                            print("At least one valid course is required.")
                            continue

                        while True:

                            gpa_input = input("Enter Student GPA: ").strip()

                            valid_gpa = True

                            for character in gpa_input:

                                if character not in "0123456789.":
                                    valid_gpa = False
                                    break

                            if valid_gpa and gpa_input.count(".") <= 1 and gpa_input != "":

                                new_gpa = float(gpa_input)

                                if new_gpa >= 0 and new_gpa <= 4:
                                    break

                            print("Enter a valid GPA between 0 and 4.")

                        new_student = {
                            "name": new_name,
                            "id": new_id,
                            "age": new_age,
                            "gpa": new_gpa,
                            "scores": new_scores
                        }

                        students.append(new_student)

                        print("Student Registered Successfully!")


                    # ============== DISPLAY STUDENTS ==============

                    elif admin_choice == "2":

                        print("\n========== ALL STUDENTS ==========")

                        if len(students) == 0:
                            print("No Students Available.")

                        else:

                            for student in students:

                                print("\nStudent ID:", student["id"])
                                print("Name:", student["name"])
                                print("Age:", student["age"])
                                print("GPA:", student["gpa"])

                                print("Courses and Marks:")

                                for course in student["scores"]:
                                    print(course, ":", student["scores"][course])


                    # ============== SEARCH STUDENT ================

                    elif admin_choice == "3":

                        while True:

                            search_input = input("Enter Student ID: ").strip()

                            if not search_input.isdigit():
                                print("Invalid Student ID.")
                                continue

                            search_id = int(search_input)

                            found = False

                            for student in students:

                                if student["id"] == search_id:

                                    print("\nStudent Found!")
                                    print("Name:", student["name"])
                                    print("ID:", student["id"])
                                    print("Age:", student["age"])
                                    print("GPA:", student["gpa"])

                                    print("Courses:")

                                    for course in student["scores"]:
                                        print(course, ":", student["scores"][course])

                                    found = True
                                    break

                            if found == False:
                                print("Student Not Found.")

                            again = input(
                                "Search Another Student? (yes/no): "
                            ).strip().lower()

                            if again != "yes":
                                break


                    # ============== UPDATE STUDENT =================

                    elif admin_choice == "4":

                        while True:

                            update_input = input(
                                "Enter Student ID to Update: "
                            ).strip()

                            if not update_input.isdigit():
                                print("Invalid Student ID.")
                                continue

                            search_id = int(update_input)

                            found = False

                            for student in students:

                                if student["id"] == search_id:

                                    found = True

                                    print("\nStudent Found:", student["name"])

                                    print("\n1. Update Name")
                                    print("2. Update Age")
                                    print("3. Update Student ID")
                                    print("4. Update GPA")
                                    print("5. Update Course Mark")
                                    print("6. Back")

                                    update_choice = input(
                                        "Choose Your Option: "
                                    ).strip()

                                    if update_choice == "1":

                                        new_name = input("Enter New Name: ").strip()

                                        if new_name != "":
                                            student["name"] = new_name
                                            print("Name Updated Successfully.")
                                        else:
                                            print("Name Cannot Be Empty.")

                                    elif update_choice == "2":

                                        new_age_input = input("Enter New Age: ").strip()

                                        if new_age_input.isdigit():

                                            new_age = int(new_age_input)

                                            if new_age > 0:
                                                student["age"] = new_age
                                                print("Age Updated Successfully.")
                                            else:
                                                print("Age Must Be Positive.")

                                        else:
                                            print("Invalid Age.")

                                    elif update_choice == "3":

                                        new_id_input = input("Enter New ID: ").strip()

                                        if not new_id_input.isdigit():
                                            print("Invalid ID.")
                                        else:

                                            new_id = int(new_id_input)

                                            duplicate = False

                                            for other_student in students:

                                                if other_student["id"] == new_id:
                                                    duplicate = True
                                                    break

                                            if new_id <= 0:
                                                print("ID Must Be Positive.")

                                            elif new_id == search_id:
                                                print("This Is Already the Student ID.")

                                            elif duplicate == True:
                                                print("This ID Already Exists.")

                                            else:
                                                student["id"] = new_id
                                                print("Student ID Updated Successfully.")

                                    elif update_choice == "4":

                                        while True:

                                            new_gpa_input = input("Enter New GPA: ").strip()

                                            valid_gpa = True

                                            for character in new_gpa_input:

                                                if character not in "0123456789.":
                                                    valid_gpa = False
                                                    break

                                            if valid_gpa and new_gpa_input.count(".") <= 1 and new_gpa_input != "":

                                                new_gpa = float(new_gpa_input)

                                                if new_gpa >= 0 and new_gpa <= 4:
                                                    student["gpa"] = new_gpa
                                                    print("GPA Updated Successfully.")
                                                    break

                                            print("Enter a valid GPA from 0 to 4.")

                                    elif update_choice == "5":

                                        course_name = input("Enter Course Name: ").strip()

                                        if course_name in student["scores"]:

                                            new_mark_input = input("Enter New Mark: ").strip()

                                            if new_mark_input.isdigit():

                                                new_mark = int(new_mark_input)

                                                if new_mark >= 0 and new_mark <= 100:
                                                    student["scores"][course_name] = new_mark
                                                    print("Course Mark Updated.")
                                                else:
                                                    print("Mark Must Be Between 0 and 100.")

                                            else:
                                                print("Invalid Mark.")

                                        else:
                                            print("Course Not Found.")

                                    elif update_choice == "6":
                                        print("Update Cancelled.")

                                    else:
                                        print("Invalid Option.")

                                    break

                            if found == False:
                                print("Student Not Found.")

                            again = input(
                                "Update Another Student? (yes/no): "
                            ).strip().lower()

                            if again != "yes":
                                break


                    # ============== DELETE STUDENT =================

                    elif admin_choice == "5":

                        while True:

                            delete_input = input(
                                "Enter Student ID to Delete: "
                            ).strip()

                            if not delete_input.isdigit():
                                print("Invalid Student ID.")
                                continue

                            search_id = int(delete_input)

                            found_index = -1

                            for i in range(len(students)):

                                if students[i]["id"] == search_id:
                                    found_index = i
                                    break

                            if found_index != -1:

                                print("Student:", students[found_index]["name"])

                                confirmation = input(
                                    "Confirm Deletion? (yes/no): "
                                ).strip().lower()

                                if confirmation == "yes":

                                    del students[found_index]

                                    print("Student Deleted Successfully.")

                                else:
                                    print("Deletion Cancelled.")

                            else:
                                print("Student Not Found.")

                            again = input(
                                "Delete Another Student? (yes/no): "
                            ).strip().lower()

                            if again != "yes":
                                break


                    # ============== STUDENT RANKING ================

                    elif admin_choice == "6":

                        if len(students) == 0:

                            print("No Students Available.")

                        else:

                            ranking = []

                            for student in students:

                                total = 0
                                number_of_courses = 0

                                for course in student["scores"]:

                                    total = total + student["scores"][course]
                                    number_of_courses = number_of_courses + 1

                                if number_of_courses > 0:
                                    average = total / number_of_courses
                                else:
                                    average = 0

                                ranking.append([
                                    student["id"],
                                    student["name"],
                                    average
                                ])

                            n = len(ranking)

                            for i in range(n):

                                for j in range(i + 1, n):

                                    if ranking[i][2] < ranking[j][2]:

                                        temporary_student = ranking[i]

                                        ranking[i] = ranking[j]

                                        ranking[j] = temporary_student

                            print("\n========== STUDENT RANKING ==========")

                            rank = 1

                            for student in ranking:

                                print("\nRank:", rank)
                                print("Student ID:", student[0])
                                print("Student Name:", student[1])
                                print("Average:", student[2])

                                rank = rank + 1


                    # ============== CLASS REPORT ==================

                    elif admin_choice == "7":

                        if len(students) == 0:

                            print("No Students Available.")

                        else:

                            total_students = 0
                            total_average = 0

                            highest_average = -1
                            lowest_average = 101

                            highest_student = ""
                            lowest_student = ""

                            passed = 0
                            failed = 0

                            a_count = 0
                            b_count = 0
                            c_count = 0
                            d_count = 0
                            f_count = 0

                            for student in students:

                                total = 0
                                number_of_courses = 0

                                for course in student["scores"]:

                                    total = total + student["scores"][course]
                                    number_of_courses = number_of_courses + 1

                                if number_of_courses > 0:

                                    average = total / number_of_courses

                                else:

                                    average = 0

                                total_students = total_students + 1
                                total_average = total_average + average

                                if average > highest_average:

                                    highest_average = average
                                    highest_student = student["name"]

                                if average < lowest_average:

                                    lowest_average = average
                                    lowest_student = student["name"]

                                if average >= 60:
                                    passed = passed + 1
                                else:
                                    failed = failed + 1

                                if average >= 90:
                                    a_count = a_count + 1

                                elif average >= 80:
                                    b_count = b_count + 1

                                elif average >= 70:
                                    c_count = c_count + 1

                                elif average >= 60:
                                    d_count = d_count + 1

                                else:
                                    f_count = f_count + 1

                            class_average = total_average / total_students

                            print("\n========== CLASS REPORT ==========")

                            print("Total Students:", total_students)
                            print("Class Average:", class_average)

                            print("Highest Student:", highest_student)
                            print("Highest Average:", highest_average)

                            print("Lowest Student:", lowest_student)
                            print("Lowest Average:", lowest_average)

                            print("Passed Students:", passed)
                            print("Failed Students:", failed)

                            print("\n========== GRADE DISTRIBUTION ==========")

                            print("A Students:", a_count)
                            print("B Students:", b_count)
                            print("C Students:", c_count)
                            print("D Students:", d_count)
                            print("F Students:", f_count)


                    # ============== EXIT ADMIN =====================

                    elif admin_choice == "8":

                        break

                    else:

                        print("Invalid Choice. Please Try Again.")


    # ======================= EXIT =============================

    elif choice == "3":

        print("Thank You for Using NEURO BYTE SMS!")
        break

    else:

        print("Invalid Choice. Please Try Again.")
