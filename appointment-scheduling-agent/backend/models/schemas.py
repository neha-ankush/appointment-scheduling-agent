from pydantic import BaseModel, EmailStr
from typing import Optional

class Patient(BaseModel):
    name: str
    email: EmailStr
    phone: Optional[str]

class BookingRequest(BaseModel):
    appointment_type: str
    date: str
    start_time: str
    patient: Patient
    reason: Optional[str]
