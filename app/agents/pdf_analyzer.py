import re
from app.utils.pdf_parser import extract_text
from app.schemas.real_estate_schema import RealEstateExtraction


class PDFAnalyzerAgent:

    def analyze(self, file_path: str) -> RealEstateExtraction:

        # Extract text from PDF
        text = extract_text(file_path)

        # Extract email
        emails = re.findall(r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+", text)

        # Extract phone numbers
        phones = re.findall(r"\b\d{10}\b", text)

        # Extract possible name (first line of document)
        lines = text.split("\n")
        name = lines[0].strip() if lines else None

        # Extract location example (basic pattern)
        location_match = re.search(r"([A-Za-z ]+,\s*[A-Za-z ]+,\s*India)", text)
        location = location_match.group(0) if location_match else None

        # City extraction
        city = None
        if location:
            city = location.split(",")[0]

        # Create structured output using Pydantic
        data = RealEstateExtraction(
            property_title=None,
            property_type=None,
            location=location,
            city=city,
            price=None,
            area_sqft=None,
            bedrooms=None,
            bathrooms=None,
            amenities=[],
            agent_name=name,
            agent_email=emails[0] if emails else None,
            agent_phone=phones[0] if phones else None,
            listing_description=text[:500]
        )

        return data