from datetime import datetime, timedelta


def generate_slots(start_time: str, end_time: str, duration_minutes: int):
    """
    Generate all possible contiguous slots between start_time and end_time.

    Example:
        generate_slots("09:00", "17:00", 30)
        → [("09:00","09:30"), ("09:30","10:00"), ...]
    """
    fmt = "%H:%M"
    start_dt = datetime.strptime(start_time, fmt)
    end_dt = datetime.strptime(end_time, fmt)

    slots = []
    cur = start_dt

    while cur + timedelta(minutes=duration_minutes) <= end_dt:
        s = cur.strftime(fmt)
        e = (cur + timedelta(minutes=duration_minutes)).strftime(fmt)
        slots.append((s, e))
        cur += timedelta(minutes=duration_minutes)

    return slots


def overlaps(a_start: str, a_end: str, b_start: str, b_end: str) -> bool:
    """Check if two time intervals overlap."""
    fmt = "%H:%M"
    a_s = datetime.strptime(a_start, fmt)
    a_e = datetime.strptime(a_end, fmt)
    b_s = datetime.strptime(b_start, fmt)
    b_e = datetime.strptime(b_end, fmt)

    return max(a_s, b_s) < min(a_e, b_e)


def is_slot_available(start_time: str, end_time: str, existing_appointments: list) -> bool:
    """
    Verify the given slot does not overlap with any existing appointment.
    existing_appointments = [{ "start": "10:00", "end": "10:30", ... }]
    """
    for appt in existing_appointments:
        if overlaps(start_time, end_time, appt["start"], appt["end"]):
            return False
    return True


def add_minutes_to_time(time_str: str, minutes: int) -> str:
    """Return time_str + X minutes as HH:MM."""
    fmt = "%H:%M"
    dt = datetime.strptime(time_str, fmt)
    dt2 = dt + timedelta(minutes=minutes)
    return dt2.strftime(fmt)


def is_within_working_hours(start_time: str, end_time: str, work_start: str, work_end: str) -> bool:
    """Check if a given slot fits entirely within working hours."""
    fmt = "%H:%M"
    s = datetime.strptime(start_time, fmt)
    e = datetime.strptime(end_time, fmt)
    ws = datetime.strptime(work_start, fmt)
    we = datetime.strptime(work_end, fmt)
    return (s >= ws) and (e <= we)
