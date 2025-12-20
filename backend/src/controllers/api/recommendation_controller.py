from flask import request, jsonify

class RecommendationController:
    def __init__(self, recommendation_service, similarity_service):
        self.recommendation_service = recommendation_service
        self.similarity_service = similarity_service
        
    def get_recommendations(self):
        # Read query params
        self.user_id = request.args.get("user_id")
        self.algorithm = request.args.get("algorithm", "euclidean") # Euclidean is default
        method = request.args.get("method", "user") # User-based is default
    
        # Validate required params
        if self.user_id is None:
            return jsonify({"error": "Query parameter 'user_id' is required"}), 400

        try:
            if method == "user":
                return self.get_recommendations_by_user()
            elif method == "item":
                return self.get_recommendations_by_movie()
            else:
                return jsonify({"error": f"Unknown method '{method}'"}), 400
        except Exception as e:
            return jsonify({"error": str(e)}), 500

    def get_recommendations_by_user(self):
        try:
            user_id = int(self.user_id)

            similar_users = self.similarity_service.get_similar_users(
                user_id,
                self.algorithm
            )
            
            result = self.recommendation_service.get_recommendations_by_user(user_id, similar_users)
            
            return jsonify(result), 200
        
        except Exception as e:
            return jsonify({"error": str(e)}), 500
        
    def get_recommendations_by_movie(self):
         try:
             user_id = int(self.user_id)
             
             similar_movies = self.similarity_service.get_similar_movies() # Fetch the precomputed table of movie similarities

             result = self.recommendation_service.get_recommendations_by_movie(user_id, similar_movies)
             
             return jsonify(result), 200
         
         except Exception as e:
             return jsonify({"error": str(e)}), 500
             
                     