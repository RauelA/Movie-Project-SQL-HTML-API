import json
import os

def get_movies():
  """
  Gets all movies from the JSON file (data.json).
  """
  file_path = os.path.join(os.path.dirname(__file__), "data.json")
  with open(file_path, "r") as file:
    data = json.load(file)
  return data


def save_movies(movies):
  """
  Gets all your movies as an argument and saves them to the JSON file.
  """
  file_path = os.path.join(os.path.dirname(__file__), "data.json")
  with open(file_path, "w") as file:
    json.dump(movies, file, indent=2)


def add_movie(title, year, rating):
  """
  Adds a movie to the movies database.
  Loads the information from the JSON file, add the movie,
  and saves it. The function doesn't need to validate the input.
  """
  file_path = os.path.join(os.path.dirname(__file__), "data.json")
  with open(file_path, "r", encoding="utf-8") as file:
    movies = json.load(file)
  movies[title] = {"rating": rating, "release_year": year}
  with open(file_path, "w", encoding="utf-8") as file:
    json.dump(movies, file, indent=2)


def delete_movie(title):
  """
  Deletes a movie from the movies database.
  Loads the information from the JSON file, deletes the movie,
  and saves it. The function doesn't need to validate the input.
  """
  movies = get_movies()
  if title in movies:
    del movies[title]
    save_movies(movies)
  else:
    print("\nMovie not in database...\n")

def update_movie(title, rating):
  """
  Updates a movie from the movies database.
  Loads the information from the JSON file, updates the movie,
  and saves it. The function doesn't need to validate the input.
  """
  movies = get_movies()
  if title in movies:
    release_year = movies[title]["release_year"]
    del movies[title]
    save_movies(movies)
  add_movie(title, release_year, rating)
  

print(get_movies())

