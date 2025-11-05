import unittest
import os
import shutil
import time
import random
from checkmygrade_manager import CheckMyGradeManager
from student import Student
from professor import Professor
from course import Course

class TestStudentSorting(unittest.TestCase):
    
    def setUp(self):
        self.test_data_dir = "test_sorting_data"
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
            Course("CS101", 3, "Programming", "Basic programming"),
            Course("CS102", 3, "Data Structures", "Advanced structures"),
            Course("MATH101", 4, "Calculus", "Mathematical analysis"),
            Course("PHYS101", 4, "Physics", "Classical mechanics"),
            Course("ENG101", 3, "English", "Composition skills")
        ]
        
        professors = [
            Professor("Dr. Alpha", "alpha@university.edu", "Professor", "CS101"),
            Professor("Dr. Beta", "beta@university.edu", "Associate Professor", "CS102"),
            Professor("Dr. Gamma", "gamma@university.edu", "Professor", "MATH101"),
            Professor("Dr. Delta", "delta@university.edu", "Assistant Professor", "PHYS101"),
            Professor("Dr. Epsilon", "epsilon@university.edu", "Professor", "ENG101")
        ]
        
        self.manager.courses.extend(courses)
        self.manager.professors.extend(professors)
    
    def _generate_sorting_dataset(self, num_records=1000):
        print(f"Generating {num_records} student records for sorting tests...")
        
        first_names = ["Alice", "Bob", "Charlie", "Diana", "Eve", "Frank", "Grace", "Henry", 
                      "Iris", "Jack", "Kate", "Liam", "Mia", "Noah", "Olivia", "Paul", 
                      "Quinn", "Ruby", "Sam", "Tina", "Uma", "Victor", "Wendy", "Xavier", "Yara", "Zoe"]
        
        last_names = ["Anderson", "Brown", "Clark", "Davis", "Evans", "Foster", "Green", 
                     "Harris", "Johnson", "King", "Lee", "Miller", "Nelson", "O'Connor", 
                     "Parker", "Quinn", "Roberts", "Smith", "Taylor", "Underwood", "Vance", "Wilson"]
        
        course_ids = ["CS101", "CS102", "MATH101", "PHYS101", "ENG101"]
        prof_ids = ["alpha@university.edu", "beta@university.edu", "gamma@university.edu", 
                   "delta@university.edu", "epsilon@university.edu"]
        grades = ["A+", "A", "A-", "B+", "B", "B-", "C+", "C", "C-", "D+", "D", "F"]
        
        start_time = time.time()
        
        for i in range(num_records):
            first_name = random.choice(first_names)
            last_name = random.choice(last_names)
            email = f"{first_name.lower()}.{last_name.lower()}{i+1:04d}@student.edu"
            course_id = random.choice(course_ids)
            prof_id = random.choice(prof_ids)
            grade = random.choice(grades)
            marks = random.randint(0, 100)
            
            self.manager.add_student(first_name, last_name, email, course_id, prof_id, grade, marks)
        
        end_time = time.time()
        generation_time = end_time - start_time
        
        print(f"Generated {num_records} records in {generation_time:.4f} seconds")
        return generation_time
    
    def test_sort_by_marks_ascending(self):
        print("\n=== Testing Sort by Marks (Ascending) ===")
        
        self._generate_sorting_dataset(1200)
        
        print(f"Total records to sort: {len(self.manager.students)}")
        
        start_time = time.time()
        sorted_students = sorted(self.manager.students, key=lambda s: s.marks)
        end_time = time.time()
        
        sort_time = end_time - start_time
        
        is_sorted = all(sorted_students[i].marks <= sorted_students[i+1].marks 
                       for i in range(len(sorted_students)-1))
        
        print(f"Sorting time (ascending by marks): {sort_time:.4f} seconds")
        print(f"Sorting rate: {len(sorted_students)/sort_time:.2f} records/second")
        print(f"Sort validation: {'Passed' if is_sorted else 'Failed'}")
        print(f"Marks range: {sorted_students[0].marks} to {sorted_students[-1].marks}")
        
        sample_indices = [0, len(sorted_students)//4, len(sorted_students)//2, 
                         3*len(sorted_students)//4, len(sorted_students)-1]
        print(f"Sample marks: {[sorted_students[i].marks for i in sample_indices]}")
        
        self.assertTrue(is_sorted)
    
    def test_sort_by_marks_descending(self):
        print("\n=== Testing Sort by Marks (Descending) ===")
        
        self._generate_sorting_dataset(1200)
        
        print(f"Total records to sort: {len(self.manager.students)}")
        
        start_time = time.time()
        sorted_students = sorted(self.manager.students, key=lambda s: s.marks, reverse=True)
        end_time = time.time()
        
        sort_time = end_time - start_time
        
        is_sorted = all(sorted_students[i].marks >= sorted_students[i+1].marks 
                       for i in range(len(sorted_students)-1))
        
        print(f"Sorting time (descending by marks): {sort_time:.4f} seconds")
        print(f"Sorting rate: {len(sorted_students)/sort_time:.2f} records/second")
        print(f"Sort validation: {'Passed' if is_sorted else 'Failed'}")
        print(f"Marks range: {sorted_students[0].marks} to {sorted_students[-1].marks}")
        
        sample_indices = [0, len(sorted_students)//4, len(sorted_students)//2, 
                         3*len(sorted_students)//4, len(sorted_students)-1]
        print(f"Sample marks: {[sorted_students[i].marks for i in sample_indices]}")
        
        self.assertTrue(is_sorted)
    
    def test_sort_by_email_ascending(self):
        print("\n=== Testing Sort by Email (Ascending) ===")
        
        self._generate_sorting_dataset(1000)
        
        print(f"Total records to sort: {len(self.manager.students)}")
        
        start_time = time.time()
        sorted_students = sorted(self.manager.students, key=lambda s: s.email_address)
        end_time = time.time()
        
        sort_time = end_time - start_time
        
        is_sorted = all(sorted_students[i].email_address <= sorted_students[i+1].email_address 
                       for i in range(len(sorted_students)-1))
        
        print(f"Sorting time (ascending by email): {sort_time:.4f} seconds")
        print(f"Sorting rate: {len(sorted_students)/sort_time:.2f} records/second")
        print(f"Sort validation: {'Passed' if is_sorted else 'Failed'}")
        
        sample_indices = [0, len(sorted_students)//4, len(sorted_students)//2, 
                         3*len(sorted_students)//4, len(sorted_students)-1]
        sample_emails = [sorted_students[i].email_address for i in sample_indices]
        print(f"Sample emails:")
        for i, email in enumerate(sample_emails):
            print(f"   {sample_indices[i]:4d}: {email}")
        
        self.assertTrue(is_sorted)
    

if __name__ == '__main__':
    unittest.main(verbosity=2)