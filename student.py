class Student:
    
    def __init__(self, first_name="", last_name="", email_address="", course_id="", prof_id="", grades="", marks=0):
        self.first_name = first_name
        self.last_name = last_name
        self.email_address = email_address
        self.course_id = course_id
        self.prof_id = prof_id
        self.grades = grades
        self.marks = marks
    
    def get_full_name(self):
        return f"{self.first_name} {self.last_name}"
    
    def to_csv_string(self):
        return f"{self.first_name},{self.last_name},{self.email_address},{self.course_id},{self.prof_id},{self.grades},{self.marks}"
    
    @classmethod
    def from_csv_string(cls, csv_string):
        parts = csv_string.strip().split(',')
        if len(parts) >= 7:
            return cls(parts[0], parts[1], parts[2], parts[3], parts[4], parts[5], int(parts[6]) if parts[6].isdigit() else 0)
        elif len(parts) >= 6:
            return cls(parts[0], parts[1], parts[2], parts[3], "TBD", parts[4], int(parts[5]) if parts[5].isdigit() else 0)
        return cls()
    
    def __str__(self):
        return f"Student: {self.get_full_name()}, Email: {self.email_address}, Course: {self.course_id}, Professor: {self.prof_id}, Grade: {self.grades}, Marks: {self.marks}"
    
    def __repr__(self):
        return self.__str__()