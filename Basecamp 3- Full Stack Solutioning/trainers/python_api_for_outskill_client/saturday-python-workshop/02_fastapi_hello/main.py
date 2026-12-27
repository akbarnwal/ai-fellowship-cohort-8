from fastapi import FastAPI

app = FastAPI(title="Saturday Training API")

# http://localhost:8000/
# http://127.0.0.1:8000/

@app.get("/")
def home():
    return {"message": "Welcome to FastAPI"}

# http://localhost:8000/hello/Akash
@app.get("/hello/{name}")
def say_hello(name: str):
    return {"message": f"Hello Welcome, {name}!"}

