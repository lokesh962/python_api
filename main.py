from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello, World!"}

@app.get("/home")
def home():
    a=14
    b=78
    return {"addition": a+b}