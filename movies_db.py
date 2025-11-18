# movies_db.py
import random

movies = {
    "The Shawshank Redemption": 9.5,
    "Pulp Fiction": 8.8,
    "The Room": 3.6,
    "The Godfather": 9.2,
    "The Godfather: Part II": 9.0,
    "The Dark Knight": 9.0,
    "12 Angry Men": 8.9,
    "Everything Everywhere All At Once": 8.9,
    "Forrest Gump": 8.8,
    "Star Wars: Episode V": 8.7
}


def print_menu():
    print("********** My Movies Database **********")
    print("1. List movies")
    print("2. Add movie")
    print("3. Delete movie")
    print("4. Update movie")
    print("5. Show stats")
    print("6. Random movie")
    print("7. Search movie")
    print("8. Sort movies by rating")
    print("9. Quit")


def list_movies():
    if not movies:
        print("No movies in database.")
        return
    print("Movies:")
    for title, rating in movies.items():
        print(f"{title}: {rating}")
    print(f"Total movies: {len(movies)}")


def add_movie():
    title = input("Enter movie title: ").strip()
    if not title:
        print("Title cannot be empty.")
        return
    if title in movies:
        print("Movie already exists. Use the update option to change its rating.")
        return

    rating_input = input("Enter movie rating (1-10): ").strip()
    try:
        rating = float(rating_input)
    except ValueError:
        print("Invalid rating. Please enter a number like 8.5 or 7.")
        return

    if 1 <= rating <= 10:
        movies[title] = rating
        print("Movie added.")
    else:
        print("Rating must be between 1 and 10.")


def delete_movie():
    title = input("Enter movie title to delete: ").strip()
    if title in movies:
        del movies[title]
        print("Movie deleted.")
    else:
        print("Movie not found.")


def update_movie():
    title = input("Enter movie title to update: ").strip()
    if title in movies:
        rating_input = input("Enter new rating (1-10): ").strip()
        try:
            rating = float(rating_input)
        except ValueError:
            print("Invalid rating.")
            return
        movies[title] = rating
        print("Movie updated.")
    else:
        print("Movie not found.")


def show_stats():
    if not movies:
        print("No movies to show stats for.")
        return

    ratings = list(movies.values())
    average = sum(ratings) / len(ratings)

    sorted_ratings = sorted(ratings)
    n = len(sorted_ratings)
    if n % 2 == 1:
        median = sorted_ratings[n // 2]
    else:
        median = (sorted_ratings[n // 2 - 1] + sorted_ratings[n // 2]) / 2

    highest = max(sorted_ratings)
    lowest = min(sorted_ratings)

    print(f"Average rating: {average:.2f}")
    print(f"Median rating: {median:.2f}")

    print("Best movie(s):")
    for title, r in movies.items():
        if r == highest:
            print(f"{title} ({r})")

    print("Worst movie(s):")
    for title, r in movies.items():
        if r == lowest:
            print(f"{title} ({r})")


def random_movie():
    if not movies:
        print("No movies in database.")
        return
    title = random.choice(list(movies.keys()))
    print(f"Random movie: {title}, Rating: {movies[title]}")


def search_movie():
    part = input("Enter part of the movie name: ").strip().lower()
    found = False
    for title, rating in movies.items():
        if part in title.lower():
            print(f"{title}: {rating}")
            found = True
    if not found:
        print("No matching movies found.")


def sort_movies_by_rating():
    if not movies:
        print("No movies to sort.")
        return
    sorted_list = sorted(movies.items(), key=lambda x: x[1], reverse=True)
    for title, rating in sorted_list:
        print(f"{title}: {rating}")


def main():
    while True:
        print_menu()
        choice = input("Enter choice (1-9): ").strip()
        if choice == '1':
            list_movies()
        elif choice == '2':
            add_movie()
        elif choice == '3':
            delete_movie()
        elif choice == '4':
            update_movie()
        elif choice == '5':
            show_stats()
        elif choice == '6':
            random_movie()
        elif choice == '7':
            search_movie()
        elif choice == '8':
            sort_movies_by_rating()
        elif choice == '9' or choice.lower() in ('q', 'quit', 'exit'):
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Enter a number between 1 and 9.")


if __name__ == "__main__":
    main()
