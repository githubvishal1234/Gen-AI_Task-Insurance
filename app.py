from fastapi import FastAPI, UploadFile, HTTPException
from extractor import extract_claim
from utils.pdf_reader import read_pdf
import traceback

app = FastAPI()

@app.get("/")
def health():
    return {"status": "API running"}

@app.post("/extract-claim")
async def extract(file: UploadFile):
    try:
        filename = file.filename.lower()

        if filename.endswith(".pdf"):
            text = read_pdf(file.file)
        else:
            text = (await file.read()).decode("utf-8")

        if not text or text.strip() == "":
            raise ValueError("Extracted text is empty")

        return extract_claim(text)

    except Exception as e:
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))
