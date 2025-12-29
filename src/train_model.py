from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
import joblib
import os

os.makedirs("models", exist_ok=True)

pipeline = Pipeline([
    ("model", RandomForestClassifier(
        n_estimators=100,
        random_state=42
    ))
])

pipeline.fit(X, y)

joblib.dump(pipeline, "models/model_pipeline.pkl")
print("✅ Model pipeline saved")
