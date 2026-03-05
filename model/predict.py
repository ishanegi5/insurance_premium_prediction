
from schema.user_input import User_class
import pandas as pd
import pickle


#import ml model
with open('model/model.pkl','rb') as f:
    model=pickle.load(f)

#usually we use MLFlow for automatic detecting model version but here we manually write model verson
MODEL_VERSION='1.0.0'

class_labels=model.classes_.tolist()
def predict_output(User_class:dict):
    user_input=pd.DataFrame([User_class])
    output=model.predict(user_input)[0]
    probabilities=model.predict_proba(user_input)[0]
    confidence=max(probabilities)
    class_probs=dict(zip(class_labels,map(lambda p: round(p,4),probabilities)))

    return {"prediction":output,"confidence":round(confidence,4),"all_probabilities":class_probs}
