from fastapi import FastAPI
app=FastAPI()
@app.get("/")

def read_root():
    return{"message":"welcome to fastapi"}

@app.get("/hello")
def read_root():
    return{"message":"Hello Sushma"}

@app.get("/weather")
def read_weather(city:str):
    return{
        "city":city,
        "temperature":28,
        "condition":"sunny"
    }
@app.get("/name")
def read_name():
    return {"name":"Sushma"}