import sys
sys.path.append(".")

from AccesoDatos import repositorio

# d.Buscar si una mesa está disponible
def verificar_disponibilidad(id_mesa):
    mesa = repositorio.obtener_mesa_por_id(id_mesa)
    if mesa and mesa.estado == "Libre":
        return True
    return False

# b.Crear Reserva
def crear_nueva_reserva(id_mesa, cliente, hora):
    if verificar_disponibilidad(id_mesa):
        nuevo_id = len(repositorio.traer_todas_reservas()) + 1
        
        nueva = repositorio.Reserva(nuevo_id, id_mesa, cliente, hora)
        
        repositorio.guardar_reserva(nueva)
        return "Reserva guardada correctamente."
    else:
        return "Error: Mesa no existe o esta ocupada."

# c.Listar reservas con detalle
def obtener_listado_formateado():
    lista_reservas = repositorio.traer_todas_reservas()
    resultado = []
    
    for r in lista_reservas:
        mesa = repositorio.obtener_mesa_por_id(r.id_mesa)
        texto = f"Reserva #{r.id} | Cliente: {r.cliente} | Mesa: {r.id_mesa} (Cap: {mesa.capacidad} p.)"
        resultado.append(texto)
        
    return resultado