from flask import Blueprint

def create_similarity_blueprint(controller):
    # Create a blueprint for similarity route
    similarity_blueprint = Blueprint('similarity', __name__)

    @similarity_blueprint.route('/similarity', methods=['GET'])
    def get_similar_users():
        return controller.get_similar_users()
    
    return similarity_blueprint