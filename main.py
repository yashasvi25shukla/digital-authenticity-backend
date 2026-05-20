from fastapi import FastAPI, UploadFile, File
import random

app = FastAPI()

@app.post("/analyze-image")
async def analyze_image(file: UploadFile = File(...)):

    authenticity_score = random.randint(65, 96)

    return {
        "filename": file.filename,
        "authenticity_score": authenticity_score,
        "risk_level": "Low",
        "ai_generated_probability": "24%"
    }