from flask import request, jsonify

class RecommendationController:
    def __init__(self, recommendation_service, similarity_service):
        self.recommendation_service = recommendation_service
        self.similarity_service = similarity_service
        
    def get_recommendations(self):
        # Read query params
        user_id = request.args.get("user_id")
        algorithm = request.args.get("algorithm", "euclidean") # Euclidean is default
        method = request.args.get("method", "user") # User-based is default
        min_ratings = request.args.get("min_ratings", 5) # 5 is default for number of ratings
    
        # Validate required params
        if user_id is None:
            return jsonify({"error": "Query parameter 'user_id' is required"}), 400

        try:
            if method == "user":
                return self.get_recommendations_by_user(
                    user_id,
                    algorithm,
                    min_ratings
                )
            else:
                return jsonify({"error": f"Unknown method '{method}'"}), 400
        except Exception as e:
            return jsonify({"error": str(e)}), 500

    def get_recommendations_by_user(self, user_id, algorithm, min_ratings):
        try:
            user_id = int(user_id)
            min_ratings = int(min_ratings)

            similar_users = self.similarity_service.get_similar_users(
                user_id,
                algorithm
            )
            
            result = self.recommendation_service.get_recommendations_by_user(user_id, similar_users, min_ratings)
            
            return jsonify(result), 200
        
        except Exception as e:
            return jsonify({"error": str(e)}), 500
             