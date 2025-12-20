class SimilarityService:
    def __init__(self, movies_data, algorithm_service):
        self.users = movies_data[0]
        self.ratings_by_user = movies_data[2] # User-based data
        self.ratings_by_movie = movies_data[3] # Movie-based data
        self.algorithm_service = algorithm_service
        self.movie_similarities_table = {} # I want to store precomputed table of similar movies

    def get_similar_users(self, user_id, algorithm=None):
        user_ratings = self.ratings_by_user[user_id]
        similarities = {}

        for other_user_id, other_ratings in self.ratings_by_user.items():
            if other_user_id == user_id: # Skip comparing user with themselves
                continue
            
            shared_movies = set(user_ratings.keys()) & set(other_ratings.keys())
            
            if not shared_movies:
                continue # Skip if there are no shared movies (no use in calculating similarity score)
            
            target_user_ratings = []
            other_user_ratings = []
            
            for movie_id in sorted(shared_movies):
                target_user_ratings.append(user_ratings[movie_id])
                other_user_ratings.append(other_ratings[movie_id])
            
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
            
            similarities[other_user_id] = round(similarity, 4) # I round the score to 4 decimal points
            
        sorted_similarity_list = sorted(similarities.items(), key=lambda x: x[1], reverse=True) # Here I sort the similarity scores in descending order
            
        result = [
            {
                "user_id": user_id,
                "name": self.users[user_id],
                "similarity_score": similarity_score
            }
            for user_id, similarity_score in sorted_similarity_list
        ]

        return result
    
    def precompute_movie_similarities(self, algorithm):
        movies = list(self.ratings_by_movie.keys()) # List of movie IDs
        
        if algorithm is None:
            print("Algorithm is required to compute movie similarities table")
            # I need to stop the func here, or it will continue even without algorithm argument
            
        for i in range(len(movies)): # I need to loop through all movies and find movies to compare that movie to that has users that has rated both movies
            target_movie = movies[i]

            for j in range(i + 1, len(movies)): # Loop over movies that come after current movie (to avoid comparing movie ti itself)
                movie_to_compare = movies[j]
                
                shared_users = (
                    set(self.ratings_by_movie[target_movie].keys()) &
                    set(self.ratings_by_movie[movie_to_compare].keys())
                )
                
                if not shared_users: # No need to compare if there are no shared users (i.e. users that have rated both the target movie and the movie to be compared)
                    continue
                
                if target_movie not in self.movie_similarities_table:
                    self.movie_similarities_table[target_movie] = {}
                
                ratings_target_movie = [self.ratings_by_movie[target_movie][user] for user in shared_users]
                ratings_movie_to_compare = [self.ratings_by_movie[movie_to_compare][user] for user in shared_users]

                similarity = self.algorithm_service.euclidean_distance(ratings_target_movie, ratings_movie_to_compare)
                
                self.movie_similarities_table[target_movie][movie_to_compare] = similarity
                self.movie_similarities_table.setdefault(movie_to_compare, {})[target_movie] = similarity # I store the movie similarities as target movie -> movie to compare and vice versx
                
    def get_similar_movies(self):
        return self.movie_similarities_table