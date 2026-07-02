from pydantic import BaseModel, Field
from datetime import date

# Contrato principal para la reserva (Actividad 13)
class ReservationRequest(BaseModel):
    hotel_id: str
    room_type: str
    customer_email: str

# Contratos de los módulos (Actividad 10)
class AvailabilityRequest(BaseModel):
    hotel_id: str = Field(..., description="ID único del hotel")
    room_type: str = Field(..., description="Tipo de habitación (ej. SUITE, STANDARD)")
    check_in: date
    check_out: date

class PaymentRequest(BaseModel):
    reservation_id: str = Field(..., description="ID de la reserva asociada")
    amount: float = Field(..., gt=0, description="Monto total a cobrar")
    payment_token: str = Field(..., description="Token seguro generado por el frontend")