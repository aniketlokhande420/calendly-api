# 📅 Calendly-Style Appointment Booking API  
A lightweight appointment scheduling API built with **FastAPI**, supporting:

- Appointment availability  
- Booking appointments  
- Viewing all bookings  
- In-memory storage (simple dictionary)  
- Automatic conflict detection  
- Multiple appointment types with variable durations  

This project mimics core Calendly functionality in a clean, minimal, easy-to-extend format.

---

## 🚀 Features

### ✅ **Check Availability**
- Generate timeslots based on working hours  
- Detect overlapping appointments  
- Return only available slots  

### ✅ **Book Appointment**
- Validate appointment type  
- Prevent overlapping bookings  
- Auto-generate booking ID and confirmation code  
- Store booking data in memory  

### ✅ **View All Bookings**
- Simple endpoint returning all bookings grouped by date  

### 🧠 **In-Memory Storage**
Uses: Simple and quick to build.

No database required — simple and easy for prototyping.

``` Note: As no database is used all the bookings are stored in-memory so every time you reload the server the previous bookings are deleted. ```

## ⚙️ How It Works

### 🕒 **Slot Generation**
- Working hours defined as constants  
- `generate_slots()` creates contiguous slots  
- Duration depends on appointment type  

### 🔍 **Slot Availability**
- `is_slot_available()` checks for overlap with stored bookings  

### 📘 **Storage Format**
Example:

```json
{
  "2025-12-15": [
    {
      "start": "11:15",
      "end": "11:45",
      "appointment_type": "consultation",
      "booking_id": "APPT-20251215-001",
      "patient": {
        "name": "John Doe",
        "email": "john@example.com",
        "phone": "+1-555-0100"
      },
      "reason": "Annual checkup",
      "confirmation_code": "WI3Q4N"
    }
  ]
}

```
##  🛠️ How to Run the Project

### 1. Clone the repository
git clone https://github.com/<your-repo>/calendly-api.git
cd calendly-api
### 2. Create & activate a virtual environment
Windows:
python -m venv venv
venv\Scripts\activate

### 3. Install dependencies
pip install -r requirements.txt

### 4. Run the API
uvicorn main:app --reload

### 5. Open Swagger Docs

Visit:

👉 http://127.0.0.1:8000/docs

## 🧪 Testing With cURL
Check availability:
curl "http://127.0.0.1:8000/api/calendly/availability?appointment_type=consultation&date=2025-12-15"

Book an appointment:
curl --location 'http://127.0.0.1:8000/api/calendly/book/' \
--header 'Content-Type: application/json' \
--data-raw '{
   "appointment_type":"consultation",
   "date":"2025-12-15",
   "start_time":"11:15",
   "patient":{
      "name":"John Doe",
      "email":"john@example.com",
      "phone":"+1-555-0100"
   },
   "reason":"Annual checkup"
}'