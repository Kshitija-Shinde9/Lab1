from checkmygrade_manager import CheckMyGradeManager

class GradeConverter:
    
    def __init__(self):
        self.manager = CheckMyGradeManager()
        self.grade_scale = self._load_grade_scale()
    
    def _load_grade_scale(self):
        grade_scale = []
        for grade_obj in self.manager.grades:
            try:
                if '-' in grade_obj.marks_range:
                    min_marks, max_marks = grade_obj.marks_range.split('-')
                    grade_scale.append({
                        'grade_id': grade_obj.grade_id,
                        'grade': grade_obj.grade,
                        'min_marks': int(min_marks),
                        'max_marks': int(max_marks)
                    })
            except ValueError:
                continue
        
        return sorted(grade_scale, key=lambda x: x['min_marks'], reverse=True)
    
    def marks_to_grade(self, marks):
        marks = int(marks)
        
        for grade_info in self.grade_scale:
            if grade_info['min_marks'] <= marks <= grade_info['max_marks']:
                return grade_info['grade']
        
        return 'F'
    
    def grade_to_marks_range(self, grade):
        for grade_info in self.grade_scale:
            if grade_info['grade'] == grade:
                return f"{grade_info['min_marks']}-{grade_info['max_marks']}"
        return "Unknown"
    
    def is_passing_grade(self, grade):
        passing_grades = ['A+', 'A', 'A-', 'B+', 'B', 'B-', 'C+', 'C', 'C-']
        return grade in passing_grades
    
    def get_grade_point(self, grade):
        grade_points = {
            'A+': 4.0, 'A': 4.0, 'A-': 3.7,
            'B+': 3.3, 'B': 3.0, 'B-': 2.7,
            'C+': 2.3, 'C': 2.0, 'C-': 1.7,
            'D+': 1.3, 'D': 1.0, 'F': 0.0
        }
        return grade_points.get(grade, 0.0)
    
    def display_grade_scale(self):
        print("\nSTANDARD GRADING SCALE")
        print("=" * 30)
        print("Grade | Marks Range | GPA")
        print("-" * 30)
        
        for grade_info in self.grade_scale:
            grade = grade_info['grade']
            marks_range = f"{grade_info['min_marks']}-{grade_info['max_marks']}"
            gpa = self.get_grade_point(grade)
            print(f"{grade:5} | {marks_range:11} | {gpa:3.1f}")

def test_grade_system():
    
    print("TESTING STANDARD GRADING SYSTEM")
    print("=" * 40)
    
    converter = GradeConverter()
    
    converter.display_grade_scale()
    
    print("\nTESTING MARK-TO-GRADE CONVERSION:")
    print("-" * 38)
    
    test_marks = [98, 92, 87, 82, 77, 72, 67, 62, 57, 52, 47, 35]
    
    for marks in test_marks:
        grade = converter.marks_to_grade(marks)
        gpa = converter.get_grade_point(grade)
        passing = "PASS" if converter.is_passing_grade(grade) else "FAIL"
        print(f"Marks: {marks:3} → Grade: {grade:2} → GPA: {gpa:3.1f} → {passing}")
    
    print("\nGRADING SYSTEM READY!")
    print("This can be integrated into the student grade management system.")

if __name__ == "__main__":
    test_grade_system()