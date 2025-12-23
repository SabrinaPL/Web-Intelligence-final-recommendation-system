import os
import csv
from src.utils.csv_reader import read_csv
from src.services.algorithm_service import AlgorithmService
from src.services.movies_filtering_service import MoviesFilteringService
from src.services.recommendation_service import RecommendationService
from src.services.similarity_service import SimilarityService
from test.benchmarks.recommendation_benchmark import RecommendationBenchmark

def save_results_as_csv(filename, data, headers=None):
    os.makedirs(os.path.dirname(filename), exist_ok=True) # Create results folder if there is none already
    write_headers = not os.path.exists(filename)
    
    with open(filename, mode="a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=headers)
        if write_headers and headers:
            writer.writeheader()
        writer.writerow(data)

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

    no_cache_time = benchmark.benchmark_top_5(runs, warmup=False)
    with_cache_time = benchmark.benchmark_top_5(runs, warmup=True)

    print(f"\nUser {user_id} — Top 5 recommendations")
    print(f"No cache:  {no_cache_time:.6f}s")
    print(f"With cache: {with_cache_time:.6f}s")
    
    # Save results
    results_file = "test/results/benchmark_results.csv"
    headers = ["user_id", "runs", "no_cache_time", "with_cache_time"]
    row = {
        "user_id": user_id,
        "runs": runs,
        "no_cache_time": f"{no_cache_time:.6f}s",
        "with_cache_time": f"{with_cache_time:.6f}s"
    }
    save_results_as_csv(results_file, row, headers)

if __name__ == "__main__":
    main()
