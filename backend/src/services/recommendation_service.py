class RecommendationService:
    def __init__(self, movies_data, algorithm_service, movies_filtering_service):
        self.movies = movies_data[1]
        self.movies_by_user = movies_data[2]
        self.algorithm_service = algorithm_service
        self.movies_filtering_service = movies_filtering_service
  
    def get_recommendations_by_user(self, user_id, similar_users, min_ratings):
        filtered_movies = self.movies_filtering_service.filter_movies_by_min_ratings(min_ratings)
        
        similar_users_filtered = [user for user in similar_users if user['similarity_score'] > 0] # Filter only users with a similarity score of more than 0
        user_seen_movies = self.movies_by_user[user_id]
        
        weighted_scores = {}
        similarity_sums = {}
        
        for similar_user in similar_users_filtered:
            similar_user_id = similar_user['user_id']
            similarity_score = similar_user['similarity_score']
            
            for movie_id, rating in self.movies_by_user[similar_user_id].items():
                if movie_id in user_seen_movies:
                    continue # Skip movies that target use has already seen
                
                if movie_id not in filtered_movies:
                    continue # Only recommend movies with min num of ratings
                
                if movie_id not in weighted_scores:
                    weighted_scores[movie_id] = 0
                    
                weighted_scores[movie_id] = (
                    weighted_scores.get(movie_id, 0) + rating * similarity_score
                )
                
                similarity_sums[movie_id] = (
                    similarity_sums.get(movie_id, 0) + similarity_score
                )
                
        final_recommendation_scores = {
            movie_id: round(weighted_scores[movie_id] / similarity_sums[movie_id], 4) # I round the score to 4 decimal points
            for movie_id in weighted_scores
        }
                
        sorted_recommendation_scores = sorted(final_recommendation_scores.items(), key=lambda x: x[1], reverse=True) # Here I sort the recommendation scores in descending order
        
        movies_num_ratings = self.movies_filtering_service.get_movies_num_ratings()
        
        result = [
            {
                "movie_id": movie_id,
                "num_ratings": movies_num_ratings[movie_id],
                "movie_title": self.movies[movie_id],
                "recommendation_score": recommendation_score
            }
            for movie_id, recommendation_score in sorted_recommendation_scores
        ]

        return result
