import csv
import os
from student import Student
from course import Course
from professor import Professor
from grades import Grades
from login_user import LoginUser

class FileHandler:
    
    def __init__(self, data_directory="data"):
        self.data_directory = data_directory
        self.students_file = os.path.join(data_directory, "students.csv")
        self.courses_file = os.path.join(data_directory, "courses.csv")
        self.professors_file = os.path.join(data_directory, "professors.csv")
        self.grades_file = os.path.join(data_directory, "grades.csv")
        self.login_file = os.path.join(data_directory, "login.csv")
        
        if not os.path.exists(data_directory):
            os.makedirs(data_directory)
        
        self._initialize_files()
    
    def _initialize_files(self):
        files_headers = {
            self.students_file: "FirstName,LastName,EmailAddress,CourseId,Grades,Marks",
            self.courses_file: "CourseId,Credits,CourseName,Description",
            self.professors_file: "Name,EmailAddress,Rank,CourseId",
            self.grades_file: "GradeId,Grade,MarksRange",
            self.login_file: "EmailId,Password,Role"
        }
        
        for file_path, header in files_headers.items():
            if not os.path.exists(file_path):
                with open(file_path, 'w', newline='') as file:
                    file.write(header + '\n')
    
    def read_students(self):
        students = []
        try:
            with open(self.students_file, 'r', newline='') as file:
                reader = csv.reader(file)
                header = next(reader)
                for row in reader:
                    if len(row) >= 7:
                        student = Student(row[0], row[1], row[2], row[3], row[4], row[5], int(row[6]) if row[6].isdigit() else 0)
                        students.append(student)
                    elif len(row) >= 6:
                        student = Student(row[0], row[1], row[2], row[3], "TBD", row[4], int(row[5]) if row[5].isdigit() else 0)
                        students.append(student)
        except FileNotFoundError:
            pass
        return students
    
    def write_students(self, students):
        with open(self.students_file, 'w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(["FirstName", "LastName", "EmailAddress", "CourseId", "ProfId", "Grades", "Marks"])
            for student in students:
                writer.writerow([student.first_name, student.last_name, student.email_address, 
                               student.course_id, student.prof_id, student.grades, student.marks])
    
    def read_courses(self):
        courses = []
        try:
            with open(self.courses_file, 'r', newline='') as file:
                reader = csv.reader(file)
                next(reader)
                for row in reader:
                    if len(row) >= 4:
                        course = Course(row[0], int(row[1]) if row[1].isdigit() else 0, row[2], row[3])
                        courses.append(course)
        except FileNotFoundError:
            pass
        return courses
    
    def write_courses(self, courses):
        with open(self.courses_file, 'w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(["CourseId", "Credits", "CourseName", "Description"])
            for course in courses:
                writer.writerow([course.course_id, course.credits, course.course_name, course.description])
    
    def read_professors(self):
        professors = []
        try:
            with open(self.professors_file, 'r', newline='') as file:
                reader = csv.reader(file)
                next(reader)
                for row in reader:
                    if len(row) >= 4:
                        professor = Professor(row[0], row[1], row[2], row[3])
                        professors.append(professor)
        except FileNotFoundError:
            pass
        return professors
    
    def write_professors(self, professors):
        with open(self.professors_file, 'w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(["Name", "EmailAddress", "Rank", "CourseId"])
            for professor in professors:
                writer.writerow([professor.name, professor.email_address, professor.rank, professor.course_id])
    
    def read_grades(self):
        grades = []
        try:
            with open(self.grades_file, 'r', newline='') as file:
                reader = csv.reader(file)
                next(reader)
                for row in reader:
                    if len(row) >= 3:
                        grade = Grades(row[0], row[1], row[2])
                        grades.append(grade)
        except FileNotFoundError:
            pass
        return grades
    
    def write_grades(self, grades):
        with open(self.grades_file, 'w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(["GradeId", "Grade", "MarksRange"])
            for grade in grades:
                writer.writerow([grade.grade_id, grade.grade, grade.marks_range])
    
    def read_login_users(self):
        users = []
        try:
            with open(self.login_file, 'r', newline='') as file:
                reader = csv.reader(file)
                next(reader)
                for row in reader:
                    if len(row) >= 3:
                        user = LoginUser(row[0], row[1], row[2], is_hashed=True)
                        users.append(user)
                    elif len(row) >= 2:
                        user = LoginUser(row[0], row[1], "STUDENT", is_hashed=True)
                        users.append(user)
        except FileNotFoundError:
            pass
        return users
    
    def write_login_users(self, users):
        with open(self.login_file, 'w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(["EmailId", "Password", "Role"])
            for user in users:
                writer.writerow([user.email_id, user.password_hash, user.role])