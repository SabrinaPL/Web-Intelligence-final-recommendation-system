from flask import Flask
from src.config.cors import configure_cors
from src.utils.csv_reader import read_csv
from src.controllers.api.recommendation_controller import RecommendationController
from src.controllers.api.similarity_controller import SimilarityController
from src.controllers.api.user_controller import UserController
from src.services.algorithm_service import AlgorithmService
from src.services.recommendation_service import RecommendationService
from src.services.user_service import UserService
from src.services.similarity_service import SimilarityService
from src.routes.router import main_blueprint
from src.routes.api.v1.health import health_blueprint
from src.routes.api.v1.recommendations_router import create_recommendations_blueprint
from src.routes.api.v1.similarity_router import create_similarity_blueprint
from src.routes.api.v1.user_router import create_user_blueprint

app = Flask(__name__)
configure_cors(app)

# Load the movies data and instantiate dependencies to adhere to IoC and DI principles
try:
    movie_data = read_csv("src/data/movies_large/users.csv", "src/data/movies_large/movies.csv", "src/data/movies_large/ratings.csv")
    # movie_data = read_csv("src/data/movies_small/users.csv", "src/data/movies_small/movies.csv", "src/data/movies_small/ratings.csv")

    # Instantiate and DI-inject necessary dependencies and movie data into services
    algorithm_service = AlgorithmService()
    recommendation_service = RecommendationService(movie_data, algorithm_service)
    user_service = UserService(movie_data)
    similarity_service = SimilarityService(movie_data, algorithm_service)
    
    # Precompute movie similarities to use for item-based recommendations
    similarity_service.precompute_movie_similarities(algorithm="euclidean")
    
    # Instantiate controllers
    recommendation_controller = RecommendationController(recommendation_service, similarity_service)
    similarity_controller = SimilarityController(similarity_service)
    user_controller = UserController(user_service)
    
    # Register the main router and health check blueprint
    app.register_blueprint(main_blueprint)     
    app.register_blueprint(health_blueprint, url_prefix="/api/v1")

    # Create and register remaining blueprints
    recommendations_blueprint = create_recommendations_blueprint(recommendation_controller)
    app.register_blueprint(recommendations_blueprint, url_prefix="/api/v1")

    similarity_blueprint = create_similarity_blueprint(similarity_controller)
    app.register_blueprint(similarity_blueprint, url_prefix="/api/v1")
    
    user_blueprint = create_user_blueprint(user_controller)
    app.register_blueprint(user_blueprint, url_prefix="/api/v1")
                
except Exception as e:
    print(f"Error loading CSV files: {e}")
    
if __name__ == "__main__": 
    app.run(host="0.0.0.0", port=5000, debug=True)
    