# IMDb Movie Analyzer

This project analyzes a sample of the IMDb movie dataset (title.basics), taken from Kaggle. The dataset contains basic details about IMDb titles. The full file is about 747 MB, which is too big for GitHub, so this repo includes `movies_sample.csv`, made by keeping every 10th movie from the full file.

Its columns are tconst, titleType, primaryTitle, originalTitle, isAdult, startYear, endYear, runtimeMinutes and genres.

## Files

- `analyzer.py`: cleans the sample and prints the calculations
- `movies_sample.csv`: the sample dataset
- kaggle dataset: https://www.kaggle.com/datasets/fabriziocominetti/imdb-data

## How it works

1. `analyzer.py` reads `movies_sample.csv`.
2. It cleans the data: rows with a missing (`\N`) year or runtime are removed, numbers are converted from text to integers, runtimes above 300 minutes are removed as outliers, and a missing genre is labelled "Unknown".
3. The cleaned data goes through the calculations below using loops, dictionaries and NumPy.

## Calculations

1. Runtime statistics: average, median, minimum, maximum and standard deviation
2. Movies per decade
3. Top 5 genres by number of movies
4. Average runtime of each top genre
5. Longest and shortest movie


## How to run

Install NumPy:

```
py -m pip install numpy
```

Run the analyzer:

```
py analyzer.py
```

## Dataset

IMDb title.basics dataset from Kaggle. Add the dataset link here.


