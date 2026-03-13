from pydantic import BaseModel
from typing import List, Optional

class RealEstateExtraction(BaseModel):
    property_title: Optional[str]
    property_type: Optional[str]
    location: Optional[str]
    city: Optional[str]
    price: Optional[str]
    area_sqft: Optional[str]
    bedrooms: Optional[int]
    bathrooms: Optional[int]
    amenities: Optional[List[str]]
    agent_name: Optional[str]
    agent_email: Optional[str]
    agent_phone: Optional[str]
    listing_description: Optional[str]