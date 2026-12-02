
import sqlite3
import psycopg
import os
from dotenv import load_dotenv

load_dotenv()

#Connect to SQLite
sqlite_conn = sqlite3.connect("movies.db")
sqlite_cursor = sqlite_conn.cursor()

#Retrieve saved movies
sqlite_cursor.execute("SELECT id, title, netflix_available FROM movies")
movies = sqlite_cursor.fetchall()

print(f"Found {len(movies)} movies in SQLite.")

#Connect to PostgreSQL
database_url = os.getenv("DATABASE_URL")

with psycopg.connect(database_url) as pg_conn:
    with pg_conn.cursor() as pg_cursor:

        #Insert movies into PostgreSQL
        for movie in movies:
            pg_cursor.execute(
                """
                INSERT INTO movies (id, title, netflix_available)
                VALUES (%s, %s, %s)
                ON CONFLICT (id) DO NOTHING
                """,
                movie
            )

sqlite_conn.close()

print("Migration complete!")
