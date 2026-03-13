import uuid
import os
from app.agents.pdf_analyzer import PDFAnalyzerAgent

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

pdf_agent = PDFAnalyzerAgent()


async def process_pdf_job(file):

    job_id = str(uuid.uuid4())
    file_path = os.path.join(UPLOAD_DIR, file.filename)

    with open(file_path, "wb") as f:
        f.write(await file.read())

    structured_data = pdf_agent.analyze(file_path)

    print("PDF ANALYZER OUTPUT:")
    print(structured_data.model_dump())

    return structured_data