class Course:
    
    def __init__(self, course_id="", credits=0, course_name="", description=""):
        self.course_id = course_id
        self.credits = credits
        self.course_name = course_name
        self.description = description
    
    def to_csv_string(self):
        return f"{self.course_id},{self.credits},{self.course_name},{self.description}"
    
    @classmethod
    def from_csv_string(cls, csv_string):
        parts = csv_string.strip().split(',')
        if len(parts) >= 4:
            return cls(parts[0], int(parts[1]) if parts[1].isdigit() else 0, parts[2], parts[3])
        return cls()
    
    def __str__(self):
        return f"Course: {self.course_name} ({self.course_id}), Credits: {self.credits}, Description: {self.description}"
    
    def __repr__(self):
        return self.__str__()