from fastapi import FastAPI, UploadFile, File
from fastapi.staticfiles import StaticFiles
import shutil, os

app = FastAPI()
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Production me specific domain daalein
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


os.makedirs('uploads', exist_ok=True)
app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")

@app.post("/upload/")
async def upload_image(file: UploadFile = File(...)):
    file_location = f"uploads/{file.filename}"
    with open(file_location, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    return {"info": f"file '{file.filename}' saved at '{file_location}'", "filename": file.filename}
