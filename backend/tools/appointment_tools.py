appointments = []

def book_appointment(name, doctor, time):
    for a in appointments:
        if a["doctor"] == doctor and a["time"] == time:
            return "Slot not available"

    appointments.append({
        "name": name,
        "doctor": doctor,
        "time": time
    })

    return f"Appointment booked with {doctor} at {time}"