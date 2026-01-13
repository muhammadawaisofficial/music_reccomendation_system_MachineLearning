
from flask import Flask, request, jsonify, render_template
import pandas as pd
import joblib

app = Flask(__name__)

# Load the dataset and model
try:
    df = pd.read_csv('spotify_dataset.csv')
    model = joblib.load('spotify_model.joblib')
except FileNotFoundError:
    df = None
    model = None

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/recommend', methods=['POST'])
def recommend():
    """
    Returns a list of recommended track_ids for a given user_id.
    """
    if df is None or model is None:
        return jsonify({'error': 'Dataset or model not found. Please train the model first.'}), 500

    data = request.get_json()
    user_id = data.get('user_id')

    if user_id is None:
        return jsonify({'error': 'user_id is required'}), 400

    # Get the tracks the user has listened to
    user_tracks = df[df['user_id'] == user_id]['track_id'].tolist()

    # Get the tracks that the user has not listened to
    new_tracks_df = df[~df['track_id'].isin(user_tracks)]
    
    if new_tracks_df.empty:
        return jsonify({'recommendations': []})

    # Prepare the features for the model
    features = new_tracks_df.drop(['user_id', 'track_id', 'timestamp', 'repeated_play', 'track_name'], axis=1)

    # Use the model to predict the probability of repeated play
    probabilities = model.predict_proba(features)[:, 1]

    # Add the probabilities to the dataframe
    new_tracks_df['recommendation_score'] = probabilities

    # Sort the tracks by the recommendation score
    recommended_tracks = new_tracks_df.sort_values('recommendation_score', ascending=False)

    # Get the top 5 unique tracks
    recommendations = recommended_tracks[['track_id', 'track_name']].drop_duplicates().head(5).to_dict('records')

    return jsonify({'recommendations': recommendations})

if __name__ == '__main__':
    app.run(debug=True)
