import hashlib
import base64

class LoginUser:
    
    def __init__(self, email_id="", password="", role="STUDENT", is_hashed=False):
        self.email_id = email_id
        self.role = role
        if is_hashed:
            self.password_hash = password
        else:
            self.password_hash = self.encrypt_password(password) if password else ""
    
    @staticmethod
    def encrypt_password(password):
        salt = "CheckMyGrade2025"
        salted_password = password + salt
        
        hash_object = hashlib.sha256(salted_password.encode())
        hex_dig = hash_object.hexdigest()
        
        encoded_hash = base64.b64encode(hex_dig.encode()).decode()
        
        return encoded_hash
    
    @staticmethod
    def decrypt_password_hash(password_hash):
        try:
            decoded_hash = base64.b64decode(password_hash.encode()).decode()
            return f"[HASH: {decoded_hash[:16]}...]"
        except:
            return "[INVALID HASH]"
    
    def verify_credentials(self, email, password):
        if self.email_id != email:
            return False
        
        provided_hash = self.encrypt_password(password)
        return self.password_hash == provided_hash
    
    def change_password(self, old_password, new_password):
        if self.verify_credentials(self.email_id, old_password):
            self.password_hash = self.encrypt_password(new_password)
            return True
        return False
    
    def to_csv_string(self):
        return f"{self.email_id},{self.password_hash},{self.role}"
    
    @classmethod
    def from_csv_string(cls, csv_string):
        parts = csv_string.strip().split(',')
        if len(parts) >= 3:
            return cls(parts[0], parts[1], parts[2], is_hashed=True)
        elif len(parts) >= 2:
            return cls(parts[0], parts[1], "STUDENT", is_hashed=True)
        return cls()
    
    def get_password_info(self):
        return f"Hash: {self.password_hash[:20]}..."
    
    def __str__(self):
        return f"User: {self.email_id} (Role: {self.role}) [Encrypted]"
    
    def __repr__(self):
        return self.__str__()