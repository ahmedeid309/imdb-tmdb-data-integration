import pandas as pd
import re
import warnings

# Suppress warnings
warnings.filterwarnings('ignore')

# Set pandas display options
pd.set_option('display.max_columns', None)

# Load the CSV file
file_path = './IMBD.csv'  # Replace with your file path
movies_df = pd.read_csv(file_path)

# Fill missing values
movies_df.fillna('NAN', inplace=True)

# Clean 'year' column
movies_df['year'] = movies_df['year'].apply(lambda x: re.sub('[^0-9NAN-]', ' ', x))
movies_df['year'] = movies_df['year'].apply(lambda x: re.sub(r'[ ]+', ' ', x))

# Clean and convert 'duration' column
movies_df['duration'] = movies_df['duration'].apply(lambda x: x.split(' ')[0])
movies_df.rename(columns={'duration': 'duration(min)'}, inplace=True)
movies_df['duration(min)'].replace({'NAN': 0}, inplace=True)
movies_df['duration(min)'] = movies_df['duration(min)'].astype(int)

# Clean and convert 'rating' column
movies_df['rating'].replace({'NAN': 0}, inplace=True)
movies_df['rating'] = movies_df['rating'].astype(float)

# Clean and convert 'votes' column
movies_df['votes'].replace({'NAN': '0'}, inplace=True)
movies_df['votes'] = movies_df['votes'].apply(lambda x: re.sub('[^0-9]', '', x))
movies_df['votes'] = movies_df['votes'].astype(int)

# List of genres to filter
genres_to_filter = ["Action", "Adventure", "Comedy", "Crime", "Drama", "Horror"]

# Filter movies containing any of the specified genres
filtered_movies = movies_df[movies_df['genre'].str.contains('|'.join(genres_to_filter), na=False)]

# Save the filtered dataset to a new CSV file
output_file_path = 'filtered_cleaned_movies.csv'  # Replace with your desired output file name
filtered_movies.to_csv(output_file_path, index=False)

print("Filtering and Cleaning finished.")