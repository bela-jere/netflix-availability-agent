import sqlite3
import psycopg
import os
from dotenv import load_dotenv

load_dotenv()
connection = sqlite3.connect("movies.db")
DATABASE_URL = os.getenv("DATABASE_URL")

connection.execute("""
    CREATE TABLE IF NOT EXISTS movies (
        id INTEGER PRIMARY KEY,
        title TEXT NOT NULL,
        netflix_available INTEGER NOT NULL
    )
""")


#adds a movie to the database using the id, title, and availability
def add_movie(movie_id, movie_title, netflix_available):
    with psycopg.connect(DATABASE_URL) as connection:
        connection.execute('''
            INSERT INTO movies (id, title, netflix_available)
            VALUES (%s, %s, %s)
        ''', (movie_id, movie_title, netflix_available))
    
#returns all the movies as a list of tuples
def get_movies():
    with psycopg.connect(DATABASE_URL) as conn:
        with conn.cursor() as cursor:
            cursor.execute(
                "SELECT id, title, netflix_available FROM movies"
            )
            return cursor.fetchall()
    if len(movies) == 0:
        print("There are no movie in the database.")
    return movies
    
#deletes all movies from the table
def clear_movies():
    with psycopg.connect(DATABASE_URL) as connection:
        connection.execute("DELETE FROM movies")
    
#if netflix availability changes, change it in the database
def update_movie(movie_id, netflix_available):
    with psycopg.connect(DATABASE_URL) as connection:
        connection.execute('''
            UPDATE movies
            SET netflix_available = %s
            WHERE id = %s
        ''', (int(netflix_available), movie_id))
    

#deletes a specific movie
def delete_movie(movie_id):
    with psycopg.connect(DATABASE_URL) as connection:
        connection.execute('''
            DELETE FROM movies
            WHERE id = %s
        ''', (movie_id,))