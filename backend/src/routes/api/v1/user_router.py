from flask import Blueprint

def create_user_blueprint(controller):
    # Create a blueprint for users route
    users_blueprint = Blueprint('users', __name__)

    @users_blueprint.route('/users', methods=['GET'])
    def get_users():
        return controller.get_users()
    
    return users_blueprint