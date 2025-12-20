
from flask import jsonify

class UserController:
    def __init__(self, user_service):
        self.user_service = user_service
        
    def get_users(self):
        try:
            result = self.user_service.get_users()
            
            return jsonify(result), 200
        
        except Exception as e:
            return jsonify({"error": str(e)}), 500