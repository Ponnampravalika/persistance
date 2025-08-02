import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import sys
from sqlalchemy import create_engine
from urllib.parse import quote_plus

sns.set(style="whitegrid")

# SQLAlchemy MySQL connection
password = quote_plus("@@Aravind1$$")  # Encode special characters
engine = create_engine(f"mysql+mysqlconnector://root:{password}@localhost/imdb_movies_dataset_db")

# === Query Fetch Function ===
def fetch_data(query):
    return pd.read_sql(query, engine)

# 1. Top Rated Movies
def top_rated_movies():
    query = """
        SELECT movie_title, imdb_rating
        FROM imdb_movies
        WHERE imdb_rating IS NOT NULL
        ORDER BY imdb_rating DESC
        LIMIT 10
    """
    df = fetch_data(query)
    print(df)
    plt.figure(figsize=(10, 6))
    sns.barplot(data=df, x='imdb_rating', y='movie_title', palette='viridis')
    plt.title("Top 10 Rated Movies")
    plt.tight_layout()
    plt.show()

# 2. Average Rating by Year
def average_rating_by_year():
    query = """
        SELECT release_year, ROUND(AVG(imdb_rating), 2) AS avg_rating
        FROM imdb_movies
        WHERE release_year IS NOT NULL
        GROUP BY release_year
        ORDER BY release_year
    """
    df = fetch_data(query)
    print(df)
    plt.figure(figsize=(12, 6))
    sns.lineplot(data=df, x='release_year', y='avg_rating', marker='o')
    plt.title("Average IMDB Rating by Year")
    plt.tight_layout()
    plt.show()

# 3. Most Productive Directors
def most_productive_directors():
    query = """
        SELECT director_name, COUNT(*) AS movie_count
        FROM imdb_movies
        GROUP BY director_name
        ORDER BY movie_count DESC
        LIMIT 10
    """
    df = fetch_data(query)
    print(df)
    plt.figure(figsize=(10, 6))
    sns.barplot(data=df, x='movie_count', y='director_name', palette='mako')
    plt.title("Top 10 Most Productive Directors")
    plt.tight_layout()
    plt.show()

# 4. Top Languages
def top_languages():
    query = """
        SELECT original_language, COUNT(*) AS movie_count
        FROM imdb_movies
        GROUP BY original_language
        ORDER BY movie_count DESC
        LIMIT 10
    """
    df = fetch_data(query)
    print(df)
    plt.figure(figsize=(10, 6))
    sns.barplot(data=df, x='movie_count', y='original_language', palette='rocket')
    plt.title("Top 10 Languages Used in Movies")
    plt.tight_layout()
    plt.show()

# 5. Most Profitable Movies
def top_profitable_movies():
    query = """
        SELECT movie_title, budget, revenue, (revenue - budget) AS profit
        FROM imdb_movies
        WHERE budget IS NOT NULL AND revenue IS NOT NULL
        ORDER BY profit DESC
        LIMIT 10
    """
    df = fetch_data(query)
    print(df)
    plt.figure(figsize=(12, 6))
    sns.barplot(data=df, x='profit', y='movie_title', palette='crest')
    plt.title("Top 10 Most Profitable Movies")
    plt.tight_layout()
    plt.show()

# 6. High Budget vs High Rating
def high_budget_vs_rating():
    query = """
        SELECT movie_title, imdb_rating, budget
        FROM imdb_movies
        WHERE imdb_rating IS NOT NULL AND budget IS NOT NULL
        ORDER BY imdb_rating DESC
        LIMIT 10
    """
    df = fetch_data(query)
    print(df)
    plt.figure(figsize=(10, 6))
    sns.scatterplot(data=df, x='budget', y='imdb_rating', hue='movie_title', palette='tab10', s=100)
    plt.title("High Budget & High Rated Movies")
    plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
    plt.tight_layout()
    plt.show()

# 7. Recent Highly Rated Movies
def recent_highly_rated_movies():
    query = """
        SELECT movie_title, release_year, imdb_rating
        FROM imdb_movies
        WHERE release_year > 2015 AND imdb_rating > 7
        ORDER BY imdb_rating DESC
        LIMIT 10
    """
    df = fetch_data(query)
    print(df)
    plt.figure(figsize=(10, 6))
    sns.barplot(data=df, x='imdb_rating', y='movie_title', palette='flare')
    plt.title("Top Rated Movies (After 2015)")
    plt.tight_layout()
    plt.show()

# 8. Movie Count by Status
def movie_count_by_status():
    query = """
        SELECT status, COUNT(*) AS total
        FROM imdb_movies
        GROUP BY status
        ORDER BY total DESC
    """
    df = fetch_data(query)
    print(df)
    plt.figure(figsize=(8, 6))
    sns.barplot(data=df, x='total', y='status', palette='coolwarm')
    plt.title("Movie Count by Status")
    plt.tight_layout()
    plt.show()

# 9. Avg Budget and Revenue by Language
def budget_revenue_by_language():
    query = """
        SELECT original_language, 
               ROUND(AVG(budget), 2) AS avg_budget,
               ROUND(AVG(revenue), 2) AS avg_revenue
        FROM imdb_movies
        WHERE budget IS NOT NULL AND revenue IS NOT NULL
        GROUP BY original_language
        ORDER BY avg_revenue DESC
        LIMIT 10
    """
    df = fetch_data(query)
    print(df)
    df.plot(x='original_language', y=['avg_budget', 'avg_revenue'], kind='bar', figsize=(10, 6), color=['#1f77b4', '#ff7f0e'])
    plt.title("Avg Budget & Revenue by Language")
    plt.ylabel("Amount")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

# 10. Movies by Country
def movies_by_country():
    query = """
        SELECT production_country, COUNT(*) AS total
        FROM imdb_movies
        GROUP BY production_country
        ORDER BY total DESC
        LIMIT 10
    """
    df = fetch_data(query)
    print(df)
    plt.figure(figsize=(10, 6))
    sns.barplot(data=df, x='total', y='production_country', palette='cubehelix')
    plt.title("Top 10 Countries by Number of Movies")
    plt.tight_layout()
    plt.show()

# === Menu Function ===
def menu():
    while True:
        print("\n\U0001F3AC IMDb Data Visualization Menu")
        print("1. Top Rated Movies")
        print("2. Average Rating by Year")
        print("3. Most Productive Directors")
        print("4. Top Languages in Movies")
        print("5. Most Profitable Movies")
        print("6. High Budget vs High Ratings")
        print("7. Recent Highly Rated Movies")
        print("8. Movie Count by Status")
        print("9. Avg Budget & Revenue by Language")
        print("10. Movies by Country")
        print("11. Exit")

        choice = input("\U0001F449 Enter your choice (1-11): ")

        match choice:
            case '1': top_rated_movies()
            case '2': average_rating_by_year()
            case '3': most_productive_directors()
            case '4': top_languages()
            case '5': top_profitable_movies()
            case '6': high_budget_vs_rating()
            case '7': recent_highly_rated_movies()
            case '8': movie_count_by_status()
            case '9': budget_revenue_by_language()
            case '10': movies_by_country()
            case '11':
                print("Exiting.")
                sys.exit()
            case _: print("Invalid choice. Please enter a number between 1 and 11.")

# Run if executed directly
if __name__ == "__main__":
    menu()
