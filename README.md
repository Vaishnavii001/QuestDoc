# DocuMind - Ask Questions From Your PDF

DocuMind is a simple website. You can upload any PDF here and ask any question from that PDF. You will get the answer from the same PDF.

## What can it do?
- Upload any PDF
- Ask any question from the PDF
- Get the answer quickly
- Save all questions and answers in MongoDB

## What did I use?
- Frontend: HTML, CSS, JavaScript
- Backend: Python + FastAPI
- To read PDF: PyMuPDF
- To save data: MongoDB

## How to run this project?

### Step 1 - Start Backend
```bash
pip install fastapi uvicorn PyMuPDF pymongo python-multipart
cd backend
uvicorn app:app --reload