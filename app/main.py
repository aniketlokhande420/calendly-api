from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel
from datetime import datetime, date
from app import storage, utils, schemas


app = FastAPI(title="Mock Calendly API")

@app.get("/api/calendly/availability", response_model=schemas.AvailabilityResponse)
async def get_availability(appointment_type: str = Query(..., description="consultation | follow_up | physical_exam | specialist"),
date: str = Query(..., description="YYYY-MM-DD")):
    # validate appointment type
    if appointment_type not in storage.APPOINTMENT_TYPES:
        raise HTTPException(status_code=400, detail="invalid appointment_type")


    try:
        req_date = datetime.strptime(date, "%Y-%m-%d").date()
    except ValueError:
        raise HTTPException(status_code=400, detail="invalid date format, expected YYYY-MM-DD")


    duration = storage.APPOINTMENT_TYPES[appointment_type]
    work_start = storage.WORK_START
    work_end = storage.WORK_END


    slots = utils.generate_slots(work_start, work_end, duration)
    existing = storage.get_appointments_for_date(date)
    print("Existing appointments:", existing)


    available_slots = []
    for s_start, s_end in slots:
        available = utils.is_slot_available(s_start, s_end, existing)
        available_slots.append({
        "start_time": s_start,
        "end_time": s_end,
        "available": available,
        })


    return {"date": date, "available_slots": available_slots}

@app.post("/api/calendly/book", response_model=schemas.BookingResponse)
async def book_appointment(req: schemas.BookingRequest):
    # Validate appointment type
    if req.appointment_type not in storage.APPOINTMENT_TYPES:
        raise HTTPException(status_code=400, detail="invalid appointment_type")


    # Parse & validate date
    try:
        appt_date = datetime.strptime(req.date, "%Y-%m-%d").date()
    except ValueError:
        raise HTTPException(status_code=400, detail="invalid date format, expected YYYY-MM-DD")
    
    #date should not be in the past
    if appt_date < date.today():
        raise HTTPException(status_code=400, detail="appointment date cannot be in the past")


    duration = storage.APPOINTMENT_TYPES[req.appointment_type]
    start_time = req.start_time


    # Compute end time
    try:
        end_time = utils.add_minutes_to_time(start_time, duration)
    except Exception:
        raise HTTPException(status_code=400, detail="invalid start_time format, expected HH:MM")


    # Validate within working hours
    if not utils.is_within_working_hours(start_time, end_time, storage.WORK_START, storage.WORK_END):
        raise HTTPException(status_code=400, detail="appointment outside working hours")


    # Check overlap
    existing = storage.get_appointments_for_date(req.date)
    if not utils.is_slot_available(start_time, end_time, existing):
        raise HTTPException(status_code=400, detail="slot unavailable or overlaps existing appointment")


    # Create booking
    booking = storage.create_booking(req, end_time)


    return {
        "booking_id": booking["booking_id"],
        "status": "confirmed",
        "confirmation_code": booking["confirmation_code"],
        "details": booking,
        }

@app.get("/api/calendly/bookings", response_model=schemas.AllBookingsResponse)
async def get_all_bookings():
    return storage.STORE

@app.get("/home")
def home():
    return {"message": "Welcome to booking application"}