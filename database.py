import sqlite3

connection = sqlite3.connect("movies.db")

connection.execute("""
    CREATE TABLE IF NOT EXISTS movies (
        id INTEGER PRIMARY KEY,
        title TEXT NOT NULL,
        netflix_available INTEGER NOT NULL
    )
""")


#adds a movie to the database using the id, title, and availability
def add_movie(movie_id, movie_title, netflix_available):
    connection = sqlite3.connect("movies.db")
    connection.execute('''
        INSERT INTO movies(id, title, netflix_available)
        VALUES(?, ?, ?)
        ''',
        (movie_id, movie_title, netflix_available)
    )
    connection.commit()
    connection.close()
    
#returns all the movies as a list of tuples
def get_movies():
    connection = sqlite3.connect("movies.db")
    cursor = connection.execute("SELECT * FROM movies")
    movies = cursor.fetchall()
    if len(movies) == 0:
        print("There are no movies in the database")
    #connection.commit()
    connection.close()
    return movies
    
#deletes all contents of the table
def clear_movies():
    connection = sqlite3.connect("movies.db")
    #connection.execute("DELETE FROM movies")
    connection.execute("DROP TABLE movies")
    connection.commit()
    connection.close()
    
#if netflix availability changes it in the database
def update_movie(movie_id, netflix_available):
    #checks all the rows of the database
    connection = sqlite3.connect("movies.db")
    connection.execute('''
        UPDATE movies
        SET netflix_available = ?
        WHERE id = ?
        ''',
        (netflix_available, movie_id)
    )
    connection.commit()
    connection.close()

def delete_movie(movie_id):
    connection = sqlite3.connect("movies.db")
    connection.execute('''
        DELETE FROM movies
        WHERE id = ?     
        ''',
        (movie_id,)
    )
    connection.commit()
    connection.close()
    
# cursor = connection.execute("SELECT * FROM movies")
# movies = cursor.fetchall()
# for movie in movies:
#     print (movie[1], movie[2])

# connection.commit()
# connection.close()