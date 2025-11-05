import os
import sys
from checkmygrade_manager import CheckMyGradeManager
from statistics_manager import StatisticsManager

class CheckMyGradeApp:
    
    def __init__(self):
        self.manager = CheckMyGradeManager()
        self.stats_manager = StatisticsManager(self.manager)
        self.current_user = None
        self.current_user_object = None
        self.current_user_role = None
    
    def clear_screen(self):
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def print_header(self):
        print("=" * 60)
        print("           CHECKMYGRADE APPLICATION")
        print("=" * 60)
        print()
    
    def print_menu(self, title, options):
        print(f"\n{title}")
        print("-" * len(title))
        for i, option in enumerate(options, 1):
            print(f"{i}. {option}")
        print("0. Back/Exit")
        print()
    
    def get_user_choice(self, max_option):
        while True:
            try:
                choice = int(input("Enter your choice: "))
                if 0 <= choice <= max_option:
                    return choice
                else:
                    print(f"Please enter a number between 0 and {max_option}")
            except ValueError:
                print("Please enter a valid number")
    
    def login_menu(self):
        self.clear_screen()
        self.print_header()
        print("LOGIN REQUIRED")
        print("-" * 14)
        
        email = input("Enter email: ").strip()
        password = input("Enter password: ").strip()
        
        for user in self.manager.login_users:
            if user.verify_credentials(email, password):
                self.current_user = email
                self.current_user_object = user
                self.current_user_role = user.role
                print(f"\nWelcome, {email}! (Role: {user.role})")
                input("Press Enter to continue...")
                return True
        
        print("\nInvalid credentials!")
        input("Press Enter to try again...")
        return False
    
    def main_menu(self):
        while True:
            self.clear_screen()
            self.print_header()
            print(f"Welcome, {self.current_user} (Role: {self.current_user_role})")
            
            logout = False
            if self.current_user_role == "ADMIN":
                logout = self.admin_menu()
            elif self.current_user_role == "STUDENT":
                logout = self.student_main_menu()
            elif self.current_user_role == "PROFESSOR":
                logout = self.professor_main_menu()
            else:
                print("Unknown role. Logging out...")
                logout = True
            
            if logout:
                self.current_user = None
                self.current_user_object = None
                self.current_user_role = None
                return
    
    def admin_menu(self):
        options = [
            "Student Management",
            "Professor Management",
            "Logout"
        ]
        
        self.print_menu("ADMIN MENU", options)
        choice = self.get_user_choice(len(options))
        
        if choice == 0:
            print("Thank you for using CheckMyGrade!")
            sys.exit(0)
        elif choice == 1:
            self.student_menu()
        elif choice == 2:
            self.professor_menu()
        elif choice == 3:
            return True
        
        return False
    
    def student_main_menu(self):
        options = [
            "Get grades/marks by course",
            "Get report of all grades",
            "Change Password",
            "Logout"
        ]
        
        self.print_menu("STUDENT MENU", options)
        choice = self.get_user_choice(len(options))
        
        if choice == 0:
            print("Thank you for using CheckMyGrade!")
            sys.exit(0)
        elif choice == 1:
            self.get_student_grades_by_course()
        elif choice == 2:
            self.get_student_all_grades_report()
        elif choice == 3:
            self.change_password()
        elif choice == 4:
            return True
        
        return False
    
    def professor_main_menu(self):
        options = [
            "Give marks",
            "Get course info",
            "Create report",
            "Sort students by name",
            "Sort students by marks (ascending)",
            "Sort students by marks (descending)",
            "Search student by email",
            "Change Password",
            "Logout"
        ]
        
        self.print_menu("PROFESSOR MENU", options)
        choice = self.get_user_choice(len(options))
        
        if choice == 0:
            print("Thank you for using CheckMyGrade!")
            sys.exit(0)
        elif choice == 1:
            self.professor_give_marks()
        elif choice == 2:
            self.professor_view_course_students()
        elif choice == 3:
            self.professor_create_reports()
        elif choice == 4:
            self.professor_sort_students()
        elif choice == 5:
            self.professor_sort_students_by_marks_ascending()
        elif choice == 6:
            self.professor_sort_students_by_marks_descending()
        elif choice == 7:
            self.professor_search_student_by_email()
        elif choice == 8:
            self.change_password()
        elif choice == 9:
            return True
        
        return False
    
    def get_student_grades_by_course(self):
        print("\nGET GRADES BY COURSE")
        print("-" * 20)
        
        student_records = [s for s in self.manager.students if s.email_address == self.current_user]
        
        if not student_records:
            print("No academic records found for your account.")
            input("Press Enter to continue...")
            return
        
        available_courses = set()
        for student in student_records:
            available_courses.add(student.course_id)
        
        print("Your enrolled courses:")
        print("-" * 22)
        for course_id in sorted(available_courses):
            course = self.manager.get_course_by_id(course_id)
            course_name = course.course_name if course else "Unknown Course"
            print(f"  - {course_id}: {course_name}")
        
        print()
        course_id_input = input("Enter Course ID to view grades: ").strip()
        
        if not course_id_input:
            print("No course ID entered.")
            input("Press Enter to continue...")
            return
        
        course_records = [s for s in student_records if s.course_id == course_id_input]
        
        if not course_records:
            print(f"No records found for course: {course_id_input}")
            print("Please check the course ID and try again.")
            input("Press Enter to continue...")
            return
        
        course = self.manager.get_course_by_id(course_id_input)
        course_name = course.course_name if course else "Unknown Course"
        
        print(f"\nGrades for Course: {course_name} ({course_id_input})")
        print("=" * 50)
        
        for i, record in enumerate(course_records, 1):
            print(f"\nRecord {i}:")
            print(f"  Student: {record.get_full_name()}")
            print(f"  Grade: {record.grades}")
            print(f"  Marks: {record.marks}")
        
        if len(course_records) > 1:
            total_marks = sum(record.marks for record in course_records)
            average_marks = total_marks / len(course_records)
            print(f"\nSummary:")
            print(f"  Total Records: {len(course_records)}")
            print(f"  Average Marks: {average_marks:.2f}")
        
        input("\nPress Enter to continue...")
    
    def get_student_all_grades_report(self):
        print("\nALL GRADES REPORT")
        print("-" * 17)
        
        student_records = [s for s in self.manager.students if s.email_address == self.current_user]
        
        if not student_records:
            print("No academic records found for your account.")
            input("Press Enter to continue...")
            return
        
        print(f"Academic Report for: {student_records[0].get_full_name()}")
        print("=" * 50)
        
        total_marks = 0
        total_courses = len(student_records)
        
        for i, student in enumerate(student_records, 1):
            course = self.manager.get_course_by_id(student.course_id)
            course_name = course.course_name if course else "Unknown Course"
            
            print(f"\n{i}. Course: {course_name}")
            print(f"   Course ID: {student.course_id}")
            print(f"   Grade: {student.grades}")
            print(f"   Marks: {student.marks}")
            
            total_marks += student.marks
        
        if total_courses > 0:
            average_marks = total_marks / total_courses
            print(f"\nSUMMARY:")
            print(f"Total Courses: {total_courses}")
            print(f"Total Marks: {total_marks}")
            print(f"Average Marks: {average_marks:.2f}")
        
        input("\nPress Enter to continue...")
    
    def professor_marks_management(self):
        while True:
            self.clear_screen()
            self.print_header()
            
            options = [
                "Give Marks to Student",
                "Update Student Marks",
                "View Students in My Courses"
            ]
            
            self.print_menu("MARKS MANAGEMENT", options)
            choice = self.get_user_choice(len(options))
            
            if choice == 0:
                break
            elif choice == 1:
                self.professor_give_marks()
            elif choice == 2:
                self.professor_update_marks()
            elif choice == 3:
                self.professor_view_course_students()
    
    def get_professor_courses(self):
        professor_courses = []
        
        for professor in self.manager.professors:
            if professor.email_address == self.current_user:
                if professor.course_id not in professor_courses:
                    professor_courses.append(professor.course_id)
        
        return professor_courses
    
    def professor_give_marks(self):
        print("\nGIVE MARKS TO STUDENT")
        print("-" * 21)
        
        professor_courses = self.get_professor_courses()
        if not professor_courses:
            print("No courses assigned to you.")
            input("Press Enter to continue...")
            return
        
        print("Your assigned courses:")
        for course_id in professor_courses:
            course = self.manager.get_course_by_id(course_id)
            course_name = course.course_name if course else "Unknown Course"
            print(f"  - {course_id}: {course_name}")
        
        while True:
            student_email = input("\nEnter student email: ").strip()
            
            if not student_email or "@" not in student_email:
                print("Please enter a valid email address!")
                continue
            
            student_login = None
            for user in self.manager.login_users:
                if user.email_id == student_email and user.role == "STUDENT":
                    student_login = user
                    break
            
            if not student_login:
                print(f"Student '{student_email}' does not exist in the system!")
                print("   Students must be registered before receiving marks.")
                continue
            
            break
        
        while True:
            course_id = input("Enter course ID: ").strip().upper()
            
            if course_id not in professor_courses:
                print(f"You are not authorized to give marks for course '{course_id}'.")
                print(f"   Your assigned courses: {', '.join(professor_courses)}")
                continue
            
            break
        
        student_enrollment = None
        for student in self.manager.students:
            if student.email_address == student_email and student.course_id == course_id and student.prof_id == self.current_user:
                student_enrollment = student
                break
        
        if not student_enrollment:
            print(f"Student '{student_email}' is not assigned to you in course '{course_id}'!")
            print("   You can only give marks to students assigned to you.")
            
            student_courses = []
            for student in self.manager.students:
                if student.email_address == student_email and student.prof_id == self.current_user:
                    student_courses.append(student.course_id)
            
            if student_courses:
                print(f"   Student is enrolled in: {', '.join(set(student_courses))}")
            
            input("Press Enter to continue...")
            return
        
        while True:
            try:
                marks = int(input("Enter marks (0-100): "))
                if 0 <= marks <= 100:
                    break
                else:
                    print("Marks must be between 0 and 100!")
            except ValueError:
                print("Please enter a valid number!")
        
        grade = self.marks_to_grade(marks)
        
        if self.manager.modify_student(student_email, course_id=course_id, grades=grade, marks=marks):
            print(f"\nMarks updated successfully!")
            print(f"   Student: {student_email}")
            print(f"   Course: {course_id}")
            print(f"   Marks: {marks}")
            print(f"   Grade: {grade}")
        else:
            print("\nFailed to update marks!")
        
        input("Press Enter to continue...")
    
    def professor_update_marks(self):
        print("\nUPDATE STUDENT MARKS")
        print("-" * 20)
        
        professor_courses = self.get_professor_courses()
        if not professor_courses:
            print("No courses assigned to you.")
            input("Press Enter to continue...")
            return
        
        student_email = input("Enter student email: ").strip()
        student = self.manager.get_student_by_email(student_email)
        
        if not student:
            print("Student not found!")
            input("Press Enter to continue...")
            return
        
        if student.course_id not in professor_courses or student.prof_id != self.current_user:
            print("This student is not assigned to you.")
            input("Press Enter to continue...")
            return
        
        print(f"\nCurrent student details:")
        print(f"Name: {student.get_full_name()}")
        print(f"Course: {student.course_id}")
        print(f"Current Grade: {student.grades}")
        print(f"Current Marks: {student.marks}")
        
        try:
            new_marks = int(input("\nEnter new marks (0-100): "))
        except ValueError:
            print("Invalid marks.")
            input("Press Enter to continue...")
            return
        
        new_grade = self.marks_to_grade(new_marks)
        
        if self.manager.modify_student(student_email, grades=new_grade, marks=new_marks):
            print(f"\nMarks updated successfully!")
            print(f"New: {new_marks} marks, {new_grade} grade")
        else:
            print("\nFailed to update marks!")
        
        input("Press Enter to continue...")
    
    def professor_view_course_students(self):
        print("\nSTUDENTS IN MY COURSES")
        print("-" * 22)
        
        professor_courses = self.get_professor_courses()
        if not professor_courses:
            print("No courses assigned to you.")
            input("Press Enter to continue...")
            return
        
        print(f"Your assigned courses: {', '.join(professor_courses)}")
        print("=" * 50)
        
        total_students = 0
        
        for course_id in professor_courses:
            course = self.manager.get_course_by_id(course_id)
            course_name = course.course_name if course else "Unknown Course"
            
            print(f"\nCourse: {course_name} ({course_id})")
            print("-" * 40)
            
            course_students = []
            for student in self.manager.students:
                if student.course_id == course_id and student.prof_id == self.current_user:
                    course_students.append(student)
            
            if not course_students:
                print("   No students enrolled in this course.")
            else:
                for i, student in enumerate(course_students, 1):
                    total_students += 1
                    print(f"   {i}. {student.get_full_name()}")
                    print(f"      Email: {student.email_address}")
                    print(f"      Grade: {student.grades} | Marks: {student.marks}")
                    print()
        
        print("=" * 50)
        print(f"Total students in your courses: {total_students}")
        
        other_students = []
        for student in self.manager.students:
            if student.course_id not in professor_courses:
                other_students.append(f"{student.get_full_name()} ({student.course_id})")
        
        if other_students:
            print(f"\nStudents in other courses (not shown): {len(other_students)}")
        
        input("\nPress Enter to continue...")
    
    def marks_to_grade(self, marks):
        if marks >= 95:
            return "A+"
        elif marks >= 90:
            return "A"
        elif marks >= 85:
            return "A-"
        elif marks >= 80:
            return "B+"
        elif marks >= 75:
            return "B"
        elif marks >= 70:
            return "B-"
        elif marks >= 65:
            return "C+"
        elif marks >= 60:
            return "C"
        elif marks >= 55:
            return "C-"
        elif marks >= 50:
            return "D+"
        elif marks >= 45:
            return "D"
        else:
            return "F"
    
    def professor_course_management(self):
        while True:
            self.clear_screen()
            self.print_header()
            
            options = [
                "Add Course",
                "Delete Course", 
                "Modify Course",
                "View All Courses"
            ]
            
            self.print_menu("COURSE MANAGEMENT", options)
            choice = self.get_user_choice(len(options))
            
            if choice == 0:
                break
            elif choice == 1:
                self.professor_add_course()
            elif choice == 2:
                self.professor_delete_course()
            elif choice == 3:
                self.professor_modify_course()
            elif choice == 4:
                self.professor_view_all_courses()
    
    def professor_add_course(self):
        print("\nADD NEW COURSE")
        print("-" * 14)
        
        course_id = input("Course ID: ").strip()
        course_name = input("Course Name: ").strip()
        description = input("Description: ").strip()
        
        try:
            credits = int(input("Credits: "))
        except ValueError:
            credits = 0
        
        if self.manager.add_course(course_id, credits, course_name, description):
            print(f"\nCourse {course_name} added successfully!")
        else:
            print("\nFailed to add course!")
        
        input("Press Enter to continue...")
    
    def professor_delete_course(self):
        print("\nDELETE COURSE")
        print("-" * 13)
        
        print("Available courses:")
        if not self.manager.courses:
            print("No courses found!")
            input("Press Enter to continue...")
            return
        
        for i, course in enumerate(self.manager.courses, 1):
            print(f"{i}. {course.course_id}: {course.course_name}")
        
        course_id = input("\nEnter course ID to delete: ").strip()
        
        if self.manager.delete_course(course_id):
            print(f"\nCourse {course_id} deleted successfully!")
        else:
            print(f"\nCourse {course_id} not found!")
        
        input("Press Enter to continue...")
    
    def professor_modify_course(self):
        print("\nMODIFY COURSE")
        print("-" * 13)
        
        print("Available courses:")
        if not self.manager.courses:
            print("No courses found!")
            input("Press Enter to continue...")
            return
        
        for i, course in enumerate(self.manager.courses, 1):
            print(f"{i}. {course.course_id}: {course.course_name}")
        
        course_id = input("\nEnter course ID to modify: ").strip()
        course = self.manager.get_course_by_id(course_id)
        
        if not course:
            print(f"\nCourse {course_id} not found!")
            input("Press Enter to continue...")
            return
        
        print(f"\nCurrent details: {course}")
        print("\nEnter new values (press Enter to keep current value):")
        
        modifications = {}
        
        new_course_name = input(f"Course Name ({course.course_name}): ").strip()
        if new_course_name:
            modifications['course_name'] = new_course_name
        
        new_description = input(f"Description ({course.description}): ").strip()
        if new_description:
            modifications['description'] = new_description
        
        new_credits = input(f"Credits ({course.credits}): ").strip()
        if new_credits:
            try:
                modifications['credits'] = int(new_credits)
            except ValueError:
                pass
        
        if modifications:
            if self.manager.modify_course(course_id, **modifications):
                print("\nCourse modified successfully!")
            else:
                print("\nFailed to modify course!")
        else:
            print("\nNo changes made!")
        
        input("Press Enter to continue...")
    
    def professor_view_all_courses(self):
        print("\nALL COURSES")
        print("-" * 11)
        
        if not self.manager.courses:
            print("No courses found!")
        else:
            for i, course in enumerate(self.manager.courses, 1):
                print(f"{i}. {course}")
                enrollment_count = len([s for s in self.manager.students if s.course_id == course.course_id])
                print(f"   Enrolled Students: {enrollment_count}")
        
        input("\nPress Enter to continue...")
    
    def professor_create_reports(self):
        while True:
            self.clear_screen()
            self.print_header()
            
            options = [
                "Course Report (Average & Median Scores)",
                "Student Report by Student ID"
            ]
            
            self.print_menu("CREATE REPORTS", options)
            choice = self.get_user_choice(len(options))
            
            if choice == 0:
                break
            elif choice == 1:
                self.professor_course_report()
            elif choice == 2:
                self.professor_student_report()
    
    def professor_course_report(self):
        print("\nCOURSE REPORT")
        print("-" * 13)
        
        professor_courses = self.get_professor_courses()
        if not professor_courses:
            print("No courses assigned to you.")
            input("Press Enter to continue...")
            return
        
        print("Your assigned courses:")
        for i, course_id in enumerate(professor_courses, 1):
            course = self.manager.get_course_by_id(course_id)
            course_name = course.course_name if course else "Unknown Course"
            print(f"{i}. {course_id}: {course_name}")
        
        course_id = input("\nEnter course ID for report: ").strip().upper()
        
        if course_id not in professor_courses:
            print(f"\nYou are not authorized to generate reports for course '{course_id}'.")
            print(f"Your assigned courses: {', '.join(professor_courses)}")
            input("Press Enter to continue...")
            return
        
        course = self.manager.get_course_by_id(course_id)
        if not course:
            print(f"\nCourse {course_id} not found!")
            input("Press Enter to continue...")
            return
        
        course_students = [s for s in self.manager.students if s.course_id == course_id and s.prof_id == self.current_user]
        
        if not course_students:
            print(f"\nNo students enrolled in course {course_id}")
            input("Press Enter to continue...")
            return
        
        marks_list = [student.marks for student in course_students]
        total_students = len(course_students)
        average_score = sum(marks_list) / total_students
        
        sorted_marks = sorted(marks_list)
        if total_students % 2 == 0:
            median_score = (sorted_marks[total_students//2 - 1] + sorted_marks[total_students//2]) / 2
        else:
            median_score = sorted_marks[total_students//2]
        
        grade_count = {}
        for student in course_students:
            grade = student.grades
            grade_count[grade] = grade_count.get(grade, 0) + 1
        
        print(f"\n" + "=" * 50)
        print(f"COURSE REPORT: {course.course_name} ({course_id})")
        print("=" * 50)
        print(f"Course Description: {course.description}")
        print(f"Credits: {course.credits}")
        print(f"\nSTATISTICS:")
        print(f"Total Students: {total_students}")
        print(f"Average Score: {average_score:.2f}")
        print(f"Median Score: {median_score:.2f}")
        print(f"Highest Score: {max(marks_list)}")
        print(f"Lowest Score: {min(marks_list)}")
        
        input("\nPress Enter to continue...")
    
    def professor_student_report(self):
        print("\nSTUDENT REPORT")
        print("-" * 14)
        
        student_email = input("Enter student email: ").strip()
        student = self.manager.get_student_by_email(student_email)
        
        if not student:
            print("Student not found!")
            input("Press Enter to continue...")
            return
        
        student_records = [s for s in self.manager.students if s.email_address == student_email and s.prof_id == self.current_user]
        
        if not student_records:
            print("Student not found in your assigned courses!")
            print("You can only generate reports for students assigned to you.")
            input("Press Enter to continue...")
            return
        
        print(f"\n" + "=" * 50)
        print(f"STUDENT REPORT: {student.get_full_name()}")
        print("=" * 50)
        print(f"Email: {student.email_address}")
        
        total_marks = 0
        total_courses = len(student_records)
        
        print(f"\nACADEMIC RECORDS:")
        print("-" * 20)
        
        for i, record in enumerate(student_records, 1):
            course = self.manager.get_course_by_id(record.course_id)
            course_name = course.course_name if course else "Unknown Course"
            
            print(f"{i}. Course: {course_name} ({record.course_id})")
            print(f"   Grade: {record.grades}")
            print(f"   Marks: {record.marks}")
            
            course_students = [s for s in self.manager.students if s.course_id == record.course_id and s.prof_id == self.current_user]
            if len(course_students) > 1:
                course_avg = sum(s.marks for s in course_students) / len(course_students)
                print(f"   Course Average (Your Section): {course_avg:.2f}")
                
                sorted_students = sorted(course_students, key=lambda s: s.marks, reverse=True)
                rank = next((i for i, s in enumerate(sorted_students, 1) if s.email_address == student_email), len(course_students))
                print(f"   Rank in Your Section: {rank}/{len(course_students)}")
            
            print()
            total_marks += record.marks
        
        if total_courses > 0:
            overall_average = total_marks / total_courses
            print(f"OVERALL SUMMARY:")
            print(f"Total Courses: {total_courses}")
            print(f"Total Marks: {total_marks}")
            print(f"Overall Average: {overall_average:.2f}")
            print(f"Overall Grade: {self.marks_to_grade(int(overall_average))}")
        
        input("\nPress Enter to continue...")
    
    def professor_sort_students(self):
        print("\nSORT STUDENTS BY EMAIL")
        print("-" * 22)
        
        professor_courses = self.get_professor_courses()
        if not professor_courses:
            print("No courses assigned to you.")
            input("Press Enter to continue...")
            return
        
        print("Your assigned courses:")
        for i, course_id in enumerate(professor_courses, 1):
            course = self.manager.get_course_by_id(course_id)
            course_name = course.course_name if course else "Unknown Course"
            print(f"{i}. {course_id}: {course_name}")
        
        professor_students = []
        for course_id in professor_courses:
            course_students = [s for s in self.manager.students if s.course_id == course_id and s.prof_id == self.current_user]
            professor_students.extend(course_students)
        
        if not professor_students:
            print("\nNo students found in your courses.")
            input("Press Enter to continue...")
            return
        
        sorted_students = sorted(professor_students, key=lambda s: s.email_address.lower())
        
        print(f"\nSTUDENTS SORTED BY EMAIL ADDRESS:")
        print("=" * 95)
        print(f"{'No.':<4} {'Email Address':<30} {'Name':<20} {'Course':<8} {'Professor':<20} {'Grade':<5} {'Marks'}")
        print("-" * 95)
        
        for i, student in enumerate(sorted_students, 1):
            course = self.manager.get_course_by_id(student.course_id)
            course_name = course.course_name if course else "Unknown"
            prof_id = getattr(student, 'prof_id', 'TBD')
            
            print(f"{i:<4} {student.email_address:<30} {student.get_full_name():<20} {student.course_id:<8} {prof_id:<20} {student.grades:<5} {student.marks}")
        
        print(f"\nTotal students in your courses: {len(sorted_students)}")
        
        course_summary = {}
        for student in sorted_students:
            if student.course_id not in course_summary:
                course_summary[student.course_id] = []
            course_summary[student.course_id].append(student)
        
        print(f"\nSUMMARY BY COURSE:")
        print("-" * 20)
        for course_id, students in course_summary.items():
            course = self.manager.get_course_by_id(course_id)
            course_name = course.course_name if course else "Unknown Course"
            print(f"{course_name} ({course_id}): {len(students)} students")
        
        input("\nPress Enter to continue...")
    
    def professor_sort_students_by_marks_ascending(self):
        print("\nSORT STUDENTS BY MARKS (ASCENDING)")
        print("-" * 34)
        
        professor_courses = self.get_professor_courses()
        if not professor_courses:
            print("No courses assigned to you.")
            input("Press Enter to continue...")
            return
        
        print("Your assigned courses:")
        for i, course_id in enumerate(professor_courses, 1):
            course = self.manager.get_course_by_id(course_id)
            course_name = course.course_name if course else "Unknown Course"
            print(f"{i}. {course_id}: {course_name}")
        
        professor_students = []
        for course_id in professor_courses:
            course_students = [s for s in self.manager.students if s.course_id == course_id and s.prof_id == self.current_user]
            professor_students.extend(course_students)
        
        if not professor_students:
            print("\nNo students found in your courses.")
            input("Press Enter to continue...")
            return
        
        sorted_students = sorted(professor_students, key=lambda s: s.marks)
        
        print(f"\nSTUDENTS SORTED BY MARKS (ASCENDING):")
        print("=" * 95)
        print(f"{'No.':<4} {'Email Address':<30} {'Name':<20} {'Course':<8} {'Professor':<20} {'Grade':<5} {'Marks'}")
        print("-" * 95)
        
        for i, student in enumerate(sorted_students, 1):
            course = self.manager.get_course_by_id(student.course_id)
            course_name = course.course_name if course else "Unknown"
            prof_id = getattr(student, 'prof_id', 'TBD')
            
            print(f"{i:<4} {student.email_address:<30} {student.get_full_name():<20} {student.course_id:<8} {prof_id:<20} {student.grades:<5} {student.marks}")
        
        print(f"\nTotal students in your courses: {len(sorted_students)}")
        
        course_summary = {}
        for student in sorted_students:
            if student.course_id not in course_summary:
                course_summary[student.course_id] = []
            course_summary[student.course_id].append(student)
        
        print(f"\nSUMMARY BY COURSE:")
        print("-" * 20)
        for course_id, students in course_summary.items():
            course = self.manager.get_course_by_id(course_id)
            course_name = course.course_name if course else "Unknown Course"
            print(f"{course_name} ({course_id}): {len(students)} students")
        
        input("\nPress Enter to continue...")
    
    def professor_sort_students_by_marks_descending(self):
        print("\nSORT STUDENTS BY MARKS (DESCENDING)")
        print("-" * 35)
        
        professor_courses = self.get_professor_courses()
        if not professor_courses:
            print("No courses assigned to you.")
            input("Press Enter to continue...")
            return
        
        print("Your assigned courses:")
        for i, course_id in enumerate(professor_courses, 1):
            course = self.manager.get_course_by_id(course_id)
            course_name = course.course_name if course else "Unknown Course"
            print(f"{i}. {course_id}: {course_name}")
        
        professor_students = []
        for course_id in professor_courses:
            course_students = [s for s in self.manager.students if s.course_id == course_id and s.prof_id == self.current_user]
            professor_students.extend(course_students)
        
        if not professor_students:
            print("\nNo students found in your courses.")
            input("Press Enter to continue...")
            return
        
        sorted_students = sorted(professor_students, key=lambda s: s.marks, reverse=True)
        
        print(f"\nSTUDENTS SORTED BY MARKS (DESCENDING):")
        print("=" * 95)
        print(f"{'No.':<4} {'Email Address':<30} {'Name':<20} {'Course':<8} {'Professor':<20} {'Grade':<5} {'Marks'}")
        print("-" * 95)
        
        for i, student in enumerate(sorted_students, 1):
            course = self.manager.get_course_by_id(student.course_id)
            course_name = course.course_name if course else "Unknown"
            prof_id = getattr(student, 'prof_id', 'TBD')
            
            print(f"{i:<4} {student.email_address:<30} {student.get_full_name():<20} {student.course_id:<8} {prof_id:<20} {student.grades:<5} {student.marks}")
        
        print(f"\nTotal students in your courses: {len(sorted_students)}")
        
        course_summary = {}
        for student in sorted_students:
            if student.course_id not in course_summary:
                course_summary[student.course_id] = []
            course_summary[student.course_id].append(student)
        
        print(f"\nSUMMARY BY COURSE:")
        print("-" * 20)
        for course_id, students in course_summary.items():
            course = self.manager.get_course_by_id(course_id)
            course_name = course.course_name if course else "Unknown Course"
            print(f"{course_name} ({course_id}): {len(students)} students")
        
        input("\nPress Enter to continue...")
    
    def professor_search_student_by_email(self):
        import time
        
        print("\nSEARCH STUDENT BY EMAIL")
        print("-" * 23)
        
        professor_courses = self.get_professor_courses()
        if not professor_courses:
            print("No courses assigned to you.")
            input("Press Enter to continue...")
            return
        
        search_email = input("Enter student email to search: ").strip()
        if not search_email:
            print("Search email cannot be empty.")
            input("Press Enter to continue...")
            return
        
        search_email_lower = search_email.lower()
        
        professor_students = []
        for course_id in professor_courses:
            course_students = [s for s in self.manager.students if s.course_id == course_id and s.prof_id == self.current_user]
            professor_students.extend(course_students)
        
        if not professor_students:
            print("\nNo students found in your courses.")
            input("Press Enter to continue...")
            return
        
        print(f"\nSearching for '{search_email}' in {len(professor_students)} students...")
        
        start_time = time.time()
        
        matching_students = []
        for student in professor_students:
            student_email = student.email_address.lower()
            
            if (search_email_lower in student_email or 
                student_email.startswith(search_email_lower) or
                student_email == search_email_lower):
                matching_students.append(student)
        
        end_time = time.time()
        search_time = end_time - start_time
        
        print(f"\nSEARCH RESULTS:")
        print("=" * 50)
        print(f"Search completed in {search_time:.6f} seconds")
        print(f"Found {len(matching_students)} matching student(s)")
        print("=" * 50)
        
        if matching_students:
            print(f"\n{'No.':<4} {'Email Address':<30} {'Name':<20} {'Course':<8} {'Grade':<5} {'Marks'}")
            print("-" * 75)
            
            for i, student in enumerate(matching_students, 1):
                print(f"{i:<4} {student.email_address:<30} {student.get_full_name():<20} {student.course_id:<8} {student.grades:<5} {student.marks}")
            
            print(f"\nSearch Statistics:")
            print(f"- Total students searched: {len(professor_students)}")
            print(f"- Matches found: {len(matching_students)}")
            print(f"- Search time: {search_time:.6f} seconds")
            print(f"- Search rate: {len(professor_students)/search_time:.2f} students/second")
            
            if len(matching_students) > 1:
                print(f"\nTop performing student:")
                top_student = max(matching_students, key=lambda s: s.marks)
                print(f"  {top_student.get_full_name()} - {top_student.grades} ({top_student.marks} marks)")
        else:
            print(f"\nNo students found matching '{search_email}'")
            print("\nSearch suggestions:")
            print("- Try searching with just the username part (before @)")
            print("- Check spelling of the email address")
            print("- Use partial email addresses")
        
        input("\nPress Enter to continue...")
    
    def student_menu(self):
        while True:
            self.clear_screen()
            self.print_header()
            
            options = [
                "Add Student",
                "Delete Student",
                "Modify Student",
                "View All Students"
            ]
            
            self.print_menu("STUDENT MANAGEMENT", options)
            choice = self.get_user_choice(len(options))
            
            if choice == 0:
                break
            elif choice == 1:
                self.add_student()
            elif choice == 2:
                self.delete_student()
            elif choice == 3:
                self.modify_student()
            elif choice == 4:
                self.view_all_students()
    
    def add_student(self):
        print("\nADD NEW STUDENT")
        print("-" * 15)
        
        first_name = input("First Name: ").strip()
        last_name = input("Last Name: ").strip()
        email = input("Email Address: ").strip()
        course_id = input("Course ID: ").strip()
        grades = input("Grade (optional): ").strip()
        
        try:
            marks = int(input("Marks (0-100): "))
        except ValueError:
            marks = 0
        
        if self.manager.add_student(first_name, last_name, email, course_id, grades, marks):
            print(f"\nStudent {first_name} {last_name} added successfully!")
        else:
            print("\nFailed to add student!")
        
        input("Press Enter to continue...")
    
    def delete_student(self):
        print("\nDELETE STUDENT")
        print("-" * 14)
        
        email = input("Enter student email to delete: ").strip()
        
        if self.manager.delete_student(email):
            print(f"\nStudent with email {email} deleted successfully!")
        else:
            print(f"\nStudent with email {email} not found!")
        
        input("Press Enter to continue...")
    
    def modify_student(self):
        print("\nMODIFY STUDENT")
        print("-" * 14)
        
        email = input("Enter student email to modify: ").strip()
        student = self.manager.get_student_by_email(email)
        
        if not student:
            print(f"\nStudent with email {email} not found!")
            input("Press Enter to continue...")
            return
        
        print(f"\nCurrent details: {student}")
        print("\nEnter new values (press Enter to keep current value):")
        
        modifications = {}
        
        new_first_name = input(f"First Name ({student.first_name}): ").strip()
        if new_first_name:
            modifications['first_name'] = new_first_name
        
        new_last_name = input(f"Last Name ({student.last_name}): ").strip()
        if new_last_name:
            modifications['last_name'] = new_last_name
        
        new_course_id = input(f"Course ID ({student.course_id}): ").strip()
        if new_course_id:
            modifications['course_id'] = new_course_id
        
        new_grades = input(f"Grade ({student.grades}): ").strip()
        if new_grades:
            modifications['grades'] = new_grades
        
        new_marks = input(f"Marks ({student.marks}): ").strip()
        if new_marks:
            try:
                modifications['marks'] = int(new_marks)
            except ValueError:
                pass
        
        if modifications:
            if self.manager.modify_student(email, **modifications):
                print("\nStudent modified successfully!")
            else:
                print("\nFailed to modify student!")
        else:
            print("\nNo changes made!")
        
        input("Press Enter to continue...")
    
    def view_all_students(self):
        print("\nALL STUDENTS")
        print("-" * 12)
        
        if not self.manager.students:
            print("No students found!")
        else:
            for i, student in enumerate(self.manager.students, 1):
                print(f"{i}. {student}")
        
        input("\nPress Enter to continue...")
    
    def professor_menu(self):
        while True:
            self.clear_screen()
            self.print_header()
            
            options = [
                "Add Professor",
                "Delete Professor",
                "Modify Professor",
                "View All Professors"
            ]
            
            self.print_menu("PROFESSOR MANAGEMENT", options)
            choice = self.get_user_choice(len(options))
            
            if choice == 0:
                break
            elif choice == 1:
                self.add_professor()
            elif choice == 2:
                self.delete_professor()
            elif choice == 3:
                self.modify_professor()
            elif choice == 4:
                self.view_all_professors()
    
    def add_professor(self):
        print("\nADD NEW PROFESSOR")
        print("-" * 17)
        
        name = input("Name: ").strip()
        email = input("Email Address: ").strip()
        rank = input("Rank: ").strip()
        course_id = input("Course ID: ").strip()
        
        if self.manager.add_professor(name, email, rank, course_id):
            print(f"\nProfessor {name} added successfully!")
        else:
            print("\nFailed to add professor!")
        
        input("Press Enter to continue...")
    
    def delete_professor(self):
        print("\nDELETE PROFESSOR")
        print("-" * 16)
        
        email = input("Enter professor email to delete: ").strip()
        
        if self.manager.delete_professor(email):
            print(f"\nProfessor with email {email} deleted successfully!")
        else:
            print(f"\nProfessor with email {email} not found!")
        
        input("Press Enter to continue...")
    
    def modify_professor(self):
        print("\nMODIFY PROFESSOR")
        print("-" * 16)
        
        email = input("Enter professor email to modify: ").strip()
        professor = self.manager.get_professor_by_email(email)
        
        if not professor:
            print(f"\nProfessor with email {email} not found!")
            input("Press Enter to continue...")
            return
        
        print(f"\nCurrent details: {professor}")
        print("\nEnter new values (press Enter to keep current value):")
        
        modifications = {}
        
        new_name = input(f"Name ({professor.name}): ").strip()
        if new_name:
            modifications['name'] = new_name
        
        new_rank = input(f"Rank ({professor.rank}): ").strip()
        if new_rank:
            modifications['rank'] = new_rank
        
        new_course_id = input(f"Course ID ({professor.course_id}): ").strip()
        if new_course_id:
            modifications['course_id'] = new_course_id
        
        if modifications:
            if self.manager.modify_professor(email, **modifications):
                print("\nProfessor modified successfully!")
            else:
                print("\nFailed to modify professor!")
        else:
            print("\nNo changes made!")
        
        input("Press Enter to continue...")
    
    def view_all_professors(self):
        print("\nALL PROFESSORS")
        print("-" * 14)
        
        if not self.manager.professors:
            print("No professors found!")
        else:
            for i, professor in enumerate(self.manager.professors, 1):
                print(f"{i}. {professor}")
        
        input("\nPress Enter to continue...")
    
    def top_level_menu(self):
        while True:
            self.clear_screen()
            self.print_header()
            
            options = [
                "Create Student User",
                "Create Professor User", 
                "Login to System"
            ]
            
            self.print_menu("MAIN MENU", options)
            choice = self.get_user_choice(4)
            
            if choice == 1:
                self.create_student_user()
            elif choice == 2:
                self.create_professor_user()
            elif choice == 3:
                if self.login_menu():
                    self.main_menu()
            elif choice == 0:
                print("\nThank you for using CheckMyGrade Application!")
                print("Goodbye!")
                sys.exit(0)
    
    def create_student_user(self):
        self.clear_screen()
        self.print_header()
        print("CREATE STUDENT USER")
        print("-" * 19)
        
        while True:
            first_name = input("Enter first name: ").strip()
            if first_name:
                break
            print("First name cannot be empty! Please try again.")
            
        while True:
            last_name = input("Enter last name: ").strip()
            if last_name:
                break
            break
            print("Last name cannot be empty! Please try again.")
        
        email = f"{first_name.lower()}.{last_name.lower()}@student.edu"
        
        email_exists = False
        for user in self.manager.login_users:
            if user.email_id == email:
                print(f"A student with name '{first_name} {last_name}' already exists in the system!")
                print(f"Email: {email}")
                input("Press Enter to continue...")
                return
        
        print(f"Generated email: {email}")
        
        while True:
            password = input("Enter password: ").strip()
            if password:
                break
            print("Password cannot be empty! Please try again.")
        
        if not self.manager.courses:
            print("No courses available. Please contact admin to add courses first.")
            input("Press Enter to continue...")
            return
            
        print("\nAvailable Courses:")
        for i, course in enumerate(self.manager.courses, 1):
            print(f"{i}. {course.course_id}: {course.course_name}")
        
        while True:
            print("\nSelect courses to enroll in (enter numbers separated by commas, e.g., 1,2,3):")
            print("Or enter a single number for one course:")
            try:
                course_input = input("Course numbers: ").strip()
                if not course_input:
                    print("Please select at least one course!")
                    continue
                    
                course_numbers = [int(x.strip()) for x in course_input.split(',')]
                
                selected_courses = []
                invalid_found = False
                for num in course_numbers:
                    if 1 <= num <= len(self.manager.courses):
                        course_id = self.manager.courses[num-1].course_id
                        if course_id not in selected_courses:
                            selected_courses.append(course_id)
                    else:
                        print(f"Invalid course number: {num}")
                        invalid_found = True
                        break
                
                if invalid_found:
                    continue
                    
                if selected_courses:
                    break
                else:
                    print("No valid courses selected!")
                    
            except ValueError:
                print("Please enter valid course numbers!")
        
        course_professor_pairs = []
        for course_id in selected_courses:
            course_professors = [p for p in self.manager.professors if p.course_id == course_id]
            
            if not course_professors:
                print(f"\nNo professors found for course {course_id}. Skipping this course.")
                continue
            
            course_name = next((c.course_name for c in self.manager.courses if c.course_id == course_id), course_id)
            print(f"\nSelect professor for {course_id}: {course_name}")
            print("-" * 50)
            
            for i, prof in enumerate(course_professors, 1):
                print(f"{i}. {prof.name} ({prof.email_address})")
            
            while True:
                try:
                    prof_choice = int(input("Enter professor number: "))
                    if 1 <= prof_choice <= len(course_professors):
                        selected_prof = course_professors[prof_choice - 1]
                        course_professor_pairs.append((course_id, selected_prof.email_address))
                        print(f"Selected: {selected_prof.name} for {course_id}")
                        break
                    else:
                        print(f"Please enter a number between 1 and {len(course_professors)}")
                except ValueError:
                    print("Please enter a valid number!")
        
        if not course_professor_pairs:
            print("\nNo valid course-professor pairs selected!")
            input("Press Enter to continue...")
            return
        
        from login_user import LoginUser
        login_user = LoginUser(email, password, "STUDENT")
        self.manager.login_users.append(login_user)
        
        success_count = 0
        failed_courses = []
        enrolled_courses = []
        
        for course_id, prof_email in course_professor_pairs:
            if self.manager.add_student(first_name, last_name, email, course_id, prof_email, "N/A", 0):
                success_count += 1
                enrolled_courses.append(f"{course_id} (Prof: {prof_email})")
            else:
                failed_courses.append(course_id)
        
        self.manager.save_all_data()
        
        if success_count > 0:
            print(f"\nStudent user created successfully!")
            print(f"Email: {email}")
            print(f"Enrolled in {success_count} course(s):")
            for course_info in enrolled_courses:
                print(f"  - {course_info}")
            print(f"Password: {password}")
            
            if failed_courses:
                print(f"\nFailed to enroll in: {', '.join(failed_courses)}")
            
            print("\nStudent can now login to the system and access all enrolled courses.")
        else:
            print(f"\nFailed to create student records for any courses!")
            
        input("Press Enter to continue...")
    
    def create_professor_user(self):
        self.clear_screen()
        self.print_header()
        print("CREATE PROFESSOR USER")
        print("-" * 21)
        
        while True:
            first_name = input("Enter first name: ").strip()
            if first_name:
                break
            print("First name cannot be empty! Please try again.")
            
        while True:
            last_name = input("Enter last name: ").strip()
            if last_name:
                break
            print("Last name cannot be empty! Please try again.")
            
        while True:
            email = input("Enter email address: ").strip()
            if not email or "@" not in email:
                print("Please enter a valid email address!")
                continue
                
            email_exists = False
            for user in self.manager.login_users:
                if user.email_id == email:
                    print("Email already exists in the system! Please use a different email.")
                    email_exists = True
                    break
            
            if not email_exists:
                break
        
        while True:
            password = input("Enter password: ").strip()
            if password:
                break
            print("Password cannot be empty! Please try again.")
        
        while True:
            department = input("Enter department: ").strip()
            if department:
                break
            print("Department cannot be empty! Please try again.")
        
        if not self.manager.courses:
            print("No courses available. Please contact admin to add courses first.")
            input("Press Enter to continue...")
            return
            
        print("\nAvailable Courses:")
        for i, course in enumerate(self.manager.courses, 1):
            print(f"{i}. {course.course_id}: {course.course_name}")
        
        while True:
            print("\nSelect courses to assign (enter numbers separated by commas, e.g., 1,2,3):")
            try:
                course_input = input("Course numbers: ").strip()
                if not course_input:
                    print("Please select at least one course!")
                    continue
                    
                course_numbers = [int(x.strip()) for x in course_input.split(',')]
                
                selected_courses = []
                invalid_found = False
                for num in course_numbers:
                    if 1 <= num <= len(self.manager.courses):
                        selected_courses.append(self.manager.courses[num-1].course_id)
                    else:
                        print(f"Invalid course number: {num}")
                        invalid_found = True
                        break
                
                if invalid_found:
                    continue
                    
                if selected_courses:
                    break
                else:
                    print("No valid courses selected!")
                    
            except ValueError:
                print("Please enter valid course numbers!")
        
        from login_user import LoginUser
        login_user = LoginUser(email, password, "PROFESSOR")
        self.manager.login_users.append(login_user)
        
        success = True
        full_name = f"{first_name} {last_name}"
        for course_id in selected_courses:
            if not self.manager.add_professor(full_name, email, department, course_id):
                success = False
                break
        
        if success:
            self.manager.save_all_data()
            print(f"\nProfessor user created successfully!")
            print(f"Email: {email}")
            print(f"Department: {department}")
            print(f"Assigned Courses: {', '.join(selected_courses)}")
            print(f"Password: {password}")
            print("\nProfessor can now login to the system.")
        else:
            print("\nFailed to create professor record!")
            
        input("Press Enter to continue...")

    def change_password(self):
        print("\nCHANGE PASSWORD")
        print("-" * 15)
        
        while True:
            current_password = input("Enter current password: ").strip()
            if current_password:
                break
            print("Current password cannot be empty!")
        
        if not self.current_user_object.verify_credentials(self.current_user_object.email_id, current_password):
            print("Current password is incorrect!")
            input("Press Enter to continue...")
            return
        
        while True:
            new_password = input("Enter new password: ").strip()
            if len(new_password) < 3:
                print("Password must be at least 3 characters long!")
                continue
            
            confirm_password = input("Confirm new password: ").strip()
            if new_password != confirm_password:
                print("Passwords do not match!")
                continue
            
            break
        
        if self.current_user_object.change_password(current_password, new_password):
            for i, login_user in enumerate(self.manager.login_users):
                if login_user.email_id == self.current_user_object.email_id:
                    self.manager.login_users[i] = self.current_user_object
                    break
            
            self.manager.save_all_data()
            print("\nPassword changed successfully!")
        else:
            print("\nFailed to change password!")
        
        input("Press Enter to continue...")

    def run(self):
        if not self.manager.login_users:
            from login_user import LoginUser
            self.manager.login_users.append(LoginUser("admin", "admin", "ADMIN"))
            self.manager.save_all_data()
        
        self.top_level_menu()

def main():
    app = CheckMyGradeApp()
    app.run()

if __name__ == "__main__":
    main()