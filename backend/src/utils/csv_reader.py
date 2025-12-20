import csv

def read_csv(users_file, movies_file, ratings_file):
    files = [users_file, movies_file, ratings_file]
    
    if not all(isinstance(f, str) for f in files):
        raise TypeError("All file paths must be strings")
    
    if not all(f.strip() for f in files):
        raise ValueError("File paths cannot be empty")

    try: 
        # Load movies
        movies = {}
    
        with open(movies_file, newline="", encoding="utf-8") as f:
            reader = csv.reader(f, delimiter=";")
            next(reader) # I use this to skip the headers
        
            for row in reader:
                movie_id = int(row[0])
                title = row[1].strip('"')
                movies[movie_id] = title
            
        # Load users
        users = {}
    
        with open(users_file, newline="", encoding="utf-8") as f:
            reader = csv.reader(f, delimiter=";")
            next(reader)
        
            for row in reader:
                user_id = int(row[0])
                user_name = row[1]
                users[user_id] = user_name
                
        # Here I decided to structure the data in ratings by user and by movie, to simplify later similarity computation        
        ratings_by_user = {user_id: {} for user_id in users.keys()}
        ratings_by_movie = {movie_id: {} for movie_id in movies.keys()}
            
        # Load ratings
        with open(ratings_file, newline="", encoding="utf-8") as f:
            reader = csv.reader(f, delimiter=";")
            next(reader)
        
            for row in reader:
                user_id = int(row[0])
                movie_id = int(row[1])
                rating = float(row[2])

                ratings_by_user[user_id][movie_id] = rating    
                ratings_by_movie[movie_id][user_id] = rating
                  
        return users, movies, ratings_by_user, ratings_by_movie
    
    except Exception as e:
        raise RuntimeError(f"Failed to read CSV files: {e}")