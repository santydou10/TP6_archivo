#1) Hacer un programa que gestiones datos para una escuela. El programa tiene que ser capaz de:
#a) Llevar un registro de todos los datos de alumnos de la escuela (Nombre, Apellido,
#fecha de nacimiento, DNI, Nombre de Tutor, registro de todas las notas, cantidad de
#faltas, cantidad de amonestaciones recibidas.
#b) Mostrar los datos de cada alumno
#c) Modificar los datos de los alumnos
#d) Agregar alumnos
#e) Expulsar alumnos



# ARCHIVO = "alumnos.txt"


# def cargar_datos():
#     """Lee los datos desde el archivo y los guarda en una lista."""
#     alumnos = []
#     try:
#         archivo = open(ARCHIVO, "r", encoding="utf-8")
#         for linea in archivo:
#             linea = linea.strip()
#             if linea:
#                 datos = linea.split(";")
#                 alumno = {
#                     "Nombre": datos[0],
#                     "Apellido": datos[1],
#                     "Fecha de nacimiento": datos[2],
#                     "DNI": datos[3],
#                     "Tutor": datos[4],
#                     "Notas": datos[5],
#                     "Faltas": int(datos[6]),
#                     "Amonestaciones": int(datos[7])
#                 }
#                 alumnos.append(alumno)
#         archivo.close()
#     except FileNotFoundError:
#         alumnos = []
#     return alumnos


# def guardar_datos(alumnos):
#     """Guarda todos los alumnos en el archivo."""
#     archivo = open(ARCHIVO, "w", encoding="utf-8")
#     for alumno in alumnos:
#         linea = ";".join([
#             alumno["Nombre"],
#             alumno["Apellido"],
#             alumno["Fecha de nacimiento"],
#             alumno["DNI"],
#             alumno["Tutor"],
#             alumno["Notas"],
#             str(alumno["Faltas"]),
#             str(alumno["Amonestaciones"])
#         ])
#         archivo.write(linea + "\n")
#     archivo.close()


# def mostrar_alumno(alumno):
#     """Muestra los datos de un alumno."""
#     print("\n--- Datos del alumno ---")
#     for clave, valor in alumno.items():
#         print(f"{clave}: {valor}")
#     print("--------------------------\n")


# def buscar_alumno(alumnos, dni):
#     """Busca un alumno por su DNI."""
#     for alumno in alumnos:
#         if alumno["DNI"] == dni:
#             return alumno
#     return None


# def agregar_alumno(alumnos):
#     print("\n=== Agregar nuevo alumno ===")
#     nombre = input("Nombre: ")
#     apellido = input("Apellido: ")
#     fecha_nac = input("Fecha de nacimiento (dd/mm/aaaa): ")
#     dni = input("DNI: ")
#     tutor = input("Nombre del tutor: ")
#     notas = input("Notas (separadas por coma): ")
#     faltas = input("Cantidad de faltas: ")
#     amonestaciones = input("Cantidad de amonestaciones: ")

#     alumno = {
#         "Nombre": nombre,
#         "Apellido": apellido,
#         "Fecha de nacimiento": fecha_nac,
#         "DNI": dni,
#         "Tutor": tutor,
#         "Notas": notas,
#         "Faltas": int(faltas),
#         "Amonestaciones": int(amonestaciones)
#     }

#     alumnos.append(alumno)
#     guardar_datos(alumnos)
#     print("Alumno agregado correctamente.\n")


# def mostrar_todos(alumnos):
#     if not alumnos:
#         print("No hay alumnos registrados.\n")
#         return

#     print("\n=== Lista de alumnos ===")
#     for i, alumno in enumerate(alumnos, start=1):
#         print(f"{i}. {alumno['Nombre']} {alumno['Apellido']} - DNI: {alumno['DNI']}")
#     print()


# def modificar_alumno(alumnos):
#     dni = input("Ingrese el DNI del alumno a modificar: ")
#     alumno = buscar_alumno(alumnos, dni)

#     if not alumno:
#         print("Alumno no encontrado.\n")
#         return

#     print("Deje en blanco si no desea cambiar un campo.")
#     nuevo_nombre = input(f"Nuevo nombre ({alumno['Nombre']}): ") or alumno["Nombre"]
#     nuevo_apellido = input(f"Nuevo apellido ({alumno['Apellido']}): ") or alumno["Apellido"]
#     nuevo_tutor = input(f"Nuevo tutor ({alumno['Tutor']}): ") or alumno["Tutor"]

#     alumno["Nombre"] = nuevo_nombre
#     alumno["Apellido"] = nuevo_apellido
#     alumno["Tutor"] = nuevo_tutor

#     guardar_datos(alumnos)
#     print("Datos modificados correctamente.\n")


# def expulsar_alumno(alumnos):
#     dni = input("Ingrese el DNI del alumno a expulsar: ")
#     alumno = buscar_alumno(alumnos, dni)

#     if not alumno:
#         print("Alumno no encontrado.\n")
#         return

#     alumnos.remove(alumno)
#     guardar_datos(alumnos)
#     print("Alumno expulsado correctamente.\n")


# def menu():
#     alumnos = cargar_datos()

#     while True:
#         print("""
# ======== GESTIÓN ESCOLAR ========
# 1. Agregar alumno
# 2. Mostrar todos los alumnos
# 3. Mostrar datos de un alumno
# 4. Modificar alumno
# 5. Expulsar alumno
# 6. Salir
# =================================
# """)
#         opcion = input("Seleccione una opción: ")

#         if opcion == "1":
#             agregar_alumno(alumnos)
#         elif opcion == "2":
#             mostrar_todos(alumnos)
#         elif opcion == "3":
#             dni = input("Ingrese el DNI del alumno: ")
#             alumno = buscar_alumno(alumnos, dni)
#             if alumno:
#                 mostrar_alumno(alumno)
#             else:
#                 print("Alumno no encontrado.\n")
#         elif opcion == "4":
#             modificar_alumno(alumnos)
#         elif opcion == "5":
#             expulsar_alumno(alumnos)
#         elif opcion == "6":
#             print("Saliendo del programa...")
#             break
#         else:
#             print("Opción no válida.\n")


# if __name__ == "__main__":
#     menu()







































































































