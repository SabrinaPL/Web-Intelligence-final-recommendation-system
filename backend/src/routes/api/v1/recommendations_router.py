from flask import Blueprint

def create_recommendations_blueprint(controller):
    # Create a blueprint for similarity route
    recommendation_blueprint = Blueprint('recommendations', __name__)

    @recommendation_blueprint.route('/recommendations', methods=['GET'])
    def get_recommendations():
        return controller.get_recommendations()
    
    return recommendation_blueprint
