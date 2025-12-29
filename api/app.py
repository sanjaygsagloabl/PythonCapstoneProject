
# # from fastapi import FastAPI
# # import joblib
# # import numpy as np
# # import os


# # app = FastAPI()
# # #model = joblib.load("models/random_forest.pkl")
# # BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# # MODEL_PATH = os.path.join(BASE_DIR, "models", "random_forest.pkl")

# # @app.post("/predict")
# # def predict(features: dict):
# #     data = np.array(list(features.values())).reshape(1, -1)
# #     prob = MODEL_PATH.predict_proba(data)[0][1]
# #     return {
# #         "failure_probability": round(float(prob), 2),
# #         "prediction": "Likely to Fail" if prob > 0.5 else "Likely to Succeed"
# #     }


# from fastapi import FastAPI
# import joblib
# import numpy as np
# import os

# app = FastAPI()

# # Resolve absolute path
# BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# MODEL_PATH = os.path.join(BASE_DIR, "models", "random_forest.pkl")

# # Load model ONCE at startup
# model = joblib.load(MODEL_PATH)

# @app.post("/predict")
# def predict(features: dict):
#     data = np.array(list(features.values())).reshape(1, -1)
#     prob = model.predict_proba(data)[0][1]

#     return {
#         "failure_probability": round(float(prob), 2),
#         "prediction": "Likely to Fail" if prob > 0.5 else "Likely to Succeed"
#     }


import os
import joblib
import numpy as np
from fastapi import FastAPI

app = FastAPI()

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_PATH = os.path.join(BASE_DIR, "models", "random_forest.pkl")

if not os.path.exists(MODEL_PATH):
    raise RuntimeError(
        "Model file not found. Please run `python src/train_model.py` first."
    )

model = joblib.load(MODEL_PATH)

@app.post("/predict")
def predict(features: dict):
    data = np.array(list(features.values())).reshape(1, -1)
    prob = model.predict_proba(data)[0][1]

    return {
        "failure_probability": round(float(prob), 2),
        "prediction": "Likely to Fail" if prob > 0.5 else "Likely to Succeed"
    }
