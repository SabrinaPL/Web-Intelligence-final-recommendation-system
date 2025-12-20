class RecommendationService:
    def __init__(self, movies_data, algorithm_service):
        self.movies = movies_data[1]
        self.movies_by_user = movies_data[2]
        self.algorithm_service = algorithm_service
  
    def get_recommendations_by_user(self, user_id, similar_users): 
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
        
        result = [
            {
                "movie_id": movie_id,
                "movie_title": self.movies[movie_id],
                "recommendation_score": recommendation_score
            }
            for movie_id, recommendation_score in sorted_recommendation_scores
        ]
        
        return result
    
    def get_recommendations_by_movie(self, user_id, similar_movies): 
        user_seen_movies = self.movies_by_user[user_id]
        movies_to_check = set(similar_movies.keys()) - set(user_seen_movies.keys())
        
        weighted_scores = {}
        similarity_sums = {}
        
        for movie_id in movies_to_check: # Loop through the movies user might want to see, compare the to movies user hsa seen (I want to checmk similarity)
            for seen_movie_id, rating in user_seen_movies.items():
                similarity_score = similar_movies.get(movie_id, {}).get(seen_movie_id, 0)
                
                if similarity_score <= 0:
                    continue
                
                weighted_scores[movie_id] = weighted_scores.get(movie_id, 0) + rating * similarity_score
                similarity_sums[movie_id] = similarity_sums.get(movie_id, 0) + similarity_score
                
        final_recommendation_scores = {
            movie_id: round(weighted_scores[movie_id] / similarity_sums[movie_id], 4)
            for movie_id in weighted_scores
            if similarity_sums[movie_id] > 0
        }
        
        sorted_recommendation_scores = sorted(
            final_recommendation_scores.items(), key=lambda x: x[1], reverse=True
        )
        
        result = [
            {
                "movie_id": movie_id,
                "movie_title": self.movies[movie_id],
                "recommendation_score": recommendation_score
            }
            for movie_id, recommendation_score in sorted_recommendation_scores
        ]
        
        return result