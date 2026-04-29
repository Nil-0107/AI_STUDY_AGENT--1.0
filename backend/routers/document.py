from fastapi import APIRouter, UploadFile, File, HTTPException
from pypdf import PdfReader
import io
import traceback
import database, chains

router = APIRouter(prefix="/document", tags=["Document"])


@router.post("/upload")
async def upload_and_summarize(file: UploadFile = File(...)):
    try:
        content = await file.read()

        pdf_reader = PdfReader(io.BytesIO(content))

        text = "".join(
            (page.extract_text() or "")
            for page in pdf_reader.pages[:3]
        )

        if not text.strip():
            raise ValueError(
                "No readable text found in PDF. It may be scanned or image-only."
            )

        summary = chains.summarize_document(text)

        database.add_uploaded_file(file.filename, summary)

        return {
            "filename": file.filename,
            "summary": summary
        }

    except Exception:
        error_details = traceback.format_exc()
        print("FULL PDF ERROR:\n", error_details)
        raise HTTPException(status_code=500, detail=error_details)