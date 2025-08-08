from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd
import os
app=FastAPI()

df=pd.read_csv("c:/Users/DMaha/OneDrive/Documents/edutech/edtech_adaptive_learning_dataset.csv")

class from_inp(BaseModel):
    user_id:int
    topic:str
    time_spent:int
    quiz_score:int
    preference:str
    feedback:str
    rating:int   

@app.post("/submit")
def from_submit(data:from_inp): 
    global df 
    new_data=pd.DataFrame([data.dict()])
    df=pd.concat([df,new_data],ignore_index=True)
    df.to_csv("c:/Users/DMaha/OneDrive/Documents/edutech/edtech_adaptive_learning_dataset.csv",index=False)
    return {"Message": "Data Submited"}

@app.get("/get_recomend")
def recomend(userid:int):
    user=df[df["user_id"]==userid]
    if user.empty:
        return {"message":"User Not Found"}
    visited_topics=user["topic"].unique().tolist()
    All_topics=df["topic"].unique().tolist()
    Notvisited=list(set(All_topics)-set(visited_topics))

   

    

