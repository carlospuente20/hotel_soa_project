from fastapi import FastAPI, HTTPException, BackgroundTasks
import json
import os
import uuid
import time
from datetime import datetime
from models import ReservationRequest  # Importamos el contrato desde models.py

app = FastAPI(title="API de Reservas Hotel SOA")
DB_FILE = "reservations.json"

# --- COREOGRAFÍA: Función de Notificación Asíncrona ---
def send_notification_event(reserva: dict):
    email = reserva["customer"]
    res_id = reserva["id"]
    time.sleep(2)  # Simula el retraso de red de un servidor de correo
    print(f"\n[EVENTO ASÍNCRONO] -> Email de confirmación enviado exitosamente a {email} para la reserva {res_id}\n")

# --- LÓGICA DE PERSISTENCIA ---
def save_reservation(data: dict):
    reservations = []
    if os.path.exists(DB_FILE):
        with open(DB_FILE, "r") as file:
            try:
                reservations = json.load(file)
            except json.JSONDecodeError:
                reservations = []
    reservations.append(data)
    with open(DB_FILE, "w") as file:
        json.dump(reservations, file, indent=4)

# --- ORQUESTACIÓN: Endpoint Principal ---
@app.post("/api/v1/reservations")
async def create_reservation(req: ReservationRequest, background_tasks: BackgroundTasks):
    
    # 1. Simulación Servicio de Inventario
    inventario_disponible = True
    if not inventario_disponible:
        raise HTTPException(status_code=400, detail="No hay habitaciones disponibles.")

    # 2. Simulación Servicio de Pagos
    pago_exitoso = True
    if not pago_exitoso:
        raise HTTPException(status_code=402, detail="Fallo en el procesamiento del pago.")

    # 3. Consolidación
    reserva_id = str(uuid.uuid4())
    nueva_reserva = {
        "id": reserva_id,
        "hotel_id": req.hotel_id,
        "customer": req.customer_email,
        "status": "CONFIRMED",
        "created_at": datetime.now().isoformat()
    }
    
    # Guardar en JSON
    save_reservation(nueva_reserva)

    # 4. Disparar Evento Asíncrono
    background_tasks.add_task(send_notification_event, nueva_reserva)

    return {"message": "Reserva creada exitosamente", "reservation": nueva_reserva}