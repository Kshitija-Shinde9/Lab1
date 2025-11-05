import time
from file_handler import FileHandler
from student import Student
from course import Course
from professor import Professor
from grades import Grades
from login_user import LoginUser

class CheckMyGradeManager:
    
    def __init__(self):
        self.file_handler = FileHandler()
        self.students = []
        self.courses = []
        self.professors = []
        self.grades = []
        self.login_users = []
        self.load_all_data()
    
    def load_all_data(self):
        self.students = self.file_handler.read_students()
        self.courses = self.file_handler.read_courses()
        self.professors = self.file_handler.read_professors()
        self.grades = self.file_handler.read_grades()
        self.login_users = self.file_handler.read_login_users()
    
    def save_all_data(self):
        self.file_handler.write_students(self.students)
        self.file_handler.write_courses(self.courses)
        self.file_handler.write_professors(self.professors)
        self.file_handler.write_grades(self.grades)
        self.file_handler.write_login_users(self.login_users)
    
    def add_student(self, first_name, last_name, email_address, course_id, prof_id="TBD", grades="", marks=0):
        student = Student(first_name, last_name, email_address, course_id, prof_id, grades, marks)
        self.students.append(student)
        self.save_all_data()
        return True
    
    def delete_student(self, email_address):
        original_count = len(self.students)
        self.students = [s for s in self.students if s.email_address != email_address]
        if len(self.students) < original_count:
            self.save_all_data()
            return True
        return False
    
    def modify_student(self, email_address, **kwargs):
        for student in self.students:
            if student.email_address == email_address:
                if 'first_name' in kwargs:
                    student.first_name = kwargs['first_name']
                if 'last_name' in kwargs:
                    student.last_name = kwargs['last_name']
                if 'course_id' in kwargs:
                    student.course_id = kwargs['course_id']
                if 'grades' in kwargs:
                    student.grades = kwargs['grades']
                if 'marks' in kwargs:
                    student.marks = kwargs['marks']
                self.save_all_data()
                return True
        return False
    
    def get_student_by_email(self, email_address):
        for student in self.students:
            if student.email_address == email_address:
                return student
        return None
    
    def add_course(self, course_id, credits, course_name, description):
        course = Course(course_id, credits, course_name, description)
        self.courses.append(course)
        self.save_all_data()
        return True
    
    def delete_course(self, course_id):
        original_count = len(self.courses)
        self.courses = [c for c in self.courses if c.course_id != course_id]
        if len(self.courses) < original_count:
            self.save_all_data()
            return True
        return False
    
    def modify_course(self, course_id, **kwargs):
        for course in self.courses:
            if course.course_id == course_id:
                if 'credits' in kwargs:
                    course.credits = kwargs['credits']
                if 'course_name' in kwargs:
                    course.course_name = kwargs['course_name']
                if 'description' in kwargs:
                    course.description = kwargs['description']
                self.save_all_data()
                return True
        return False
    
    def get_course_by_id(self, course_id):
        for course in self.courses:
            if course.course_id == course_id:
                return course
        return None
    
    def add_professor(self, name, email_address, rank, course_id):
        professor = Professor(name, email_address, rank, course_id)
        self.professors.append(professor)
        self.save_all_data()
        return True
    
    def delete_professor(self, email_address):
        original_count = len(self.professors)
        self.professors = [p for p in self.professors if p.email_address != email_address]
        if len(self.professors) < original_count:
            self.save_all_data()
            return True
        return False
    
    def modify_professor(self, email_address, **kwargs):
        for professor in self.professors:
            if professor.email_address == email_address:
                if 'name' in kwargs:
                    professor.name = kwargs['name']
                if 'rank' in kwargs:
                    professor.rank = kwargs['rank']
                if 'course_id' in kwargs:
                    professor.course_id = kwargs['course_id']
                self.save_all_data()
                return True
        return False
    
    def get_professor_by_email(self, email_address):
        for professor in self.professors:
            if professor.email_address == email_address:
                return professor
        return None
    
    def search_students_by_name(self, name):
        start_time = time.time()
        results = []
        name_lower = name.lower()
        
        for student in self.students:
            full_name = student.get_full_name().lower()
            if name_lower in full_name or name_lower in student.first_name.lower() or name_lower in student.last_name.lower():
                results.append(student)
        
        end_time = time.time()
        search_time = end_time - start_time
        
        return results, search_time
    
    def search_students_by_course(self, course_id):
        start_time = time.time()
        results = []
        
        for student in self.students:
            if student.course_id == course_id:
                results.append(student)
        
        end_time = time.time()
        search_time = end_time - start_time
        
        return results, search_time
    
    def search_students_by_grade(self, grade):
        start_time = time.time()
        results = []
        
        for student in self.students:
            if student.grades == grade:
                results.append(student)
        
        end_time = time.time()
        search_time = end_time - start_time
        
        return results, search_time
    
    def sort_students_by_name(self, reverse=False):
        return sorted(self.students, key=lambda s: s.get_full_name().lower(), reverse=reverse)
    
    def sort_students_by_marks(self, reverse=False):
        return sorted(self.students, key=lambda s: s.marks, reverse=reverse)
    
    def sort_students_by_grade(self, reverse=False):
        return sorted(self.students, key=lambda s: s.grades, reverse=reverse)