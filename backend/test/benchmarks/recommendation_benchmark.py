import timeit
# TODO: use timeit to benchmark recommendation time before / after cache

class RecommendationBenchmark:
    def __init__(self, similarity_service, recommendation_service, user_id):
        self.similarity_service = similarity_service
        self.recommendation_service = recommendation_service
        self.user_id = user_id

    def get_top_5_recommended_movies(self):
        similar_users = self.similarity_service.get_similar_users(self.user_id)
        recommendations = self.recommendation_service.get_recommendations_by_user(
            self.user_id,
            similar_users,
            min_ratings=5
        )
        return recommendations[:5]

    def benchmark_top_5(self, runs, warmup):
        if warmup:
            # Here I want to call the method once to pre-fill the cache (otherwise it can't time cache efficiency)
            self.get_top_5_recommended_movies()
        
        statement = lambda: self.get_top_5_recommended_movies()

        total_time = timeit.timeit(statement, number=runs)
        avg_time = total_time / runs

        return avg_time
