import pandas as pd
# Load dataset
df = pd.read_csv(r"C:\Users\upput\OneDrive\Desktop\persistance\project\imdb_movies.csv")
print(df)
# === Clean and Normalize Columns ===
df.columns = [col.strip().lower().replace(" ", "_") for col in df.columns]
df.rename(columns={
    'names': 'movie_title',
    'date_x': 'release_date',
    'score': 'imdb_rating',
    'overview': 'description',
    'crew': 'director_name',
    'orig_title': 'original_title',
    'orig_lang': 'original_language',
    'budget_x': 'budget',
    'country': 'production_country'
}, inplace=True)

print("Available columns after normalization:", df.columns.tolist())

# === Basic Cleaning ===
df.drop_duplicates(inplace=True)
df.dropna(subset=['movie_title', 'release_date', 'genre', 'imdb_rating'], inplace=True)

df['imdb_rating'] = pd.to_numeric(df['imdb_rating'], errors='coerce')
df['release_date'] = pd.to_datetime(df['release_date'], errors='coerce')
df['release_year'] = df['release_date'].dt.year
df['budget'] = pd.to_numeric(df.get('budget', 0), errors='coerce')
df['revenue'] = pd.to_numeric(df.get('revenue', 0), errors='coerce')

df['director_name'] = df.get('director_name', pd.Series(['Unknown'] * len(df))).fillna('Unknown')
df['genre'] = df['genre'].fillna('Unknown')
df['movie_title'] = df['movie_title'].astype(str).str.replace(r'[\x00-\x1F\x7F-\x9F]', '', regex=True)

# Truncate long text fields to fit MySQL limits if needed
df['movie_title'] = df['movie_title'].apply(lambda x: x[:255] if isinstance(x, str) else x)
df['director_name'] = df['director_name'].apply(lambda x: x[:65535] if isinstance(x, str) else x)
df['description'] = df['description'].apply(lambda x: x[:65535] if isinstance(x, str) else x)
df['original_title'] = df['original_title'].apply(lambda x: x[:255] if isinstance(x, str) else x)
df['status'] = df['status'].apply(lambda x: x[:100] if isinstance(x, str) else x)
df['original_language'] = df['original_language'].apply(lambda x: x[:100] if isinstance(x, str) else x)
df['production_country'] = df['production_country'].apply(lambda x: x[:100] if isinstance(x, str) else x)

# Filter valid data
df = df[df['release_year'].notna()]
df = df[df['release_year'] <= 2025]
df = df[df['imdb_rating'] > 0]
df.dropna(thresh=5, inplace=True)
df.reset_index(drop=True, inplace=True)

print("\nCleaned Data Preview:")
print(df.head())
print(f"\nTotal rows after cleaning: {len(df)}")

# Save cleaned dataset
df.to_csv("cleaned_movie_dataset.csv", index=False)
print("Data cleaning completed and saved as cleaned_movie_dataset.csv")