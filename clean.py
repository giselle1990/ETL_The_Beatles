import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta
import string

# List of real Beatles albums and some songs
albums = [
    "Please Please Me", "With the Beatles", "A Hard Day's Night", "Beatles for Sale",
    "Help!", "Rubber Soul", "Revolver", "Sgt. Pepper's Lonely Hearts Club Band",
    "Magical Mystery Tour", "The Beatles (White Album)", "Yellow Submarine",
    "Abbey Road", "Let It Be"
]

songs = [
    "Love Me Do", "Please Please Me", "I Saw Her Standing There", "Twist and Shout",
    "She Loves You", "I Want to Hold Your Hand", "All My Loving", "A Hard Day's Night",
    "Can't Buy Me Love", "And I Love Her", "Eight Days a Week", "Help!", "Ticket to Ride",
    "Yesterday", "Drive My Car", "Norwegian Wood", "Michelle", "In My Life", "Girl",
    "Eleanor Rigby", "Yellow Submarine", "Here Comes the Sun", "Good Day Sunshine",
    "Sgt. Pepper's Lonely Hearts Club Band", "With a Little Help from My Friends",
    "Lucy in the Sky with Diamonds", "All You Need Is Love", "Magical Mystery Tour",
    "Hello, Goodbye", "Strawberry Fields Forever", "Penny Lane", "Back in the U.S.S.R.",
    "While My Guitar Gently Weeps", "Ob-La-Di, Ob-La-Da", "Blackbird", "Hey Jude",
    "Revolution", "Come Together", "Something", "Maxwell's Silver Hammer", "Octopus's Garden",
    "Here Comes the Sun", "The Long and Winding Road", "Let It Be", "Get Back"
]

countries = [
    "United States", "United Kingdom", "Canada", "Australia", "Germany", "France",
    "Japan", "Brazil", "Argentina", "Mexico", "Spain", "Italy", "Netherlands",
    "Sweden", "Norway", "India", "China", "Russia", "South Africa", "New Zealand"
]

# Function to introduce dirtiness
def make_dirty_song(song):
    if random.random() < 0.1:  # 10% chance of typo
        idx = random.randint(0, len(song)-1)
        song = song[:idx] + random.choice(string.ascii_letters) + song[idx+1:]
    if random.random() < 0.05:  # 5% chance of uppercase/lowercase inconsistency
        song = song.upper() if random.random() < 0.5 else song.lower()
    return song

def make_dirty_album(album):
    if random.random() < 0.1:
        idx = random.randint(0, len(album)-1)
        album = album[:idx] + random.choice(string.ascii_letters) + album[idx+1:]
    if random.random() < 0.05:
        album = album.upper() if random.random() < 0.5 else album.lower()
    return album

def make_dirty_date():
    base_date = datetime(1960, 1, 1)
    days = random.randint(0, 23000)  # Up to ~2023
    date = base_date + timedelta(days=days)
    formats = [
        "%Y-%m-%d", "%d/%m/%Y", "%m-%d-%Y", "%Y.%m.%d", "%d-%m-%Y",
        "invalid_date", None  # Some invalid or missing
    ]
    fmt = random.choice(formats)
    if fmt is None:
        return np.nan
    elif fmt == "invalid_date":
        return "9999-99-99"  # Invalid
    else:
        return date.strftime(fmt)

def make_dirty_duration():
    if random.random() < 0.05:  # 5% negative or zero
        return random.choice([-10, 0, -5])
    elif random.random() < 0.1:  # 10% missing
        return np.nan
    else:
        return random.randint(120, 300)  # Normal song length in seconds

def make_dirty_country(country):
    if random.random() < 0.1:  # Typos
        idx = random.randint(0, len(country)-1)
        country = country[:idx] + random.choice(string.ascii_letters) + country[idx+1:]
    if random.random() < 0.05:  # Inconsistent casing
        country = country.lower() if random.random() < 0.5 else country.upper()
    if random.random() < 0.03:  # Invalid country
        country = "Unknownland"
    return country

# Generate dataset
num_rows = 1000000  # 1 million rows
data = {
    "listener_id": np.random.randint(1, 100000, size=num_rows),  # Some duplicate listeners
    "song_title": [make_dirty_song(random.choice(songs)) for _ in range(num_rows)],
    "album": [make_dirty_album(random.choice(albums)) for _ in range(num_rows)],
    "listen_date": [make_dirty_date() for _ in range(num_rows)],
    "duration_seconds": [make_dirty_duration() for _ in range(num_rows)],
    "country": [make_dirty_country(random.choice(countries)) for _ in range(num_rows)],
    "play_count": np.random.randint(1, 20, size=num_rows)  # Normal, but add some outliers
}

# Add more dirt: duplicates (about 5% duplicated rows)
df = pd.DataFrame(data)
dupe_rows = df.sample(frac=0.05)
df = pd.concat([df, dupe_rows], ignore_index=True)

# Add missing values in other columns (about 5-10%)
for col in ["song_title", "album", "country"]:
    mask = np.random.choice([True, False], size=len(df), p=[0.07, 0.93])
    df.loc[mask, col] = np.nan

# Add outliers in play_count
outlier_mask = np.random.choice([True, False], size=len(df), p=[0.02, 0.98])
df.loc[outlier_mask, "play_count"] = np.random.randint(100, 1000, size=sum(outlier_mask))

# Shuffle to mix duplicates
df = df.sample(frac=1).reset_index(drop=True)

# Save to CSV
df.to_csv("dirty_beatles_listens.csv", index=False)
print("Dataset generated and saved as 'dirty_beatles_listens.csv'")
