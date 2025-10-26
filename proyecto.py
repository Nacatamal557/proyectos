import json
import os

archivo = "agenda.json"

def cargar_agenda():
    if os.path.exists(archivo):
        with open(archivo, "r") as f:
            return json.load(f)
    return []

def guardar_agenda(agenda):
    with open(archivo, "w") as f:
        json.dump(agenda, f, indent=4)

def mostrar_agenda(agenda):
    if not agenda:
        print("No hay contactos guardados.")
        return
    print("\n--- Lista de contactos ---")
    for i, contacto in enumerate(agenda, start=1):
        print(f"{i}. {contacto['nombre']} - {contacto['telefono']}")
        print(f"   Nota: {contacto['nota']}")
    print("---------------------------")

def agregar_contacto(agenda):
    nombre = input("Nombre: ").strip()
    telefono = input("Teléfono: ").strip()
    nota = input("Nota: ").strip()
    agenda.append({"nombre": nombre, "telefono": telefono, "nota": nota})
    guardar_agenda(agenda)
    print("Contacto agregado con éxito.")

def buscar_contacto(agenda):
    busqueda = input("Buscar por nombre: ").strip().lower()
    encontrados = [c for c in agenda if busqueda in c['nombre'].lower()]
    if encontrados:
        print("\nResultados de la búsqueda:")
        for c in encontrados:
            print(f"{c['nombre']} - {c['telefono']} - {c['nota']}")
    else:
        print("No se encontró ningún contacto con ese nombre.")

def eliminar_contacto(agenda):
    nombre = input("Nombre del contacto a eliminar: ").strip().lower()
    for c in agenda:
        if c['nombre'].lower() == nombre:
            agenda.remove(c)
            guardar_agenda(agenda)
            print("Contacto eliminado.")
            return
    print("No se encontró ese contacto.")

def menu():
    agenda = cargar_agenda()
    while True:
        print("\nAGENDA PERSONAL")
        print("1. Ver contactos")
        print("2. Agregar contacto")
        print("3. Buscar contacto")
        print("4. Eliminar contacto")
        print("5. Salir")
        opcion = input("Elige una opción: ").strip()

        if opcion == "1":
            mostrar_agenda(agenda)
        elif opcion == "2":
            agregar_contacto(agenda)
        elif opcion == "3":
            buscar_contacto(agenda)
        elif opcion == "4":
            eliminar_contacto(agenda)
        elif opcion == "5":
            print("Cerrando agenda...")
            break
        else:
            print("Opción no válida. Intenta de nuevo.")

menu()