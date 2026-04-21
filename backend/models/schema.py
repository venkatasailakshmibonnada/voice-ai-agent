from pydantic import BaseModel

class Appointment(BaseModel):
    name: str
    doctor: str
    time: str