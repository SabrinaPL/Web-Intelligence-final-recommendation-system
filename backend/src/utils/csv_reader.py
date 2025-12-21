import csv

def read_csv(movies_file, ratings_file):
    files = [movies_file, ratings_file]
    
    if not all(isinstance(f, str) for f in files):
        raise TypeError("All file paths must be strings")
    
    if not all(f.strip() for f in files):
        raise ValueError("File paths cannot be empty")

    try: 
        # Load movies
        movies = {}
    
        with open(movies_file, newline="", encoding="utf-8") as f:
            reader = csv.reader(f, delimiter=",")
            next(reader) # I use this to skip the headers
        
            for row in reader:
                movie_id = int(row[0])
                title = row[1].strip('"')
                movies[movie_id] = title
            
        # Load ratings and extract users from ratings CSV
        users = {}
        ratings_by_user = {}
        ratings_by_movie = {movie_id: {} for movie_id in movies.keys()}
            
        with open(ratings_file, newline="", encoding="utf-8") as f:
            reader = csv.reader(f, delimiter=",")
            next(reader) # Skip header
        
            for row in reader:
                user_id = int(row[0])
                movie_id = int(row[1])
                rating = float(row[2])

                # Extract userId from ratings
                if user_id not in users:
                    users[user_id] = f"user_{user_id}"
                    ratings_by_user[user_id] = {}

                ratings_by_user[user_id][movie_id] = rating    
                ratings_by_movie[movie_id][user_id] = rating
                
        print(f"Loaded {len(movies)} movies, {len(users)} users, and ratings for {len(ratings_by_movie)} movies."   )
        
        print(ratings_by_movie)
                  
        return users, movies, ratings_by_user, ratings_by_movie
    
    except Exception as e:
        raise RuntimeError(f"Failed to read CSV files: {e}")