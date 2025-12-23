class UserService:
    def __init__(self, movies_data):
        self.users = movies_data[0]
        
    def get_users(self):
        return self.users
