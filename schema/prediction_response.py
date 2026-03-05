from pydantic import BaseModel,Field
from typing import Dict
class Prediction_response(BaseModel):
    prediction: str=Field(...,description="prediction about insurance",example="high/low/medium")
    confidence: float=Field(...,description="confidence of model for the prediction",example="0.5 means 50% confident")
    all_probabilities: Dict[str,float]=Field(...,description="probabilities of high,medium and low classes out of 100",example={"low":0.5,"medium":0.2,"high":0.3})
