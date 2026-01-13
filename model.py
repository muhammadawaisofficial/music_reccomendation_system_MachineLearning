
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
import joblib

def train_model():
    """
    Loads the dataset, preprocesses the data, trains a model, and saves it.
    """
    # Load the dataset
    try:
        df = pd.read_csv('spotify_dataset.csv')
    except FileNotFoundError:
        print("Error: spotify_dataset.csv not found. Please run generate_dataset.py first.")
        return

    # Define features (X) and target (y)
    X = df.drop(['user_id', 'track_id', 'timestamp', 'repeated_play', 'track_name'], axis=1)
    y = df['repeated_play']

    # Identify categorical and numerical features
    categorical_features = ['track_genre', 'key', 'mode']
    numerical_features = X.columns.drop(categorical_features)

    # Create a preprocessor
    preprocessor = ColumnTransformer(
        transformers=[
            ('num', StandardScaler(), numerical_features),
            ('cat', OneHotEncoder(handle_unknown='ignore'), categorical_features)
        ])

    # Create the model pipeline
    model = Pipeline(steps=[('preprocessor', preprocessor),
                            ('classifier', LogisticRegression())])

    # Split the data into training and testing sets
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # Train the model
    model.fit(X_train, y_train)

    # Evaluate the model
    accuracy = model.score(X_test, y_test)
    print(f"Model accuracy: {accuracy}")

    # Save the model
    joblib.dump(model, 'spotify_model.joblib')
    print("Model saved to spotify_model.joblib")

if __name__ == '__main__':
    train_model()
