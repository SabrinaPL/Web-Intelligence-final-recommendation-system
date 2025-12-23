class SimilarityService:
    def __init__(self, movies_data, algorithm_service):
        self.users = movies_data[0]
        self.ratings_by_user = movies_data[2] # User-based data
        self.ratings_by_movie = movies_data[3] # Movie-based data
        self.algorithm_service = algorithm_service
        
        # Cache added to improve performance (by avoiding multiple simlarity calculations of the same users)
        self.similarity_cache = {}
        
    def get_similarity_and_check_cache(self, user1_id, user2_id, algorithm):
        key = tuple(sorted((user1_id, user2_id)) + [algorithm]) # Sorting is to avoid duplication (of paiurs)
        
        # Check if the similarity between user1 and 2 are already in cache
        if key in self.similarity_cache:
            return self.similarity_cache[key]
        
        ratings1 = self.ratings_by_user[user1_id]
        ratings2 = self.ratings_by_user[user2_id]
        
        # Here I want to find the movie ids of the movies both users have rated
        shared_movies = set(ratings1.keys()) & set(ratings2.keys())
        
        if not shared_movies:
            similarity = 0
        else:
            target_user_ratings = [ratings1[movie] for movie in sorted(shared_movies)]
            other_user_ratings = [ratings2[movie] for movie in sorted(shared_movies)]
            
            if algorithm == 'pearson':
                similarity = self.algorithm_service.pearson_correlation(
                    target_user_ratings, 
                    other_user_ratings
                )
            else:
                similarity = self.algorithm_service.euclidean_distance(
                    target_user_ratings,
                    other_user_ratings
                )
                
            similarity = round(similarity, 4) # I round the score to 4 decimal points
        
        self.similarity_cache[key] = similarity
            
        return similarity

    def get_similar_users(self, user_id, algorithm=None):
        similarities = {}

        for other_user_id in self.ratings_by_user:
            if other_user_id == user_id: # Skip comparing user with themselves
                continue
            
            similarity_score = self.get_similarity_and_check_cache(user_id, other_user_id, algorithm)
            
            if similarity_score > 0:
                similarities[other_user_id] = similarity_score
                
        sorted_similarity_list = sorted(
            similarities.items(), key=lambda x: x[1], reverse=True
        )
        
        result = [
            {
                "user_id": uid,
                "name": self.users[uid],
                "similarity_score": score
            }   
            for uid, score in sorted_similarity_list
        ]

        return result
