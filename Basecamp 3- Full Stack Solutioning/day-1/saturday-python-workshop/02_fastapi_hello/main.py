from fastapi import FastAPI

app = FastAPI(title="Saturday Training API")

@app.get("/")
def home():
    return {"message": "Welcome to FastAPI"}

@app.get("/hello/{name}")
def say_hello(name: str):
    return {"message": f"Hello, {name}!"}

@app.get("/search/{name}")
def search(name : str):
    return {"search:", name}