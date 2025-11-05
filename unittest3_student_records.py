import unittest
import os
import shutil
import time
import random
import string
from checkmygrade_manager import CheckMyGradeManager
from student import Student
from professor import Professor
from course import Course

class TestStudentRecords(unittest.TestCase):
    
    def setUp(self):
        self.test_data_dir = "test_student_records_data"
        if os.path.exists(self.test_data_dir):
            shutil.rmtree(self.test_data_dir)
        os.makedirs(self.test_data_dir)
        
        self.manager = CheckMyGradeManager()
        self.manager.file_handler.data_directory = self.test_data_dir
        self.manager.file_handler.students_file = os.path.join(self.test_data_dir, "students.csv")
        self.manager.file_handler.courses_file = os.path.join(self.test_data_dir, "courses.csv")
        self.manager.file_handler.professors_file = os.path.join(self.test_data_dir, "professors.csv")
        self.manager.file_handler.grades_file = os.path.join(self.test_data_dir, "grades.csv")
        self.manager.file_handler.login_file = os.path.join(self.test_data_dir, "login.csv")
        
        self.manager.file_handler._initialize_files()
        self.manager.load_all_data()
        
        self._setup_test_courses_and_professors()
        
    def tearDown(self):
        if os.path.exists(self.test_data_dir):
            shutil.rmtree(self.test_data_dir)
    
    def _setup_test_courses_and_professors(self):
        courses = [
            Course("CS101", 3, "Intro to Programming", "Basic programming concepts"),
            Course("CS102", 3, "Data Structures", "Arrays, lists, trees"),
            Course("CS103", 3, "Algorithms", "Sorting and searching"),
            Course("MATH101", 4, "Calculus I", "Differential calculus"),
            Course("MATH102", 4, "Calculus II", "Integral calculus"),
            Course("PHYS101", 4, "Physics I", "Mechanics"),
            Course("CHEM101", 4, "Chemistry I", "General chemistry"),
            Course("ENG101", 3, "English Composition", "Writing skills"),
            Course("HIST101", 3, "World History", "Ancient to modern"),
            Course("BIO101", 4, "Biology I", "Cell biology")
        ]
        
        professors = [
            Professor("Dr. John Smith", "j.smith@university.edu", "Professor", "CS101"),
            Professor("Dr. Jane Doe", "j.doe@university.edu", "Associate Professor", "CS102"),
            Professor("Dr. Bob Johnson", "b.johnson@university.edu", "Professor", "CS103"),
            Professor("Dr. Alice Brown", "a.brown@university.edu", "Professor", "MATH101"),
            Professor("Dr. Charlie Davis", "c.davis@university.edu", "Associate Professor", "MATH102"),
            Professor("Dr. Eve Wilson", "e.wilson@university.edu", "Professor", "PHYS101"),
            Professor("Dr. Frank Miller", "f.miller@university.edu", "Professor", "CHEM101"),
            Professor("Dr. Grace Lee", "g.lee@university.edu", "Associate Professor", "ENG101"),
            Professor("Dr. Henry Taylor", "h.taylor@university.edu", "Professor", "HIST101"),
            Professor("Dr. Ivy Chen", "i.chen@university.edu", "Assistant Professor", "BIO101")
        ]
        
        self.manager.courses.extend(courses)
        self.manager.professors.extend(professors)
        self.manager.save_all_data()
    
    def _generate_random_student(self, index):
        first_names = ["John", "Jane", "Bob", "Alice", "Charlie", "Eve", "Frank", "Grace", "Henry", "Ivy", 
                      "Jack", "Jill", "Mike", "Nancy", "Oscar", "Penny", "Quinn", "Rachel", "Steve", "Tina"]
        last_names = ["Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller", "Davis", 
                     "Rodriguez", "Martinez", "Hernandez", "Lopez", "Gonzalez", "Wilson", "Anderson", 
                     "Thomas", "Taylor", "Moore", "Jackson", "Martin"]
        
        first_name = random.choice(first_names)
        last_name = random.choice(last_names)
        email = f"{first_name.lower()}.{last_name.lower()}{index}@student.edu"
        
        course_ids = ["CS101", "CS102", "CS103", "MATH101", "MATH102", "PHYS101", "CHEM101", "ENG101", "HIST101", "BIO101"]
        prof_ids = ["j.smith@university.edu", "j.doe@university.edu", "b.johnson@university.edu", 
                   "a.brown@university.edu", "c.davis@university.edu", "e.wilson@university.edu",
                   "f.miller@university.edu", "g.lee@university.edu", "h.taylor@university.edu", "i.chen@university.edu"]
        
        course_id = random.choice(course_ids)
        prof_id = random.choice(prof_ids)
        
        grades = ["A+", "A", "A-", "B+", "B", "B-", "C+", "C", "C-", "D+", "D", "F"]
        grade = random.choice(grades)
        marks = random.randint(0, 100)
        
        return Student(first_name, last_name, email, course_id, prof_id, grade, marks)
    
    def test_add_1000_student_records(self):
        print("\n=== Testing Addition of 1000 Student Records ===")
        start_time = time.time()
        
        initial_count = len(self.manager.students)
        
        for i in range(1000):
            student = self._generate_random_student(i + 1)
            success = self.manager.add_student(
                student.first_name,
                student.last_name,
                student.email_address,
                student.course_id,
                student.prof_id,
                student.grades,
                student.marks
            )
            self.assertTrue(success, f"Failed to add student {i+1}")
        
        end_time = time.time()
        addition_time = end_time - start_time
        
        self.assertEqual(len(self.manager.students), initial_count + 1000)
        
        print(f"Successfully added 1000 student records")
        print(f"Time taken for addition: {addition_time:.4f} seconds")
        print(f"Average time per record: {addition_time/1000:.6f} seconds")
        
        self.manager.save_all_data()
        print(f"Data saved to CSV files")
    
    def test_modify_student_records(self):
        print("\n=== Testing Modification of Student Records ===")
        
        for i in range(100):
            student = self._generate_random_student(i + 1)
            self.manager.add_student(
                student.first_name,
                student.last_name,
                student.email_address,
                student.course_id,
                student.prof_id,
                student.grades,
                student.marks
            )
        
        start_time = time.time()
        
        modifications_count = 0
        for i, student in enumerate(self.manager.students[:50]):
            old_email = student.email_address
            old_marks = student.marks
            
            student.marks = random.randint(60, 100)
            new_grades = ["A", "A-", "B+", "B", "B-"]
            student.grades = random.choice(new_grades)
            
            modifications_count += 1
        
        end_time = time.time()
        modification_time = end_time - start_time
        
        print(f"Successfully modified {modifications_count} student records")
        print(f"Time taken for modifications: {modification_time:.4f} seconds")
        print(f"Average time per modification: {modification_time/modifications_count:.6f} seconds")
        
        self.manager.save_all_data()
        print(f"Modified data saved to CSV files")
    
    def test_delete_student_records(self):
        print("\n=== Testing Deletion of Student Records ===")
        
        for i in range(200):
            student = self._generate_random_student(i + 1)
            self.manager.add_student(
                student.first_name,
                student.last_name,
                student.email_address,
                student.course_id,
                student.prof_id,
                student.grades,
                student.marks
            )
        
        initial_count = len(self.manager.students)
        emails_to_delete = [student.email_address for student in self.manager.students[:50]]
        
        start_time = time.time()
        
        deleted_count = 0
        for email in emails_to_delete:
            student_to_delete = self.manager.get_student_by_email(email)
            if student_to_delete:
                self.manager.students.remove(student_to_delete)
                deleted_count += 1
        
        end_time = time.time()
        deletion_time = end_time - start_time
        
        final_count = len(self.manager.students)
        
        self.assertEqual(final_count, initial_count - deleted_count)
        
        print(f"Successfully deleted {deleted_count} student records")
        print(f"Time taken for deletions: {deletion_time:.4f} seconds")
        print(f"Average time per deletion: {deletion_time/deleted_count:.6f} seconds")
        print(f"Records before deletion: {initial_count}")
        print(f"Records after deletion: {final_count}")
        
        self.manager.save_all_data()
        print(f"Updated data saved to CSV files")
    
if __name__ == '__main__':
    unittest.main(verbosity=2)