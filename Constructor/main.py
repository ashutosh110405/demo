import datetime
import threading
import time
import grades


# Q1: Create Student class and constructor
class Student:

    def __init__(self, roll_no, name):
        self.roll_no = roll_no
        self.name = name
        self.__marks = 0
        self.admission_date = datetime.date.today()

    # Q3: Getter
    def get_marks(self):
        return self.__marks

    # Q3: Setter
    def set_marks(self, marks):
        if marks < 0 or marks > 100:
            raise ValueError("Marks must be between 0 and 100")
        self.__marks = marks

    # Q4: Calculate grade using module
    def calculate_grade(self):
        return grades.calculate_grade(self.__marks)

    # Display student details
    def display(self):
        print("Roll No:", self.roll_no)
        print("Name:", self.name)
        print("Marks:", self.__marks)
        print("Grade:", self.calculate_grade())
        print("Admission Date:", self.admission_date)


# Q5: Department container class
class Department:

    def __init__(self, name):
        self.name = name
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def display_students(self):
        print("\nDepartment:", self.name)
        for student in self.students:
            student.display()
            print("----------------")


# Q9: Inheritance and method overriding
class MeritStudent(Student):

    def calculate_grade(self):
        if self.get_marks() >= 75:
            return "Merit"
        else:
            return super().calculate_grade()


# Q10: Thread for report generation
def generate_report(department):
    time.sleep(1)
    print("\nGenerating Student Report...")
    department.display_students()


# Main program

# Q2: Create object and display details
roll = input("Enter Roll Number: ")
name = input("Enter Student Name: ")

student = Student(roll, name)

# Q6: Exception handling
while True:
    try:
        marks = int(input("Enter Marks (0-100): "))
        student.set_marks(marks)
        break
    except ValueError as e:
        print("Invalid input:", e)

# Q7: Display admission date
print("\nAdmission Date:", student.admission_date)

# Q5: Create department and add students
department = Department("Computer")

department.add_student(student)

# Create another student using inheritance
merit = MeritStudent("102", "Riya")
merit.set_marks(85)

department.add_student(merit)

# Display student details
print("\nStudent Details:")
department.display_students()

# Q8: Module usage
print("\nGrade using module:",
      grades.calculate_grade(student.get_marks()))

# Q9: Display overridden grade
print("Merit Student Grade:", merit.calculate_grade())

# Q10: Create and run thread
t1 = threading.Thread(
    target=generate_report,
    args=(department,)
)

t1.start()
t1.join()

print("\nProgram Completed")