from flask import request, jsonify

class SimilarityController:
    def __init__(self, similarity_service):
        self.similarity_service = similarity_service

    def get_similar_users(self):
        try:
            # Read query params
            user_id = request.args.get("user_id")
            algorithm = request.args.get("algorithm", None)
            
            # Validate required params
            if user_id is None:
                return jsonify({"error": "Query parameter 'user_id' is required"}), 400
            
            user_id = int(user_id)

            result = self.similarity_service.get_similar_users(
                user_id,
                algorithm
            )
            
            return jsonify(result), 200
        
        except Exception as e:
            return jsonify({"error": str(e)}), 500