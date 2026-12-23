from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def Home():
    return {
        "message" : "Hello Test 001",
        "status": "running",
        "version": "3.0.0"
    }
