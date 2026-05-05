
import movie_storage_sql as storage
import requests
import random
from datetime import datetime


API_KEY = "c0772217"
BASE_URL = "http://www.omdbapi.com/"


def list_movies():
    """
    This function iterates through 'movies' and prints each with name and rating.
    """
    movie_amount = len(storage.get_movies())
    print(f"\n{movie_amount} movies in total")
    for movie, data in storage.get_movies().items():
        title = movie
        rating = round(float(data['rating']), 1)
        year = data['release_year']
        print(f"{title} ({year}) - {rating}/10")
    input("\nPress enter to continue ")


def list_sorted_by_rating():
    """
    This function iterates through 'movies', sorts them descendingly by their ratings
    and prints each with name, year and rating.
    """
    print("")
    sorted_movies = sorted(storage.get_movies().items(),
        key = lambda item: item[1]['rating'],
        reverse = True)
    for movie, data in sorted_movies:
        title = movie
        rating = round(float(data['rating']), 1)
        year = data['release_year']
        print(f"{title} ({year}) - {rating}/10")
    input("\nPress enter to continue ")


def list_sorted_by_year():
    """
    This function iterates through 'movies', sorts them descendingly by their years
    and prints each with name, year and rating.
    """
    print("")
    sorted_movies = sorted(storage.get_movies().items(),
        key = lambda item: item[1]['release_year'],
        reverse = False)
    for movie, data in sorted_movies:
        title = movie
        rating = round(float(data['rating']), 1)
        year = data['release_year']
        print(f"{title} ({year}) - {rating}/10")
    input("\nPress enter to continue ")


def ask_for_rating():
    """
    This function asks and returns a rating.
    It asks for a number input and sets it as new rating.
    If the number is not between 0 and 10 or is not a float, it asks again.
    """
    is_invalid_input = True
    while is_invalid_input:
        movie_rating = input("\nEnter new movie rating (0-10): ")
        try:
            if 0 <= float(movie_rating) <= 10:
                is_invalid_input = False
            else:
                print("Number must be between 0 and 10!")
        except ValueError:
            print("Invalid number!")
    return float(movie_rating)


def ask_for_year():
    """
    This function asks and returns a release year.
    It asks for a number input and sets it as new rating.
    If the number is not between 1888 (first movie) and today or is not a int, it asks again.
    """
    is_invalid_input = True
    while is_invalid_input:
        release_year = input("\nEnter the release year (1888-today): ")
        try:
            # The oldest movie in the world was made 1888.
            if 1888 <= int(release_year) <= datetime.now().year + 1:
                is_invalid_input = False
            else:
                print("Year must be between 1888 and today!")
        except ValueError:
            print("Invalid number!")
    return int(release_year)


def ask_for_minimum_rating():
    """
    This function asks and returns a rating.
    It asks for a number input and sets it as new rating.
    If the number is not between 0 and 10 or is not a float, it asks again.
    """
    is_invalid_input = True
    while is_invalid_input:
        movie_rating = input("\nEnter minimum rating (leave blank for no minimum rating): ")
        try:
            if movie_rating == "":
                movie_rating = 0
                is_invalid_input = False
            elif 0 <= float(movie_rating) <= 10:
                is_invalid_input = False
            else:
                print("Number must be between 0 and 10!")
        except ValueError:
            print("Invalid number!")
    return float(movie_rating)


def ask_for_start_or_end_year(start_or_end):
    """
    This function asks and returns a release year.
    It asks for a number input and sets it as new rating.
    If the number is not between 1888 (first movie) and today or is not a int, it asks again.
    """
    is_invalid_input = True
    while is_invalid_input:
        release_year = input(f"\nEnter {start_or_end} year (leave blank for no start year): ")
        try:
            if release_year == "":
                release_year = 0
            # The oldest movie in the world was made 1888.
            elif 1888 <= int(release_year) <= datetime.now().year + 1:
                is_invalid_input = False
            else:
                print("Year must be between 1888 and today!")
        except ValueError:
            print("Invalid number!")
    return int(release_year)


def ask_for_start_or_end_year_filter(start_or_end):
    """
    This function asks and returns a release year.
    It asks for a number input and sets it as new rating.
    If the number is not between 1888 (first movie) and today or is not a int, it asks again.
    """
    is_invalid_input = True
    while is_invalid_input:
        release_year = input(f"\nEnter {start_or_end} year (leave blank for no {start_or_end} year): ")
        try:
            if release_year == "":
                release_year = 0
                is_invalid_input = False
            # The oldest movie in the world was made 1888.
            elif 1888 <= int(release_year) <= datetime.now().year + 1:
                is_invalid_input = False
            else:
                print("Year must be between 1888 and today!")
        except ValueError:
            print("Invalid number!")
    return int(release_year)


def add_movie():
    """
    This function adds new 'movie' data into 'movies'. It asks for a string for its
    name and afterwards for a number for its rating. Then it is added to 'movies'.
    """
    movie_name = ""
    while movie_name == "":
        movie_name = input("\nEnter new movie name: ")
    rating = ask_for_rating()
    release_year = ask_for_year()
    storage.add_movie(movie_name, release_year, rating)
    print(f"Movie '{movie_name}' successfully added!\n")


def add_movie_with_api():
    """
    This function adds new 'movie' data into 'movies'. It asks for a string for its
    name and afterwards for a number for its rating. Then it is added to 'movies'.
    """
    movie_name = input("\nEnter movie name: ")

    movies = storage.get_movies()
    if movie_name in movies:
        print(f"\nMovie '{movie_name}' already exists in database!")
        return

    movie_data = fetch_movie_from_api(movie_name)

    if movie_data is None:
        print("Movie not found or API error.")
        return

    storage.add_movie(
        movie_data["title"],
        movie_data["year"],
        movie_data["rating"],
        movie_data["poster"]
    )


def fetch_movie_from_api(title):
    """
    This function creates and sends a request to https://www.omdbapi.com/ using the API key.
    """
    try:
        response = requests.get(BASE_URL, params={
            "apikey": API_KEY,
            "t": title
        })

        data = response.json()

        if data.get("Response") == "False":
            return None

        return {
            "title": data.get("Title"),
            "year": int(data.get("Year")),
            "rating": float(data.get("imdbRating")) if data.get("imdbRating") != "N/A" else 0,
            "poster": data.get("Poster")
        }

    except requests.exceptions.RequestException:
        print("Error: Could not connect to OMDb API.")
        return None


def delete_movie():
    """
    This function removes data from 'movies'. It asks for a string for the movie name
    and removes it. If the movie does not exist, it ignores the procedure.
    """
    movie_name = input("\nEnter movie name to delete: ")
    storage.delete_movie(movie_name)
    input("\nPress enter to continue")


def update_movie():
    """
    This function changes data from 'movies'. It asks for a string for its name and
    afterwards for a number for its new rating. The new rating number will be
    changed in the 'movies' dictionary.
    """
    movie_name = input("\nEnter movie name to update: ")
    rating = ask_for_rating()
    storage.update_movie(movie_name, rating)
    input("\nPress enter to continue")


def show_stats():
    """
    This function calculates and prints relevant values of the list: Average rating,
    median rating, best rating, worst rating, best movie and worst movie.
    """
    average_rating = 0
    median_rating = 0
    best_rating = -1
    worst_rating = 99
    best_movie = 0
    worst_movie = 0

    for movie, data in storage.get_movies().items():
        average_rating += data['rating']
        if best_rating < data['rating']:
            best_rating = data['rating']
            best_movie = movie
        if worst_rating > data['rating']:
            worst_rating = data['rating']
            worst_movie = movie
    average_rating /= len(storage.get_movies())
    average_rating = round(average_rating, 2)

    movies_length = len(storage.get_movies())
    sorted_ratings = sorted(data['rating'] for data in storage.get_movies().values())
    if movies_length % 2 == 0:
        median_rating = (sorted_ratings[movies_length//2] + sorted_ratings[movies_length//2 - 1]) / 2
    else:
        median_rating = sorted_ratings[movies_length//2]

    print(f"\nAverage rating: {average_rating}")
    print(f"Median rating: {median_rating}")
    print(f"Best movie: {best_movie}, {best_rating}")
    print(f"Worst movie: {worst_movie}, {worst_rating}")
    input("\nPress enter to continue")


def show_random_movie():
    """
    This function generates a random number and prints a random movie and its rating
    of 'movies' with the number as index.
    """
    random_number = random.randint(0, int(len(storage.get_movies()) - 1))
    title = list(storage.get_movies())[random_number]
    rating = round(float(storage.get_movies()[title]['rating']), 1)
    year = storage.get_movies()[title]['release_year']
    print(f"\nYour movie for tonight: '{title}' ({year}), it's rated {rating}.")
    input("\nPress enter to continue")


def search_for_movie():
    """
    This function asks for a string and searches any data of 'movies' with matching
    characters. It compares with '.lower()' to ignore word cases.
    """
    movie_name = input("\nEnter part of movie name: ")
    for movie, data in storage.get_movies().items():
        if movie_name.lower() in movie.lower():
            title = movie
            rating = round(float(data['rating']), 1)
            year = data['release_year']
            print(f"{title} ({year}): {rating}/10")
    input("\nPress enter to continue ")


def filter_movies():
    """
    This function asks for filters and shows all movies matching those.
    """
    minimum_rating = ask_for_minimum_rating()
    start_year = ask_for_start_or_end_year_filter("start")
    end_year = ask_for_start_or_end_year_filter("end")

    if start_year == 0:
        start_year = 1888
    if end_year == 0:
        end_year = datetime.now().year + 1

    filtered_movies = {
            movie: data
            for movie, data in storage.get_movies().items()
            if data['rating'] >= minimum_rating
            and data['release_year'] >= start_year
            and data['release_year'] <= end_year
        }
    print("")
    for movie, data in filtered_movies.items():
        title = movie
        rating = round(float(data['rating']), 1)
        year = data['release_year']
        print(f"{title} ({year}): {rating}/10")
    input("\nPress enter to continue ")


def generate_website():
    """
    This function takes the database andcreates a website based on index_template.html
    """
    movies = storage.get_movies()

    with open("_static/index_template.html", "r", encoding="utf-8") as file:
        html_content = file.read()

    html_content = html_content.replace(
        "__TEMPLATE_TITLE__",
        "My Movie App"
    )

    movie_items = ""

    for title, data in movies.items():
        movie_items += f"""
        <li>
            <div class="movie">
                <img class="movie-poster" src="{data.get('poster', '')}" />
                <div class="movie-title">{title}</div>
                <div class="movie-year">{data['release_year']}</div>
            </div>
        </li>
        """
    html_content = html_content.replace(
        "__TEMPLATE_MOVIE_GRID__",
        movie_items
    )
    with open("index.html", "w", encoding="utf-8") as file:
        file.write(html_content)

    print("Website was generated successfully.")


def show_menu():
    """
    This function prints a list of menu options and asks for a number, which option
    the user wants to use. Accordingly to the choice, specific functions will be called.
    """
    print("\nMenu:")
    print("0. Exit")
    print("1. List movies")
    print("2. Add movie")
    print("3. Delete movie")
    print("4. Update movie")
    print("5. Stats")
    print("6. Random movie")
    print("7. Search movie")
    print("8. Movies sorted by rating")
    print("9. Movies sorted by year")
    print("10. Filter movies")
    print("11. Generate website")
    menu_choice = input("\nEnter choice (1-10): ")
    if menu_choice == "0":
        print("\nGood Bye!\n\n")
        exit()
    if menu_choice == "1":
        list_movies()
    elif menu_choice == "2":
      add_movie_with_api()
    elif menu_choice == "3":
        delete_movie()
    elif menu_choice == "4":
        update_movie()
    elif menu_choice == "5":
        show_stats()
    elif menu_choice == "6":
        show_random_movie()
    elif menu_choice == "7":
        search_for_movie()
    elif menu_choice == "8":
        list_sorted_by_rating()
    elif menu_choice == "9":
        list_sorted_by_year()
    elif menu_choice == "10":
        filter_movies()
    elif menu_choice == "11":
        generate_website()
    else:
        show_menu()


def main():
    """
    The main function, called once at start.
    """
    print("********** My Movies Database **********")
    while True:
        show_menu()


if __name__ == "__main__":
    main()