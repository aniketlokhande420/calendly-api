from typing import List, Dict
from datetime import datetime, timedelta, date
import random
import string


# Working hours
WORK_START = "09:00"
WORK_END = "17:00"


APPOINTMENT_TYPES = {
"consultation": 30,
"follow_up": 15,
"physical_exam": 45,
"specialist": 60,
}

# In-memory store: date (YYYY-MM-DD) -> list of appointments
# each appointment: {start: "HH:MM", end: "HH:MM", appointment_type, booking_id, patient, reason}
STORE: Dict[str, List[Dict]] = {}

def get_appointments_for_date(date_str: str):
    return STORE.get(date_str, [])



def _next_booking_id(date_str: str) -> str:
    existing = get_appointments_for_date(date_str)
    seq = len(existing) + 1
    return f"APPT-{date_str.replace('-', '')}-{seq:03d}"

def _random_confirmation_code(n: int = 6) -> str:
    return "".join(random.choices(string.ascii_uppercase + string.digits, k=n))

def create_booking(req, end_time: str):
    """Create and store a booking. `req` is a BookingRequest Pydantic model."""
    day = req.date
    booking_id = _next_booking_id(day)
    confirmation_code = _random_confirmation_code()
    entry = {
    "start": req.start_time,
    "end": end_time,
    "appointment_type": req.appointment_type,
    "booking_id": booking_id,
    "patient": req.patient.dict(),
    "reason": req.reason,
    "confirmation_code": confirmation_code,
    }
    if day not in STORE.keys():
        STORE[day] = []
    STORE[day].append(entry)
    return entry
