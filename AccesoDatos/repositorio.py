# --- ENTIDADES (inciso a) ---
class Mesa:
    def __init__(self, id, capacidad, estado="Libre"):
        self.id = id
        self.capacidad = capacidad
        self.estado = estado

class Reserva:
    def __init__(self, id, id_mesa, cliente, hora):
        self.id = id
        self.id_mesa = id_mesa
        self.cliente = cliente
        self.hora = hora

# --- BASE DE DATOS SIMULADA ---
mesas_db = [
    Mesa(1, 4, "Libre"),
    Mesa(2, 2, "Ocupada"),
    Mesa(3, 6, "Libre")
]
reservas_db = []

# --- FUNCIONES DE ACCESO ---
def obtener_mesa_por_id(id_mesa):
    for m in mesas_db:
        if m.id == id_mesa:
            return m
    return None

def guardar_reserva(nueva_reserva):
    reservas_db.append(nueva_reserva)
    mesa = obtener_mesa_por_id(nueva_reserva.id_mesa)
    if mesa:
        mesa.estado = "Ocupada"

def traer_todas_reservas():
    return reservas_db