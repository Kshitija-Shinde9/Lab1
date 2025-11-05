import unittest
import os
import shutil
import time
import random
from checkmygrade_manager import CheckMyGradeManager
from course import Course
from professor import Professor
from student import Student

class TestCourseCRUD(unittest.TestCase):
    
    def setUp(self):
        self.test_data_dir = "test_course_crud_data"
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
        
    def tearDown(self):
        if os.path.exists(self.test_data_dir):
            shutil.rmtree(self.test_data_dir)
    
    def test_add_single_course(self):
        print("\n=== Testing Single Course Addition ===")
        
        initial_count = len(self.manager.courses)
        
        course = Course("CS101", 3, "Introduction to Programming", "Basic programming concepts")
        
        start_time = time.time()
        success = self.manager.add_course(course.course_id, course.credits, 
                                        course.course_name, course.description)
        end_time = time.time()
        
        add_time = end_time - start_time
        
        self.assertTrue(success)
        self.assertEqual(len(self.manager.courses), initial_count + 1)
        
        added_course = self.manager.get_course_by_id("CS101")
        self.assertIsNotNone(added_course)
        self.assertEqual(added_course.course_name, "Introduction to Programming")
        self.assertEqual(added_course.credits, 3)
        
        print(f"Successfully added course: {course.course_name}")
        print(f"Addition time: {add_time:.6f} seconds")
        print(f"Course ID: {added_course.course_id}")
        print(f"Credit Hours: {added_course.credits}")
    
    def test_modify_course_details(self):
        print("\n=== Testing Course Modification ===")
        
        original_course = Course("CS101", 3, "Intro to Programming", "Basic concepts")
        self.manager.add_course(original_course.course_id, original_course.credits,
                              original_course.course_name, original_course.description)
        
        course_to_modify = self.manager.get_course_by_id("CS101")
        self.assertIsNotNone(course_to_modify)
        
        print(f"Original course: {course_to_modify.course_name} ({course_to_modify.credits} credits)")
        
        start_time = time.time()
        
        course_to_modify.course_name = "Advanced Programming Fundamentals"
        course_to_modify.credits = 4
        course_to_modify.description = "Comprehensive programming concepts with advanced topics"
        
        end_time = time.time()
        modify_time = end_time - start_time
        
        self.manager.save_all_data()
        
        modified_course = self.manager.get_course_by_id("CS101")
        
        print(f"Successfully modified course")
        print(f"Modification time: {modify_time:.6f} seconds")
        print(f"New name: {modified_course.course_name}")
        print(f"New credits: {modified_course.credits}")
        print(f"New description: {modified_course.description}")
        
        self.assertEqual(modified_course.course_name, "Advanced Programming Fundamentals")
        self.assertEqual(modified_course.credits, 4)
    
    def test_delete_single_course(self):
        print("\n=== Testing Single Course Deletion ===")
        
        course = Course("DELETE_ME", 3, "Temporary Course", "This will be deleted")
        self.manager.add_course(course.course_id, course.credits,
                              course.course_name, course.description)
        
        initial_count = len(self.manager.courses)
        
        course_to_delete = self.manager.get_course_by_id("DELETE_ME")
        self.assertIsNotNone(course_to_delete)
        
        start_time = time.time()
        self.manager.courses.remove(course_to_delete)
        end_time = time.time()
        
        delete_time = end_time - start_time
        final_count = len(self.manager.courses)
        
        deleted_course = self.manager.get_course_by_id("DELETE_ME")
        
        print(f"Successfully deleted course: {course.course_name}")
        print(f"Deletion time: {delete_time:.6f} seconds")
        print(f"Courses before deletion: {initial_count}")
        print(f"Courses after deletion: {final_count}")
        
        self.assertIsNone(deleted_course)
        self.assertEqual(final_count, initial_count - 1)
    
if __name__ == '__main__':
    unittest.main(verbosity=2)