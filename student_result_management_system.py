

def add_student():

    while True:
        print("\n============ ADD STUDENT DETAILS ===========")
        
        print("\n1 -> Add Student\n2 -> Exit\n")
        choice = input("=> Enter Your Choice: ")

        if choice == "1":

            while True:
                print("\n============ ADD STUDENT ============")
                print("=====================================")
                st_id = input("Enter Student ID: ").upper().strip()
                
                if not st_id:
                    print("Student ID Cannot be empty...")
                    print("=====================================")
                    continue

                if not st_id.isalnum():
                    print("ID must be contain only alphabets and numbers...")
                    print("=====================================")
                    continue

                exists = False
                for student in students:
                    if student['id'] == st_id:
                        exists = True
                        break

                if exists:
                    print("Student ID already exist...")
                    print("=====================================")
                    continue
                
                st_name = input("Enter Student Name: ").title().strip()

                if not st_name:
                    print("Student Name Cannot be empty...")
                    print("=====================================")
                    continue

                if not st_name.replace(" ", "").isalpha():
                    print("Name must contain only alphabets...")
                    print("=====================================")
                    continue

                print("----- Enter Marks -----")
                
                mrks = {}
                subject = ["Python Programming", "Statistics", "Data Analysis",
                           "Machine Learning", "Database Management"]
                
                for sub in subject:
                    while True:
                        try:
                            sub_mrks = float(input(f"Enter {sub} Marks: "))

                            if sub_mrks >= 0 and sub_mrks <= 100:
                                mrks[sub] = sub_mrks
                                break

                            else:
                                print("Invalid Marks... Marks must be Between 0 and 100.")
                        except ValueError:
                            print("Enter Valid Number...")

                student_info = {
                    'id' : st_id,
                    'name' : st_name,
                    'marks' : mrks
                }

                students.append(student_info)

                with open("student_marks.json", "w") as file:
                    json.dump(students, file, indent = 4)

                print("Student record added successfully...")
                print("=====================================")

                ans = input("\nDo you want to add another Student? (Y/N): ").lower()

                if ans not in ("y", "yes"):
                    break
        
        elif choice == "2":
            break

        else:
            print("=> Invalid Choice...")


def view_student():

    if not students:
        print("\n=> No Student Record to View...")
    
    else:

        while True:

            print("\n===== VIEW STUDENT =====")
            print("\n1 -> View all Student\n2 -> View Student by ID\n3 -> Exit")
            choice = input("\n=> Enter Your Choice: ")

            if choice == "1":

                print("\n============ STUDENT DETAILS ============")
                print("=====================================")

                for student in students:
                    print(f"Student ID  :{student['id']}\nName        :{student['name']}")
                    print("Subjects & Marks:")
                    print("-------------------------------------")
                    
                    for sub, mrks in student["marks"].items():
                        print(f"{sub:<25} {mrks}")
                        
                    print("-------------------------------------")
                    print("=====================================")
            
            elif choice == "2":

                while True:
                    print("\n============ STUDENT DETAILS ============")
                    print("=====================================")
                    found = False

                    st_id = input("Enter Student ID: ").upper().strip()

                    if not st_id:
                        print("Student ID Cannot be empty...")
                        print("=====================================")
                        continue

                    if not st_id.isalnum():
                        print("ID must be contain only alphabets and numbers...")
                        print("=====================================")
                        continue

                    for student in students:

                        if student["id"] == st_id:
                            found = True

                            print(f"Student ID  :{student['id']}\nName        :{student['name']}")
                            print("Subjects & Marks:")
                            print("-------------------------------------")
                            
                            for sub, mrks in student["marks"].items():
                                print(f"{sub:<25} {mrks}")

                            print("-------------------------------------")
                            print("=====================================")
                            break

                    if not found:
                        print("Student ID not Found....")
                        print("=====================================")

                    break
        
            
            elif choice == "3":
                break

            else:
                print("=> Invalid Choice...")
            

def updt_student_detail():

    if not students:
        print("\n=> No Student Record to Update...")
    
    else:

        while True:

            print("\n============ UPDATE STUDENT DETAILS ============")
            print("\n1 -> Update Student ID\n2 -> Update Student Name\n3 -> Update Student Marks\n4 -> Exit")
            choice = input("\n=> Enter Your Choice: ")
            found = False

            if choice == "1":

                while True:
                    print("\n========= UPDATE STUDENT ID =========")
                    print("=====================================")

                    st_id = input("Enter Student ID: ").upper().strip()

                    if not st_id:
                        print("Student ID Cannot be empty...")
                        print("=====================================")
                        continue

                    if not st_id.isalnum():
                        print("ID must be contain only alphabets and numbers...")
                        print("=====================================")
                        continue
                    
                    for student in students:
                        if student["id"] == st_id:
                            found = True
                            new_id = input("Enter New Student ID: ").upper().strip()

                            if not new_id:
                                print("Student ID Cannot be empty...")
                                continue

                            if not new_id.isalnum():
                                print("ID must be contain only alphabets and numbers...")
                                print("=====================================")
                                continue

                            if new_id == st_id:
                                print("New ID Cannot be Same as old ID...")
                                print("=====================================")
                                continue

                            exists = False
                            for stu in students:
                                if stu["id"] == new_id:
                                    exists = True
                                    break
                            
                            if exists:
                                print("Student ID already exist...")
                                print("=====================================")
                                continue

                            student["id"] = new_id
                            with open("student_marks.json", "w") as file:
                                json.dump(students, file, indent = 4)

                            print("Student ID update successfully...")
                            print("=====================================")
                            break

                    if not found:
                        print("Student ID not Found...")
                        print("=====================================")

                    break

            elif choice == "2":

                while True:
                    print("\n========= UPDATE STUDENT NAME =========")
                    print("=====================================")

                    st_id = input("Enter Student ID: ").upper().strip()

                    if not st_id:
                        print("Student ID Cannot be empty...")
                        print("=====================================")
                        continue

                    if not st_id.isalnum():
                        print("ID must be contain only alphabets and numbers...")
                        print("=====================================")
                        continue
                    
                    for student in students:
                        if student["id"] == st_id:
                            found = True

                            while True:

                                new_name = input("Enter Student New Name: ").title().strip()

                                if not new_name:
                                    print("Student Name Cannot be empty...")
                                    print("=====================================")
                                    continue

                                if not new_name.replace(" ", "").isalpha():
                                    print("Name must contain only alphabets...")
                                    print("=====================================")
                                    continue

                                student["name"] = new_name

                                with open("student_marks.json", "w") as file:
                                    json.dump(students, file, indent = 4)

                                print("Student Name update successfully...")
                                print("=====================================")
                                break
                        break
                        
                    if not found:
                        print("Student ID not Found...")
                        print("=====================================")
                    
                    break

            elif choice == "3":

                while True:

                    print("\n========= UPDATE SUBJECT MARKS =========")

                    print("\n1 -> Update one subject mark\n2 -> Update all subject marks\n3 -> Exit")
                    choice = input("\n=> Enter Your Choice: ")
                    found = False 

                    if choice == "1":
                        
                        while True:
                            print("\n========= UPDATE ONE SUBJECT MARK =========")
                            print("=====================================")
                            
                            st_id = input("Enter Student ID: ").upper().strip()

                            if not st_id:
                                print("Student ID Cannot be empty...")
                                print("=====================================")
                                continue

                            if not st_id.isalnum():
                                print("ID must be contain only alphabets and numbers...")
                                print("=====================================")
                                continue

                            for student in students:
                                if student["id"] == st_id:
                                    found = True
                                    
                                    while True:

                                        print("\nSubjects:")
                                        print("-------------------------------------")
                                        for sub in student["marks"]:
                                            print(f"-> {sub}")
                                        print("-------------------------------------")

                                        sub_name = input("Enter Subject Name: ").title().strip()

                                        if not sub_name:
                                            print("Subject Name Cannot be empty...")
                                            print("=====================================")
                                            continue

                                        if not sub_name.replace(" ", "").isalpha():
                                            print("Subject Name must contain only alphabets...")
                                            print("=====================================")
                                            continue

                                        if sub_name not in student["marks"]:
                                            print("Subject not Found...")
                                            print("=====================================")
                                            continue

                                        break

                                    while True:

                                        try:
                                            new_mrks = float(input(f"Enter {sub_name} new marks: "))

                                            if new_mrks >= 0 and new_mrks <= 100:
                                                student["marks"][sub_name] = new_mrks
                                                with open("student_marks.json", "w") as file:
                                                    json.dump(students, file, indent = 4)
                                                
                                                print("Subject mark update successfully...")
                                                print("=====================================")
                                                break

                                            else:
                                                print("Invalid Marks... Marks must be between 0 and 100.")

                                        except ValueError:
                                            print("Invalid Marks...")
                                            print("=====================================")
                                    break

                            if not found:
                                print("Student ID not Found...")
                                print("=====================================")

                            break

                    elif choice == "2":
                        
                        while True:
                            print("\n========= UPDATE ALL SUBJECT MARKS =========")
                            print("=====================================")

                            st_id = input("Enter Student ID: ").upper().strip()

                            if not st_id:
                                print("Student ID Cannot be empty...")
                                print("=====================================")
                                continue

                            if not st_id.isalnum():
                                print("ID must be contain only alphabets and numbers...")
                                print("=====================================")
                                continue

                            for student in students:
                                if student["id"] == st_id:
                                    found = True

                                    print("\nEnter New Marks:")
                                    print("-------------------------------------")
                                    for sub in student["marks"]:
                                        while True:
                                            try:
                                                new_mrks = float(input(f"=> Enter {sub} New Mark: "))

                                                if new_mrks >= 0 and new_mrks <= 100:
                                                    student["marks"][sub] = new_mrks
                                                    break

                                                else:
                                                    print("Invalid Marks... Marks must be between 0 and 100.")

                                            except ValueError:
                                                print("Invalid Marks...")
                                                print("=====================================")
                                    
                                    with open("student_marks.json", "w") as file:
                                        json.dump(students, file, indent = 4)

                                    print("-------------------------------------")
                                    print("Subject marks update successfully...")
                                    print("=====================================")
                                    break

                            if not found:
                                print("Student ID not Found...")
                                print("=====================================")

                            break

                    elif choice == "3":
                        break

                    else:
                        print("=> Invalid Choice...")

            elif choice == "4":
                break

            else:
                print("=> Invalid Choice...")
                

def delete_student_record():
    
    if not students:
        print("\n=> No Student Record to Delete...")
    
    else:

        while True:

            print("\n============ DELETE STUDENT RECORD ============")

            print("\n1 -> Delete Student Record\n2 -> Exit")
            choice = input("\n=> Enter Your Choice: ")
            found = False

            if choice == "1":

                while True:
                    print("\n===== Delete Student Details =====")
                    print("=====================================")
                    
                    st_id = input("Enter Student ID: ").upper().strip()

                    if not st_id:
                        print("Student ID Cannot be empty...")
                        print("=====================================")
                        continue

                    if not st_id.isalnum():
                        print("ID must be contain only alphabets and numbers...")
                        print("=====================================")
                        continue

                    for student in students:
                        if student["id"] == st_id:
                            found = True
                            students.remove(student)

                            with open("student_marks.json", "w") as file:
                                json.dump(students, file, indent = 4)

                            print("Student Record Deleted Successfully...")
                            print("=====================================")
                            break

                    if not found:
                        print("Student ID not Found...")
                        print("=====================================")

                    break

            elif choice == "2":
                break

            else:
                print("=> Invalid Choice...")


def total_marks():

    if not students:
        print("\n=> No Student Record to Calculate total marks...")
    
    else:

        print("\n============ TOTAL MARKS ============")
        print("=====================================")

        total = 0

        for student in students:

            total_marks = sum(student["marks"].values())
            print("-------------------------------------")
            print(f"Student ID  :{student['id']}\nName        :{student['name']}")
            print(f"Total Marks Obtained: {total_marks}/500")
            print("-------------------------------------")

        print("=====================================")


def avg_marks():

    if not students:
        print("\n=> No Student Record to Calculate average marks...")
    
    else:

        print("\n============ AVERAGE MARKS ============")
        print("=====================================")

        for student in students:

            total = sum(student["marks"].values())
            count = len(student["marks"])
            avg_mrks = total / count
            print("-------------------------------------")
            print(f"Student ID  :{student['id']}\nName        :{student['name']}")
            print(f"Average Marks: {avg_mrks:.2f}")
            print("-------------------------------------")

        print("=====================================")


def result():

    if not students:
        print("\n=> No Student Record to display result...")
    
    else:

        print("\n============ RESULT ============")
        print("=====================================")

        for student in students:

            failed = False
            for marks in student["marks"].values():
                if marks < 40:
                    failed = True
                    break
            if failed:
                status = "FAIL"
            else:
                status = "PASS"
            print("-------------------------------------")
            print(f"Student ID  :{student['id']}\nName        :{student['name']}")
            print(f"Result: {status}")
            print("-------------------------------------")

        print("=====================================")

   
def grade():
    
    if not students:
        print("\n=> No Student Record to display result...")

    else:

        while True:
            print("\n============ GRADE REPORT ============")

            print("\n1 -> Single student grade report\n2 -> All student grade report\n3 -> Exit")
            choice = input("\n=> Enter Your Choice: ")

            if choice == "1":

                print("\n=====================================")
                st_id = input("Enter Student ID: ").upper().strip()
                
                while True:
                    print("\n======== STUDENT GRADE REPORT =========")
                    print("\n=======================================")
                    
                    found = False
                    if not st_id:
                        print("Student ID Cannot be empty...")
                        print("=====================================")
                        continue

                    if not st_id.isalnum():
                        print("ID must be contain only alphabets and numbers...")
                        print("=====================================")
                        continue

                    for student in students:

                        if student["id"] == st_id:
                            found = True
                            print(f"Student ID   : {student['id']}\nName         : {student['name']}")
                            print("\nSubjects & Grades")
                            print("--------------------------------------")
                            
                            for sub, mrks in student['marks'].items():
                                    
                                if mrks > 90 and mrks <= 100:
                                    res = "AA"
                                
                                elif mrks > 80 and mrks <= 90:
                                    res = "AB"

                                elif mrks > 70 and mrks <= 80:
                                    res = "BB"

                                elif mrks > 60 and mrks <= 70:
                                    res = "CC"
                                
                                elif mrks > 50 and mrks <= 60:
                                    res = "CD"
                                
                                elif mrks > 40 and mrks <= 50:
                                    res = "DD"
                                
                                else:
                                    res = "FF"
                            
                                print(f"{sub:<25}: {mrks:<5} -> {res}")

                            print("--------------------------------------")
                            
                            failed = False
                            for mrks in student['marks'].values():
                                if mrks < 40:
                                    failed = True
                                    break

                            if failed:
                                status = "FAIL"

                            else:
                                status = "PASS"
                            
                            print(f"Final Result : {status}")
                            print("=======================================")

                    if not found:
                        print("Student ID not Found...")
                        print("=======================================")

                    break
                            
            elif choice == "2":
                
                print("\n======== STUDENTS GRADE REPORT =========")
                print("=======================================")

                for student in students:
                    print(f"\nStudent ID  : {student['id']}\nName        : {student['name']}")
                    print("--------------------------------------")
                    
                    total = sum(student['marks'].values())
                    count = len(student['marks'])
                    avg_mrks = total / count

                    if avg_mrks > 90 and avg_mrks <= 100:
                        res = "AA"
                                
                    elif avg_mrks > 80 and avg_mrks <= 90:
                        res = "AB"

                    elif avg_mrks > 70 and avg_mrks <= 80:
                        res = "BB"

                    elif avg_mrks > 60 and avg_mrks <= 70:
                        res = "CC"
                                
                    elif avg_mrks > 50 and avg_mrks <= 60:
                        res = "CD"
                                
                    elif avg_mrks > 40 and avg_mrks <= 50:
                        res = "DD"
                                
                    else:
                        res = "FF"
                    
                    failed = False
                    for marks in student['marks'].values():
                        if marks < 40:
                            failed = True
                            break

                    if failed:
                        status = "FAIL"

                    else:
                        status = "PASS" 

                    print(f"Total Marks : {total} / {count * 100}\nAverage     : {avg_mrks:.2f}")
                    print(f"Grade       : {res}\nResult      : {status}")
                    print("--------------------------------------")
                    
                print("=======================================")

            elif choice == "3":
                break

            else:
                print("=> Invalid Choice")  


import json
import os

students = []

if os.path.exists("student_marks.json"):
    with open("student_marks.json", "r") as file:
        content = file.read().strip()

        if content:
            try:
                students = json.loads(content)
            except json.JSONDecodeError:
                students = []
                with open("student_marks.json", "w") as file:
                    json.dump([], file, indent = 4)

else:
    students = []
    with open("student_marks.json", "w") as file:
        json.dump([], file, indent = 4)


print("\n========== STUDENT MARKS MANAGEMENT SYSTEM ==========")

while True:
    print("\n============================================")
    print("1 -> Add Student\n2 -> View Student\n3 -> Update Student Details\n4 -> Delete Student Record")
    print("5 -> Total Marks\n6 -> Average Marks\n7 -> Result\n8 -> Grade\n9 -> Exit")
    print("============================================")

    choice = input("\n=> Enter Your Choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_student()

    elif choice == "3":
        updt_student_detail()
    
    elif choice == "4":
        delete_student_record()

    elif choice == "5":
        total_marks()

    elif choice == "6":
        avg_marks()
    
    elif choice == "7":
        result()

    elif choice == "8":
        grade()

    elif choice == "9":
        print("Exiting Program...")
        break

    else:
        print("=> Invalid Choice")