# Data Cleaning and Integration of IMDb and TMDb Movie Datasets

University of Stuttgart, Information Integration course (Winter 2024/25). Team project by Ahmed Eid and Omar Mellouli.

The project merges two movie sources into one schema:

- an IMDb CSV export with 9,957 movies (`IMBD.csv`)
- 10,000 movies pulled as JSON from the paginated TMDb REST API

## Files

| File | What it does |
|------|--------------|
| `imdb_filtering_cleaning.py` | Cleans the IMDb export with pandas. Regex turns years, durations, ratings and vote counts into typed columns, and a filter keeps 6 target genres. Writes `filtered_cleaned_movies.csv`. |
| `tmdb_cleaning.py` | Pulls movies from the TMDb discover endpoint page by page, maps genre IDs to names and writes `tmdb_movies_cleaned.json`. |
| `movies.json` | Raw TMDb data. |
| `Data Cleaning and Integration of IMDb and TMDb.pdf` | Project report, including the merge step (outer join on normalized titles). |

## Running it

```bash
pip install pandas requests
python imdb_filtering_cleaning.py

export TMDB_TOKEN=<your TMDb API read access token>
python tmdb_cleaning.py
```
