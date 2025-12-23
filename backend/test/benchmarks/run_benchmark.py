from src.utils.csv_reader import read_csv
from src.services.algorithm_service import AlgorithmService
from src.services.movies_filtering_service import MoviesFilteringService
from src.services.recommendation_service import RecommendationService
from src.services.similarity_service import SimilarityService
from test.benchmarks.recommendation_benchmark import RecommendationBenchmark

def main():
    movie_data = read_csv(
        "src/data/MovieLens_100k/movies.csv",
        "src/data/MovieLens_100k/ratings.csv"
    )
    
    user_id = 256

    # Here I DI the movie data and services (like I did in app.py)
    algorithm_service = AlgorithmService()
    movies_filtering_service = MoviesFilteringService(movie_data)
    recommendation_service = RecommendationService(
        movie_data,
        algorithm_service,
        movies_filtering_service
    )
    similarity_service = SimilarityService(movie_data, algorithm_service)

    benchmark = RecommendationBenchmark(
        similarity_service,
        recommendation_service,
        user_id
    )
    
    runs = 20

    no_cache_time = benchmark.benchmark_top_5(runs)
    # TODO: add benchmark for cache_time, after cache implementation - add warmup?

    print(f"\nUser {user_id} — Top 5 recommendations")
    print(f"No cache:  {no_cache_time:.6f}s")

if __name__ == "__main__":
    main()
