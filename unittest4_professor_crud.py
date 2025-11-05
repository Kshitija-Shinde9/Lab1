import unittest
import os
import shutil
import time
import random
from checkmygrade_manager import CheckMyGradeManager
from professor import Professor
from course import Course
from student import Student

class TestProfessorCRUD(unittest.TestCase):
    
    def setUp(self):
        self.test_data_dir = "test_professor_crud_data"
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
        
        self._setup_test_courses()
        
    def tearDown(self):
        if os.path.exists(self.test_data_dir):
            shutil.rmtree(self.test_data_dir)
    
    def _setup_test_courses(self):
        courses = [
            Course("CS101", 3, "Programming", "Basic programming"),
            Course("CS102", 3, "Data Structures", "Advanced structures"),
            Course("MATH101", 4, "Calculus", "Mathematical analysis"),
            Course("PHYS101", 4, "Physics", "Classical mechanics"),
            Course("ENG101", 3, "English", "Composition skills"),
            Course("CHEM101", 4, "Chemistry", "General chemistry"),
            Course("BIO101", 4, "Biology", "Life sciences"),
            Course("HIST101", 3, "History", "World history"),
            Course("PSYC101", 3, "Psychology", "Introduction to psychology"),
            Course("ECON101", 3, "Economics", "Microeconomics")
        ]
        self.manager.courses.extend(courses)
        self.manager.save_all_data()
    
    def test_add_single_professor(self):
        print("\n=== Testing Single Professor Addition ===")
        
        initial_count = len(self.manager.professors)
        
        professor_data = ("Dr. Alice Johnson", "a.johnson@university.edu", "Professor", "CS101")
        
        start_time = time.time()
        success = self.manager.add_professor(*professor_data)
        end_time = time.time()
        
        add_time = end_time - start_time
        
        self.assertTrue(success)
        self.assertEqual(len(self.manager.professors), initial_count + 1)
        
        added_professor = self.manager.get_professor_by_email("a.johnson@university.edu")
        self.assertIsNotNone(added_professor)
        self.assertEqual(added_professor.name, "Dr. Alice Johnson")
        self.assertEqual(added_professor.rank, "Professor")
        self.assertEqual(added_professor.course_id, "CS101")
        
        print(f"Successfully added professor: {professor_data[0]}")
        print(f"Addition time: {add_time:.6f} seconds")
        print(f"Professor details:")
        print(f"   Name: {added_professor.name}")
        print(f"   Email: {added_professor.email_address}")
        print(f"   Rank: {added_professor.rank}")
        print(f"   Course: {added_professor.course_id}")
    
    def test_modify_professor_details(self):
        print("\n=== Testing Professor Modification ===")
        
        original_professor = ("Dr. Modify Test", "modify@university.edu", "Assistant Professor", "CS101")
        self.manager.add_professor(*original_professor)
        
        professor_to_modify = self.manager.get_professor_by_email("modify@university.edu")
        self.assertIsNotNone(professor_to_modify)
        
        print(f"Original professor: {professor_to_modify.name} ({professor_to_modify.rank})")
        
        start_time = time.time()
        
        professor_to_modify.name = "Dr. Modified Name"
        professor_to_modify.rank = "Associate Professor"
        professor_to_modify.course_id = "CS102"
        
        end_time = time.time()
        modify_time = end_time - start_time
        
        self.manager.save_all_data()
        
        modified_professor = self.manager.get_professor_by_email("modify@university.edu")
        
        print(f"Successfully modified professor")
        print(f"Modification time: {modify_time:.6f} seconds")
        print(f"Modified details:")
        print(f"   New name: {modified_professor.name}")
        print(f"   New rank: {modified_professor.rank}")
        print(f"   New course: {modified_professor.course_id}")
        
        self.assertEqual(modified_professor.name, "Dr. Modified Name")
        self.assertEqual(modified_professor.rank, "Associate Professor")
        self.assertEqual(modified_professor.course_id, "CS102")
    
    def test_delete_single_professor(self):
        print("\n=== Testing Single Professor Deletion ===")
        
        professor_data = ("Dr. Delete Me", "delete@university.edu", "Temporary Professor", "CS101")
        self.manager.add_professor(*professor_data)
        
        initial_count = len(self.manager.professors)
        
        professor_to_delete = self.manager.get_professor_by_email("delete@university.edu")
        self.assertIsNotNone(professor_to_delete)
        
        start_time = time.time()
        self.manager.professors.remove(professor_to_delete)
        end_time = time.time()
        
        delete_time = end_time - start_time
        final_count = len(self.manager.professors)
        
        deleted_professor = self.manager.get_professor_by_email("delete@university.edu")
        
        print(f"Successfully deleted professor: {professor_data[0]}")
        print(f"Deletion time: {delete_time:.6f} seconds")
        print(f"Professors before deletion: {initial_count}")
        print(f"Professors after deletion: {final_count}")
        
        self.assertIsNone(deleted_professor)
        self.assertEqual(final_count, initial_count - 1)
    
if __name__ == '__main__':
    unittest.main(verbosity=2)