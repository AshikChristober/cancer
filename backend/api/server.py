import numpy as np
import tensorflow as tf
from fastapi import FastAPI, File, UploadFile
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from PIL import Image
import io

MODEL_PATH = "/home/ashik-christober/Desktop/cancer/backend/models/lung_colon_classifier.h5"
IMG_SIZE = (150, 150)

CLASS_NAMES = {
    0: "Colon Adenocarcinoma",
    1: "Colon Benign",
    2: "Lung Adenocarcinoma",
    3: "Lung Benign",
    4: "Lung Squamous Cell Carcinoma"
}

app = FastAPI()

# 🔥 ALLOW EVERYTHING (TEMPORARY, FOR DEBUG)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

model = tf.keras.models.load_model(MODEL_PATH)

def preprocess_image(image: Image.Image):
    image = image.convert("RGB")
    image = image.resize(IMG_SIZE)
    arr = np.asarray(image) / 255.0
    return np.expand_dims(arr, axis=0)

@app.get("/")
def health():
    return {"status": "ok"}

@app.post("/predict")
async def predict(file: UploadFile = File(...)):
    image = Image.open(io.BytesIO(await file.read()))
    x = preprocess_image(image)
    preds = model.predict(x)

    idx = int(np.argmax(preds))
    return {
        "predicted_class": CLASS_NAMES[idx],
        "confidence": round(float(preds[0][idx]) * 100, 2)
    }
