class PasswordService:
    def __init__(self, repository):
        self.repository = repository

    def add_password(self, service, user_id, password):
        entry = {
            "service": service,
            "user_id": user_id,
            "password": password
        }
        self.repository.add(entry)

    def list_passwords(self):
        return self.repository.get_all()
    
    def search_passwords(self, keyword):
        return self.repository.get_all()