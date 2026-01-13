
import pandas as pd
import numpy as np
from faker import Faker
import random
from datetime import datetime, timedelta

# Initialize Faker
fake = Faker()

# Word lists for generating song titles
adjectives = ['Misty', 'Golden', 'Broken', 'Electric', 'Midnight', 'Silent', 'Lost', 'Forgotten', 'Wild', 'Cosmic']
nouns = ['Dreams', 'Echoes', 'Memories', 'Lovers', 'Strangers', 'Stars', 'Rivers', 'Secrets', 'Lies', 'Miracles']
verbs = ['Running', 'Falling', 'Dancing', 'Crying', 'Fighting', 'Whispering', 'Screaming', 'Hoping', 'Praying', 'Waiting']

def generate_song_title():
    """Generates a more realistic song title."""
    return f"{random.choice(adjectives)} {random.choice(nouns)}"

# Number of records to generate
NUM_RECORDS = 1000

# Generate data
data = []
for _ in range(NUM_RECORDS):
    user_id = fake.uuid4()
    track_id = fake.uuid4()
    timestamp = fake.date_time_this_decade()
    
    # Simulate repeated plays
    repeated_play = random.choice([0, 1])
    
    if repeated_play == 1:
        # Add a few more listens within a month
        for i in range(random.randint(1, 5)):
            new_timestamp = timestamp + timedelta(days=random.randint(1, 28))
            data.append([
                user_id,
                track_id,
                new_timestamp,
                1,
                generate_song_title(), # track_name
                random.random(),  # danceability
                random.random(),  # energy
                random.randint(0, 11),  # key
                random.uniform(-60, 0),  # loudness
                random.randint(0, 1),  # mode
                random.random(),  # speechiness
                random.random(),  # acousticness
                random.random(),  # instrumentalness
                random.random(),  # liveness
                random.random(),  # valence
                random.uniform(50, 200),  # tempo
                random.choice(['acoustic', 'rock', 'pop', 'electronic', 'hip-hop'])  # track_genre
            ])

    data.append([
        user_id,
        track_id,
        timestamp,
        repeated_play,
        generate_song_title(), # track_name
        random.random(),  # danceability
        random.random(),  # energy
        random.randint(0, 11),  # key
        random.uniform(-60, 0),  # loudness
        random.randint(0, 1),  # mode
        random.random(),  # speechiness
        random.random(),  # acousticness
        random.random(),  # instrumentalness
        random.random(),  # liveness
        random.random(),  # valence
        random.uniform(50, 200),  # tempo
        random.choice(['acoustic', 'rock', 'pop', 'electronic', 'hip-hop'])  # track_genre
    ])

# Create DataFrame
columns = [
    'user_id', 'track_id', 'timestamp', 'repeated_play', 'track_name', 'danceability', 'energy', 
    'key', 'loudness', 'mode', 'speechiness', 'acousticness', 'instrumentalness', 
    'liveness', 'valence', 'tempo', 'track_genre'
]
df = pd.DataFrame(data, columns=columns)

# Save to CSV
df.to_csv('spotify_dataset.csv', index=False)

print("Dataset generated successfully!")
