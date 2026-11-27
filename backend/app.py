from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
import fitz  # PyMuPDF
import os, re

app = FastAPI()
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

# PDF ka text yaha store hoga
chunks = []
pdf_name = "No PDF uploaded yet"

def load_pdf(path):
    global chunks, pdf_name
    chunks = []
    doc = fitz.open(path)
    full_text = ""
    for page in doc:
        full_text += page.get_text() + "\n"
    # Text ko chote-chote tukdo me todo
    parts = re.split(r'\n\s*\n', full_text)
    chunks = [p.strip() for p in parts if len(p.strip()) > 50]
    pdf_name = os.path.basename(path)
    return len(chunks)

@app.get("/")
def home():
    return {"status": "Backend Running", "pdf": pdf_name, "chunks": len(chunks)}

@app.post("/upload")
async def upload(file: UploadFile = File(...)):
    os.makedirs("document_loader", exist_ok=True)
    path = f"document_loader/{file.filename}"
    with open(path, "wb") as f:
        f.write(await file.read())
    count = load_pdf(path)
    return {"message": f"{file.filename} uploaded! {count} chunks ready"}

@app.get("/ask")
def ask(question: str):
    if not chunks:
        return {"answer": "Pehle PDF upload karo!"}
    q_words = set(re.findall(r'\w+', question.lower()))
    best = ""
    best_score = -1
    for c in chunks:
        c_words = set(re.findall(r'\w+', c.lower()))
        score = len(q_words & c_words)
        if score > best_score:
            best_score = score
            best = c
    if best_score == 0:
        return {"answer": "Is PDF me isse related kuch nahi mila. Dusra question try karo."}
    return {"answer": best[:1500]}