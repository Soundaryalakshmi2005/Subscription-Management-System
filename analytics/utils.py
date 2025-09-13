# analytics/utils.py
import os
import joblib
from django.conf import settings

ML_MODELS_PATH = os.path.join(settings.BASE_DIR, "analytics", "ml_models")

# Load the updated model (no separate encoder needed)
plan_recommender = joblib.load(os.path.join(ML_MODELS_PATH, "plan_recommendation_model.pkl"))

def recommend_plan(features: dict):
    """
    Takes user features as input (dict) and predicts best plan.
    Example features could include usage_days, data_usage, etc.
    """
    # Convert features into model input format (list/array)
    X = [list(features.values())]

    # Get prediction
    prediction = plan_recommender.predict(X)

    # Return readable plan name
    return prediction[0]
