import sys
sys.path.append(".")

from Negocio import gestor

def menu():
    print("\n--- SISTEMA DE RESERVAS ---")
    while True:
        print("\n1. Crear Reserva")
        print("2. Ver Listado")
        print("3. Salir")
        opcion = input(">> ")

        if opcion == "1":
            try:
                mesa = int(input("ID Mesa (1-3): "))
                cliente = input("Cliente: ")
                hora = input("Hora: ")
                # Llamamos a la capa de Negocio
                respuesta = gestor.crear_nueva_reserva(mesa, cliente, hora)
                print(respuesta)
            except:
                print("Error: Ingresa números válidos.")

        elif opcion == "2":
            print("\n--- LISTA DE RESERVAS ---")
            # Pedimos la lista a Negocio
            lineas = gestor.obtener_listado_formateado()
            for linea in lineas:
                print(linea)

        elif opcion == "3":
            print("Saliendo...")
            break

if __name__ == "__main__":
    menu()