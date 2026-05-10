from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware

from chatbot import ask_neuro_ai
from image_analysis import analyze_mri

app = FastAPI()

# Allow frontend requests
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "NeuroScan AI Running"}

@app.post("/upload-mri")
async def upload_mri(file: UploadFile = File(...)):

    result = analyze_mri(file.filename)

    return result

@app.get("/chat")
def chat(question: str):

    response = ask_neuro_ai(question)

    return {
        "response": response
    }