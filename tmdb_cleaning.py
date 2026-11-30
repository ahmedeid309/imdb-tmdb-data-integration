import os
import requests
import pandas as pd
import re
import json

# Define the base URL and headers for the API
BASE_URL = "https://api.themoviedb.org/3/discover/movie"
HEADERS = {
    "Authorization": f"Bearer {os.environ['TMDB_TOKEN']}",
    "accept": "application/json",
}

# Define the parameters (including genres and initial page)
PARAMS = {
    "with_genres": "28|12|35|80|18|27",  # Action, Adventure, Comedy, Crime, Drama, Horror
    "page": 1,  # Start with the first page
}

# Define a comprehensive mapping of genre IDs to names
GENRE_MAP = {
    28: "Action", 16: "Animated", 99: "Documentary", 18: "Drama",
    10751: "Family", 14: "Fantasy", 36: "History", 35: "Comedy",
    10752: "War", 80: "Crime", 10402: "Music", 9648: "Mystery",
    10749: "Romance", 878: "Sci-Fi", 27: "Horror", 10770: "TV Movie",
    53: "Thriller", 37: "Western", 12: "Adventure"
}


# Function to fetch all pages
def fetch_all_pages(base_url, headers, params):
    all_results = []
    page = 1

    while True:
        params["page"] = page
        response = requests.get(base_url, headers=headers, params=params)

        if response.status_code != 200:
            print(f"Error: {response.status_code} - {response.text}")
            break

        data = response.json()
        all_results.extend(data.get("results", []))

        total_pages = data.get("total_pages", 1)
        print(f"Fetched page {page}/500")

        if page >= 500:
            break

        page += 1

    return all_results


# Fetch data
all_movies = fetch_all_pages(BASE_URL, HEADERS, PARAMS)

# Print the number of movies retrieved
print(f"Total movies fetched: {len(all_movies)}")

# Convert data to DataFrame
movies_df = pd.DataFrame(all_movies)

# Fill missing values
movies_df.fillna('NAN', inplace=True)

# Map genre IDs to full names
movies_df['genres'] = movies_df['genre_ids'].apply(
    lambda ids: ', '.join([GENRE_MAP.get(genre_id, "Unknown") for genre_id in ids])
    if isinstance(ids, list) else 'Unknown'
)

# Align column names to match IMDb
movies_df.rename(columns={
    'release_date': 'year',
    'vote_average': 'rating',
    'vote_count': 'votes'
}, inplace=True)

# Format 'year' to only include the year
movies_df['year'] = movies_df['year'].apply(
    lambda x: x.split('-')[0] if isinstance(x, str) else 'NAN'
)

# Clean and convert 'votes' to integer
movies_df['votes'] = movies_df['votes'].apply(
    lambda x: re.sub('[^0-9]', '', str(x))
).astype(int)

# Convert DataFrame back to JSON
cleaned_movies_json = movies_df.to_dict(orient='records')

# Save cleaned dataset as JSON
output_file_path = 'tmdb_movies_cleaned.json'
with open(output_file_path, 'w') as f:
    json.dump(cleaned_movies_json, f, indent=4)

print(f"Cleaned TMDb dataset saved to: {output_file_path}")
