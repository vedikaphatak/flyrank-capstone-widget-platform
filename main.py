
from fastapi import FastAPI

app = FastAPI(
    title="Embeddable Widget & Lead-Capture Platform",
    description="A platform to create widgets and collect leads.",
    version="0.1.0"
)

@app.get("/")
def home():
    return {
        "message": "Widget Platform API is running!",
        "status": "success"
    }

@app.get("/health")
def health():
    return {"status": "healthy"}
