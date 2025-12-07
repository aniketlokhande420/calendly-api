from pydantic import BaseModel, RootModel, EmailStr
from typing import Dict, List, Optional




class Slot(BaseModel):
    start_time: str
    end_time: str
    available: bool




class AvailabilityResponse(BaseModel):
    date: str
    available_slots: List[Slot]




class Patient(BaseModel):
    name: str
    email: EmailStr
    phone: Optional[str]




class BookingRequest(BaseModel):
    appointment_type: str
    date: str
    start_time: str
    patient: Patient
    reason: Optional[str] = None




class BookingResponse(BaseModel):
    booking_id: str
    status: str
    confirmation_code: str
    details: dict

class AllBookingsResponse(RootModel[Dict[str, List[dict]]]):
    # appointments: Dict[str, List[dict]]
    # __root__: Dict[str, List[dict]]
    pass