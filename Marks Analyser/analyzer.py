# analyzer.py
import csv
import numpy as np


def read_file(filename):
    rows = []
    with open(filename, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            rows.append(row)
    return rows


def clean_data(rows):
    cleaned = []
    for row in rows:
        if row["startYear"] == "\\N" or row["runtimeMinutes"] == "\\N":
            continue
        row["startYear"] = int(row["startYear"])
        row["runtimeMinutes"] = int(row["runtimeMinutes"])
        row["isAdult"] = int(row["isAdult"])
        if row["runtimeMinutes"] > 300:
            continue
        if row["genres"] == "\\N":
            row["genres"] = "Unknown"
        cleaned.append(row)
    return cleaned


def get_column(rows, name):
    values = []
    for row in rows:
        values.append(row[name])
    return values


def runtime_stats(rows):
    runtimes = np.array(get_column(rows, "runtimeMinutes"))
    stats = {}
    stats["Average"] = np.mean(runtimes)
    stats["Median"] = np.median(runtimes)
    stats["Min"] = np.min(runtimes)
    stats["Max"] = np.max(runtimes)
    stats["Std dev"] = np.std(runtimes)
    return stats


def movies_per_decade(rows):
    decades = {}
    for row in rows:
        decade = row["startYear"] // 10 * 10
        if decade in decades:
            decades[decade] += 1
        else:
            decades[decade] = 1
    return decades


def genre_counts(rows):
    counts = {}
    for row in rows:
        if row["genres"] == "Unknown":
            continue
        for genre in row["genres"].split(","):
            if genre in counts:
                counts[genre] += 1
            else:
                counts[genre] = 1
    return counts


def top_genres(counts, n=5):
    ranked = sorted(counts.items(), key=lambda item: item[1], reverse=True)
    return ranked[:n]


def avg_runtime_per_genre(rows):
    genre_runtimes = {}
    for row in rows:
        if row["genres"] == "Unknown":
            continue
        for genre in row["genres"].split(","):
            if genre not in genre_runtimes:
                genre_runtimes[genre] = []
            genre_runtimes[genre].append(row["runtimeMinutes"])
    averages = {}
    for genre in genre_runtimes:
        averages[genre] = np.mean(genre_runtimes[genre])
    return averages


def longest_and_shortest(rows):
    longest = rows[0]
    shortest = rows[0]
    for row in rows:
        if row["runtimeMinutes"] > longest["runtimeMinutes"]:
            longest = row
        if row["runtimeMinutes"] < shortest["runtimeMinutes"]:
            shortest = row
    return longest, shortest


rows = read_file("movies_sample.csv")
print("Rows read:", len(rows))
rows = clean_data(rows)
print("Rows after cleaning:", len(rows))

print("\n1. Runtime stats")
stats = runtime_stats(rows)
for name in stats:
    print(name + ":", round(stats[name], 2))

print("\n2. Movies per decade")
decades = movies_per_decade(rows)
for decade in sorted(decades):
    print(str(decade) + "s:", decades[decade])

print("\n3. Top 5 genres")
counts = genre_counts(rows)
top = top_genres(counts)
for genre, count in top:
    print(genre + ":", count)

print("\n4. Average runtime of top genres")
averages = avg_runtime_per_genre(rows)
for genre, count in top:
        print(genre + ":", round(averages[genre], 1), "min")

print("\n5. Longest and shortest")
longest, shortest = longest_and_shortest(rows)
print("Longest:", longest["primaryTitle"], "-", longest["runtimeMinutes"], "min")
print("Shortest:", shortest["primaryTitle"], "-", shortest["runtimeMinutes"], "min")



