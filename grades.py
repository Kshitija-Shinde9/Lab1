class Grades:
    
    def __init__(self, grade_id="", grade="", marks_range=""):
        self.grade_id = grade_id
        self.grade = grade
        self.marks_range = marks_range
    
    def to_csv_string(self):
        return f"{self.grade_id},{self.grade},{self.marks_range}"
    
    @classmethod
    def from_csv_string(cls, csv_string):
        parts = csv_string.strip().split(',')
        if len(parts) >= 3:
            return cls(parts[0], parts[1], parts[2])
        return cls()
    
    def __str__(self):
        return f"Grade: {self.grade} (ID: {self.grade_id}), Marks Range: {self.marks_range}"
    
    def __repr__(self):
        return self.__str__()