from fastapi import FastAPI
from fastapi.responses import JSONResponse
from model.predict import predict_output,model,MODEL_VERSION
from schema.user_input import User_class
from schema.prediction_response import Prediction_response
#making fastapi app object
app=FastAPI()

#pydantic fucntion


#human readable
@app.get("/")
def home_page():
    return {"message":"Insurance premium prediction API"}

#machine readable
@app.get("/health")
def health_check():
    return {"status":"ok","version":MODEL_VERSION,"model loaded":model is not None}

@app.put("/predict",response_model=Prediction_response)
def predict_premium(obj: User_class):
    user_input={'age_group':obj.age_group,'bmi':obj.bmi,'lifestyle_risk':obj.lifestyle_risk,'city_tier':obj.city_tier,'income_lpa':obj.income_lpa,'occupation':obj.occupation}
    try:
        y_pred=predict_output(user_input)
        return JSONResponse(status_code=200,content={'predicted category is':y_pred})
    except Exception as e:
        return JSONResponse(status_code=500,content=str(e))