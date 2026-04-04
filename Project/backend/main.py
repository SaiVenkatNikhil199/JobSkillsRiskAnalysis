from fastapi import FastAPI

app = FastAPI()

@app.get("/predict")
def predict():
    return {
        "results" : "value",
        "message" : "success"
    }

