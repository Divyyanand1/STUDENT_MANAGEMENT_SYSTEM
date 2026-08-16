# List to store all student records
Student = []


# Function to add a new student
def Add_student():
    Student_Name = input("Enter the name: ")
    Student_Rollno = input("Enter the Roll No: ")
    Student_Marks = input("Enter the Marks: ")
    Student_Id = input("Enter the ID: ")

    # Create a dictionary containing student details
    Insert = {
        "Name": Student_Name,
        "Roll_No": Student_Rollno,
        "Marks": Student_Marks,
        "Id": Student_Id
    }

    # Add the student record to the list
    Student.append(Insert)

    print("Record Added!")


# Function to display all student records
def Display():
    print("\nThe Student Records:")

    # Loop through every student in the list
    for s in Student:
        print("------------------")
        print("Name:", s["Name"])
        print("Roll No:", s["Roll_No"])
        print("Marks:", s["Marks"])
        print("ID:", s["Id"])
        print()


# Function to search for a student using Roll No
def Search_student():
    Search = input("Enter the Roll No: ")

    # Check every student record
    for s in Student:
        if Search == s["Roll_No"]:
            print("\nStudent Found!")
            print("Name:", s["Name"])
            print("Roll No:", s["Roll_No"])
            print("Marks:", s["Marks"])
            print("ID:", s["Id"])
            return

    # If no matching student is found
    print("Student Not Found!")


# Function to delete a student using ID
def Delete_student():
    Delete = input("Enter the Student ID: ")

    # Search for the student with the given ID
    for student in Student:
        if student["Id"] == Delete:
            Student.remove(student)
            print("Student Removed!")
            return

    # If no matching student is found
    print("Student Not Found!")


# Main menu
while True:

    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter your choice: ")

    # Add a student
    if choice == "1":
        Add_student()

    # Display all students
    elif choice == "2":
        Display()

    # Search for a student
    elif choice == "3":
        Search_student()

    # Delete a student
    elif choice == "4":
        Delete_student()

    # Exit the program
    elif choice == "5":
        print("Program Exited!")
        break

    # Handle invalid choices
    else:
        print("Invalid Choice! Please try again.")
      




   
