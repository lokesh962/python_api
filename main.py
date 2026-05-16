from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello, World!"}

@app.get("/welcome")
def home():
    return {"message": "Welcome to FastAPI!"}

@app.get("/click me")
def home():
    return {"message": "clicked!"}

@app.get("/home")
def home():
    a=14
    b=78
    return {"addition": a+b}