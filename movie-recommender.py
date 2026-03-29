movie_tastes = {
    "Aayush": ["The Matrix", "Inception", "Interstellar"],
    "sanat": ["Inception", "Interstellar", "Batman"],
    "raghav": ["The Matrix", "Batman", "Superman"],
    "You": ["The Matrix", "Inception"] 
}

def find_movie_twin_and_recommend(target_person, all_users_data):
    print(f" Let's find a great movie for {target_person}...\n")
    
    watched_movies = set(all_users_data[target_person])
    
    movie_twin = None
    highest_shared_movies = 0

    for person, their_movies in all_users_data.items():
        
        if person == target_person:
            continue 

        shared_movies = watched_movies.intersection(set(their_movies))
        match_score = len(shared_movies)

        if match_score > highest_shared_movies:
            highest_shared_movies = match_score
            movie_twin = person

    print(f" Found a Movie Twin! Tastes match perfectly with {movie_twin} (Score: {highest_shared_movies})")
    
    twin_movies = set(all_users_data[movie_twin])
    new_movies_to_watch = twin_movies - watched_movies

    if new_movies_to_watch:
        print(f" AI Recommendation: Grab some popcorn, you should definitely watch {list(new_movies_to_watch)}")
    else:
        print(" It looks like you and your twin have watched exactly the same things. No new recommendations right now!")

find_movie_twin_and_recommend("You", movie_tastes)
