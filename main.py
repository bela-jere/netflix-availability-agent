import os
import requests
import sqlite3
from dotenv import load_dotenv
from database import add_movie, get_movies, clear_movies, update_movie, delete_movie
from notifications import send_message

load_dotenv()
api_key = os.getenv("WATCHMODE_API_KEY")

def find_movie_watchmode(movie_name):
    search_url = "https://api.watchmode.com/v1/search/"
    
    #retriving movie or show name to return id, name, and year. 
    response = requests.get(
        search_url,
        params={
            "apiKey": api_key,
            "search_field": "name",
            "search_value": movie_name
        },
        timeout=15
    )   
    response.raise_for_status()   
    print(response.status_code)
    data = (response.json())
    return(data)

#finds availability of chosen movie on streaming in the US
def find_netflix_availability(movie_id):
    url = f'https://api.watchmode.com/v1/title/{movie_id}/sources/'
    response = requests.get(
        url,
        headers={"X-API-Key": api_key},
        params={"regions": "US"},
        timeout=15
    )
    response.raise_for_status()
    print(response.status_code)
    
    #prints TRUE if chosen movie is availbale on netflix with subscription, FALSE if not
    streaming_data = response.json()
    #print(streaming_data)
    netflix_available = False
    
    for item in streaming_data:
        if(item['name'] == 'Netflix' and item['type'] == 'sub'):
            netflix_available = True

    print(netflix_available)
    return netflix_available

#updates the netflix_availability  
def check_watchlist():
    movies = get_movies()
    
    for movie in movies:
        movie_id = movie[0]  
        movie_name = movie[1] 
        availability = movie[2]
        print(movie)
    
        #finds availability of chosen movie on streaming in the US
        netflix_available = find_netflix_availability(movie_id)
        if netflix_available is None:
            print(f"Could not check {movie_name}.")
            continue
        
        if netflix_available != availability:
            if netflix_available == 1:
                print(f'{movie_name} is now available on netlfix!')
                send_message(movie_name)
            elif netflix_available == 0: 
                print(f'{movie_name} was removed from netflix :(')
            update_movie(movie_id, netflix_available) 

def main(): 
    print("1. Add a movie/show")
    print("2. Print the list of movies/shows")
    print("3. Delete the table")
    print("4. Update a movie availabilty")
    print("5. Delete a movie from the list")
    choice = input("What would you like to do?")

    match choice:
        case "1": 
            #add a movie to the db 
            movie_name = input("Enter a movie or show title: ")
            data = find_movie_watchmode(movie_name)
            
            #prints the names of all movies with years
            for index, movie in enumerate(data['title_results'], start=1):
                print(f"{index}) {movie['name']}, {movie['year']}")
                
            #asks user which movie from provided list
            movie_choice = int(input("Which movie?")) #user enters an index number 
            if (movie_choice > len(data['title_results']) or movie_choice == 0):
                print("ERROR: INVALID SELECTION")
                exit()
            
            #stores and prints id of users chosen movie 
            movie_id = data['title_results'][movie_choice-1]['id']
            movie_title = data['title_results'][movie_choice-1]['name']
            print(movie_title)
            print(movie_id)

            #enters user's movie data (id, title, netflix availability) -> only if it isn't already in netflix
            netflix_available = find_netflix_availability(movie_id)
            if(netflix_available == False):
                add_movie(movie_id, movie_title, netflix_available)
        case "2":
            #retrive a list of all the movies in the db 
            connection = sqlite3.connect("movies.db")
            movies = get_movies()
            for movie in movies:
                print(movie)
        case "3":
            #delete the movies in the table
            connection = sqlite3.connect("movies.db")
            clear_movies()
            movies = get_movies()
            for movie in movies:
                print(movie)
        case "4":    
            check_watchlist()
                
        case "5":
            #deletes on entry of the table
            connection = sqlite3.connect("movies.db")
            movies = get_movies()
            for movie in movies:
                print(movie)
                
            choice = input("Which movie would you like to delete? (Enter the id): ")
            for movie in movies:
                if choice == movie[1]:
                    delete_movie(movie[0])

            movies = get_movies()
            print("New movie list:")
            for movie in movies:
                print(movie)
        case _:
            #Invlaid selection
            exit()

if __name__ == "__main__":
    main()












        











