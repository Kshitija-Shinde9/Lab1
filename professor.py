class Professor:
    
    def __init__(self, name="", email_address="", rank="", course_id=""):
        self.name = name
        self.email_address = email_address
        self.rank = rank
        self.course_id = course_id
    
    def to_csv_string(self):
        return f"{self.name},{self.email_address},{self.rank},{self.course_id}"
    
    @classmethod
    def from_csv_string(cls, csv_string):
        parts = csv_string.strip().split(',')
        if len(parts) >= 4:
            return cls(parts[0], parts[1], parts[2], parts[3])
        return cls()
    
    def __str__(self):
        return f"Professor: {self.name}, Email: {self.email_address}, Rank: {self.rank}, Course: {self.course_id}"
    
    def __repr__(self):
        return self.__str__()