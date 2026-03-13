from fastapi import APIRouter, UploadFile, File
from app.services.orchestration_service import process_pdf_job

router = APIRouter()

@router.post("/upload-pdf")
async def upload_pdf(file: UploadFile = File(...)):

    result = await process_pdf_job(file)
    data = result.model_dump()

    return {
        "agent_name": data["agent_name"],
        "agent_email": data["agent_email"],
        "agent_phone": data["agent_phone"],
        "location": data["location"],
        "city": data["city"],
        "listing_description": data["listing_description"][:120]
    }