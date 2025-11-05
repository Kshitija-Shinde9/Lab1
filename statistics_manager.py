import statistics
from collections import defaultdict

class StatisticsManager:
    
    def __init__(self, manager):
        self.manager = manager
    
    def calculate_course_average(self, course_id):
        course_students = [s for s in self.manager.students if s.course_id == course_id]
        if not course_students:
            return 0
        
        total_marks = sum(student.marks for student in course_students)
        return total_marks / len(course_students)
    
    def calculate_course_median(self, course_id):
        course_students = [s for s in self.manager.students if s.course_id == course_id]
        if not course_students:
            return 0
        
        marks = [student.marks for student in course_students]
        return statistics.median(marks)
    
    def get_course_statistics(self, course_id):
        course_students = [s for s in self.manager.students if s.course_id == course_id]
        if not course_students:
            return {
                'total_students': 0,
                'average_score': 0,
                'median_score': 0,
                'highest_score': 0,
                'lowest_score': 0,
                'grade_distribution': {}
            }
        
        marks = [student.marks for student in course_students]
        grades = [student.grades for student in course_students]
        
        grade_distribution = defaultdict(int)
        for grade in grades:
            if grade:
                grade_distribution[grade] += 1
        
        return {
            'total_students': len(course_students),
            'average_score': sum(marks) / len(marks),
            'median_score': statistics.median(marks),
            'highest_score': max(marks) if marks else 0,
            'lowest_score': min(marks) if marks else 0,
            'grade_distribution': dict(grade_distribution)
        }
    
    def generate_course_wise_report(self):
        report = {}
        
        for course in self.manager.courses:
            course_id = course.course_id
            course_students = [s for s in self.manager.students if s.course_id == course_id]
            
            report[course_id] = {
                'course_name': course.course_name,
                'course_credits': course.credits,
                'total_students': len(course_students),
                'students': course_students,
                'statistics': self.get_course_statistics(course_id)
            }
        
        return report
    
    def generate_professor_wise_report(self):
        report = {}
        
        for professor in self.manager.professors:
            course_id = professor.course_id
            course_students = [s for s in self.manager.students if s.course_id == course_id]
            
            report[professor.email_address] = {
                'professor_name': professor.name,
                'professor_rank': professor.rank,
                'course_id': course_id,
                'total_students': len(course_students),
                'students': course_students,
                'course_statistics': self.get_course_statistics(course_id)
            }
        
        return report
    
    def generate_student_wise_report(self, student_email=None):
        if student_email:
            student = self.manager.get_student_by_email(student_email)
            if not student:
                return None
            
            course = self.manager.get_course_by_id(student.course_id)
            course_stats = self.get_course_statistics(student.course_id)
            
            return {
                'student': student,
                'course_info': course,
                'student_rank_in_course': self._get_student_rank_in_course(student),
                'course_statistics': course_stats
            }
        else:
            report = {}
            for student in self.manager.students:
                course = self.manager.get_course_by_id(student.course_id)
                report[student.email_address] = {
                    'student': student,
                    'course_info': course,
                    'student_rank_in_course': self._get_student_rank_in_course(student)
                }
            return report
    
    def _get_student_rank_in_course(self, target_student):
        course_students = [s for s in self.manager.students if s.course_id == target_student.course_id]
        
        sorted_students = sorted(course_students, key=lambda s: s.marks, reverse=True)
        
        for i, student in enumerate(sorted_students):
            if student.email_address == target_student.email_address:
                return i + 1
        
        return len(course_students)
    
    def get_top_performers(self, course_id=None, limit=10):
        if course_id:
            students = [s for s in self.manager.students if s.course_id == course_id]
        else:
            students = self.manager.students
        
        top_students = sorted(students, key=lambda s: s.marks, reverse=True)
        return top_students[:limit]
    
    def get_failing_students(self, passing_marks=60):
        failing_students = [s for s in self.manager.students if s.marks < passing_marks]
        return sorted(failing_students, key=lambda s: s.marks)
    
    def get_grade_distribution_overall(self):
        grade_distribution = defaultdict(int)
        
        for student in self.manager.students:
            if student.grades:
                grade_distribution[student.grades] += 1
        
        return dict(grade_distribution)