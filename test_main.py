from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_create_reservation_success():
    # Datos de prueba basados en nuestro contrato
    payload = {
        "hotel_id": "HOTEL-UIO-01",
        "room_type": "SUITE",
        "customer_email": "cliente@ejemplo.com"
    }
    
    # Hacemos una petición POST al endpoint
    response = client.post("/api/v1/reservations", json=payload)
    
    # Validamos que el código HTTP sea 200 OK
    assert response.status_code == 200
    
    # Validamos que la respuesta contenga el mensaje de éxito
    data = response.json()
    assert data["message"] == "Reserva creada exitosamente"
    assert data["reservation"]["customer"] == "cliente@ejemplo.com"
    assert data["reservation"]["status"] == "CONFIRMED"