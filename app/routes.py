from fastapi import APIRouter, Request, UploadFile, File
from fastapi.responses import HTMLResponse, RedirectResponse, JSONResponse
from fastapi.templating import Jinja2Templates

import os
import shutil

# RAG Pipeline
from rag.pipeline import process_pdf, answer_question

router = APIRouter()

templates = Jinja2Templates(directory="templates")

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


# =====================================================
# Home Page
# =====================================================
@router.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={}
    )


# =====================================================
# Chat Page
# =====================================================
@router.get("/chat", response_class=HTMLResponse)
async def chat(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="chat.html",
        context={}
    )


# =====================================================
# Upload PDF
# =====================================================
@router.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):

    # Validate file
    if not file.filename.lower().endswith(".pdf"):
        return JSONResponse(
            status_code=400,
            content={
                "error": "Only PDF files are allowed."
            }
        )

    try:

        # Save uploaded PDF
        filepath = os.path.join(UPLOAD_FOLDER, file.filename)

        with open(filepath, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        # Process PDF through the complete RAG pipeline
        result = process_pdf(filepath)

        print(f"Processed {result['chunks_processed']} chunks.")

        # Redirect to chat page
        return RedirectResponse(
            url="/chat",
            status_code=303
        )

    except ValueError as e:
        return JSONResponse(
            status_code=400,
            content={
                "error": str(e)
            }
        )

    except Exception as e:
        return JSONResponse(
            status_code=500,
            content={
                "error": str(e)
            }
        )


# =====================================================
# Ask Question
# =====================================================
@router.post("/ask")
async def ask(request: Request):

    try:

        data = await request.json()

        question = data.get("question", "").strip()

        if not question:
            return JSONResponse(
                status_code=400,
                content={
                    "error": "Question cannot be empty."
                }
            )

        # Run complete RAG pipeline
        result = answer_question(question)

        return JSONResponse(content=result)

    except FileNotFoundError:
        return JSONResponse(
            status_code=400,
            content={
                "error": "Please upload a PDF before asking questions."
            }
        )

    except Exception as e:
        return JSONResponse(
            status_code=500,
            content={
                "error": str(e)
            }
        )