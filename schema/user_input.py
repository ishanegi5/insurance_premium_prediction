from pydantic import BaseModel,Field,computed_field,field_validator
from typing import Literal,Annotated
from config.city_tier import tier_1_cities,tier_2_cities
class User_class(BaseModel):
    age: Annotated[int,Field(...,gt=0,lt=100,title="Enter your age",description="age of user")]
    weight: Annotated[float,Field(...,gt=0,title="Enter your weight",description="weight of user")]
    height:Annotated[float,Field(...,gt=0,title="Enter your height",description="height of user")]
    income_lpa:Annotated[int,Field(...,title="Enter your income",description="income of user")]
    smoker: Annotated[bool,Literal['True','False'],Field(...,title="do you smoke?",description="choose True->smoker or False->non-smoker")]
    city:Annotated[str,Field(...,title="Enter your city",description="city you belong to")]
    occupation:Annotated[Literal['retired','freelancer','student','government_job','business_owner','unemployed','private_job'],Field(...,title="occupation of user",description="enter your job")]

    @computed_field(return_type=float)
    @property
    def bmi(self):
        return self.weight/(self.height)**2
    
    @computed_field(return_type=str)
    @property
    def lifestyle_risk(self):
        if(self.smoker and self.bmi>30):
            return "high"
        elif(self.smoker and self.bmi>27):
            return "medium"
        else:
            return "low"
    
    @field_validator('city')
    def normalize_city(cls,v: str) ->str:
        ans=v.strip().title()
        return ans
    
    @computed_field(return_type=str)
    @property
    def age_group(self):
        if(self.age<25):
            return "young"
        elif(self.age<45):
            return "adult"
        elif(self.age<60):
            return "middle aged"
        return "senior"
        
    @computed_field(return_type=int)
    @property
    
    def city_tier(self):
        if(self.city in tier_1_cities):
            return 1
        elif(self.city in tier_2_cities):
            return 2
        else:
            return 3