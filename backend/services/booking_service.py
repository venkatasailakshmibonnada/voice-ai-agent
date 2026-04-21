appointments = []

def is_slot_available(doctor, time):
    for appt in appointments:
        if appt["doctor"] == doctor and appt["time"] == time:
            return False
    return True


def book_appointment(user, doctor, time):

    for appt in appointments:
        if appt["user"] == user and appt["time"] == time:
            return "You already have an appointment at this time"

    if not is_slot_available(doctor, time):
        return f"{doctor} is not available at {time}"

    appointments.append({
        "user": user,
        "doctor": doctor,
        "time": time
    })

    return f"Appointment booked with {doctor} at {time}"


def cancel_appointment(user):
    for appt in appointments:
        if appt["user"] == user:
            appointments.remove(appt)
            return "Appointment cancelled successfully"

    return "No appointment found"


def reschedule_appointment(user, new_time):
    for appt in appointments:
        if appt["user"] == user:
            appt["time"] = new_time
            return f"Rescheduled to {new_time}"

    return "No appointment found"