# TODO: add logic to filter movies by amount of ratings
# TODO: calculate the num of ratings per movie

class MoviesFilteringService:
    def __init__(self, movies_data):
        self.ratings_by_movie = movies_data[3]
        self.movies_num_ratings = self.calculate_movie_num_ratings()

    def calculate_movie_num_ratings(self):
        return {
            movie_id: len(ratings)
            for movie_id, ratings in self.ratings_by_movie.items()
        }

    def get_movies_num_ratings(self):
        return self.movies_num_ratings
    
    def filter_movies_by_min_ratings(self, min_ratings):
        return {
            movie_id
            for movie_id, num_ratings in self.movies_num_ratings.items()
            if num_ratings >= min_ratings
        }
