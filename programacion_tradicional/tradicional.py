def registrar_mascota():
    """Solicita los datos de la mascota al usuario."""
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie de la mascota: ")
    edad = int(input("Ingrese la edad de la mascota: "))

    return nombre, especie, edad

def mostrar_mascota(nombre, especie, edad):
    """Muestra la información registrada."""
    print("\n--- INFORMACIÓN DE LA MASCOTA ---")
    print(f"Nombre  : {nombre}")
    print(f"Especie : {especie}")
    print(f"Edad    : {edad} años")

nombre, especie, edad = registrar_mascota()
mostrar_mascota(nombre, especie, edad)