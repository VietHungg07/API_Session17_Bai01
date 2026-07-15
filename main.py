from fastapi import FastAPI
from SESSION16.Lýthuyet.database import Base,engine
import models

Base.metadata.create_all(bind=engine)
app=FastAPI()

@app.get("/")
def home():
    return {"message":"Dữ liệu thành công"}