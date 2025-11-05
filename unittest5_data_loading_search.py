import unittest
import os
import shutil
import time
import random
import csv
from checkmygrade_manager import CheckMyGradeManager
from student import Student
from professor import Professor
from course import Course

class TestDataLoadingAndSearch(unittest.TestCase):
    
    def setUp(self):
        self.test_data_dir = "test_data_loading_search"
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
        
        self._setup_test_data()
        
    def tearDown(self):
        if os.path.exists(self.test_data_dir):
            shutil.rmtree(self.test_data_dir)
    
    def _setup_test_data(self):
        courses = [
            Course("CS101", 3, "Intro to Programming", "Basic programming"),
            Course("CS102", 3, "Data Structures", "Advanced data structures"),
            Course("MATH101", 4, "Calculus I", "Differential calculus"),
            Course("PHYS101", 4, "Physics I", "Classical mechanics"),
            Course("ENG101", 3, "English Composition", "Writing skills")
        ]
        
        professors = [
            Professor("Dr. Alice Smith", "a.smith@university.edu", "Professor", "CS101"),
            Professor("Dr. Bob Johnson", "b.johnson@university.edu", "Associate Professor", "CS102"),
            Professor("Dr. Carol Davis", "c.davis@university.edu", "Professor", "MATH101"),
            Professor("Dr. David Wilson", "d.wilson@university.edu", "Assistant Professor", "PHYS101"),
            Professor("Dr. Eve Brown", "e.brown@university.edu", "Professor", "ENG101")
        ]
        
        self.manager.courses.extend(courses)
        self.manager.professors.extend(professors)
    
    def _generate_large_dataset(self, num_records=1000):
        print(f"Generating {num_records} student records for testing...")
        
        first_names = ["John", "Jane", "Bob", "Alice", "Charlie", "Diana", "Frank", "Grace", 
                      "Henry", "Ivy", "Jack", "Kate", "Liam", "Mia", "Noah", "Olivia", 
                      "Paul", "Quinn", "Ryan", "Sophia", "Tom", "Una", "Victor", "Wendy", "Xavier", "Yara", "Zoe"]
        
        last_names = ["Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller", 
                     "Davis", "Rodriguez", "Martinez", "Hernandez", "Lopez", "Gonzalez", 
                     "Wilson", "Anderson", "Thomas", "Taylor", "Moore", "Jackson", "Martin",
                     "Lee", "Perez", "Thompson", "White", "Harris", "Sanchez", "Clark"]
        
        course_ids = ["CS101", "CS102", "MATH101", "PHYS101", "ENG101"]
        prof_ids = ["a.smith@university.edu", "b.johnson@university.edu", "c.davis@university.edu", 
                   "d.wilson@university.edu", "e.brown@university.edu"]
        grades = ["A+", "A", "A-", "B+", "B", "B-", "C+", "C", "C-", "D+", "D", "F"]
        
        start_time = time.time()
        
        for i in range(num_records):
            first_name = random.choice(first_names)
            last_name = random.choice(last_names)
            email = f"{first_name.lower()}.{last_name.lower()}{i+1}@student.edu"
            course_id = random.choice(course_ids)
            prof_id = random.choice(prof_ids)
            grade = random.choice(grades)
            marks = random.randint(0, 100)
            
            self.manager.add_student(first_name, last_name, email, course_id, prof_id, grade, marks)
        
        end_time = time.time()
        generation_time = end_time - start_time
        
        print(f"Generated {num_records} records in {generation_time:.4f} seconds")
        print(f"Generation rate: {num_records/generation_time:.2f} records/second")
        
        return generation_time
    
    def test_save_and_load_large_dataset(self):
        print("\n=== Testing Save and Load of Large Dataset ===")
        
        self._generate_large_dataset(1500)
        
        initial_student_count = len(self.manager.students)
        initial_course_count = len(self.manager.courses)
        initial_professor_count = len(self.manager.professors)
        
        print(f"Initial counts - Students: {initial_student_count}, Courses: {initial_course_count}, Professors: {initial_professor_count}")
        
        start_save_time = time.time()
        self.manager.save_all_data()
        end_save_time = time.time()
        save_time = end_save_time - start_save_time
        
        print(f"Data saved to CSV files")
        print(f"Save time: {save_time:.4f} seconds")
        print(f"Save rate: {initial_student_count/save_time:.2f} records/second")
        
        self.manager.students.clear()
        self.manager.courses.clear()
        self.manager.professors.clear()
        
        start_load_time = time.time()
        self.manager.load_all_data()
        end_load_time = time.time()
        load_time = end_load_time - start_load_time
        
        final_student_count = len(self.manager.students)
        final_course_count = len(self.manager.courses)
        final_professor_count = len(self.manager.professors)
        
        print(f"Data loaded from CSV files")
        print(f"Load time: {load_time:.4f} seconds")
        print(f"Load rate: {final_student_count/load_time:.2f} records/second")
        print(f"Final counts - Students: {final_student_count}, Courses: {final_course_count}, Professors: {final_professor_count}")
        
        self.assertEqual(initial_student_count, final_student_count)
        self.assertEqual(initial_course_count, final_course_count)
        self.assertEqual(initial_professor_count, final_professor_count)
        
        print(f"All data successfully saved and loaded")
    
    def test_search_by_email_performance(self):
        print("\n=== Testing Search by Email Performance ===")
        
        self._generate_large_dataset(1000)
        
        test_emails = [student.email_address for student in random.sample(self.manager.students, 100)]
        
        start_time = time.time()
        found_count = 0
        
        for email in test_emails:
            student = self.manager.get_student_by_email(email)
            if student:
                found_count += 1
        
        end_time = time.time()
        search_time = end_time - start_time
        
        print(f"Searched for {len(test_emails)} students by email")
        print(f"Found {found_count} students")
        print(f"Total search time: {search_time:.4f} seconds")
        print(f"Average search time per email: {search_time/len(test_emails):.6f} seconds")
        print(f"Search rate: {len(test_emails)/search_time:.2f} searches/second")
        
        self.assertEqual(found_count, len(test_emails))
    
if __name__ == '__main__':
    unittest.main(verbosity=2)