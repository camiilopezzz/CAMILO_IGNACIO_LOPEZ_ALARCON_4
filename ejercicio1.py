def mostrarMenu():
    print("MENUU")
    print("1) Registrar mascota")
    print("2) Buscar mascota")
    print("3) Eliminar mascota")
    print("4) Actualizar mascota")
    print("5) Mostrar mascota")
    print("6) Salir")

def leerOpcion():
    opcion = 0
    while opcion < 1 or opcion > 6:
        try:
            opcion = int(input("Elegir una opcion(1-6): "))
            if opcion < 1 or opcion > 6:
                print("Opcion fuera de rango ingrese un numero del 1 al 6")
        except ValueError:
            print("Invalido, ingrese numero entero")
            opcion = 0
    return opcion
def validarNombre(nombre):
    return nombre.strip() !=""

def validarEdad(edad):
    return edad >= 2

def validarTemperatura(temperatura):
    return temperatura > 30.0


def agregarMascota(mascotas):
    nombre = input("Ingrese el nombre de la mascota: ")
    if not validarNombre(nombre):
        print("Error el nombre no puede estar vacio ni tampoco tener espacios")
        return
    try:
        edad = int(input("Ingrese la edad en meses:"))

    except ValueError:
        print("Error la edad debe ser un numero entero")
        return
    if not validarEdad(edad):
        print("Error la edad debe ser un numero entero.")

    try:
        temperatura = float(input("Ingrese temperatura (mayor que 30): "))

    except ValueError:
        print("Error la temperatura debe ser en decimal: ")
        return

    if not validarTemperatura(temperatura):
        print("Error la temperatura debe ser mayor que 30.0°")
        return
    mascota = {
        "nombre": nombre,
        "edad": edad,
        "temperatura": temperatura,
        "vacunado": False
    }
    mascotas.append(mascota)
    print("Mascota agregada")


def buscarMascota(mascotas, nombreBuscado):
    for posicionMascota in range(len(mascotas)):
        if mascotas[posicionMascota]["nombre"] == nombreBuscado:
            return posicionMascota
    return -1

def eliminarMascota(mascotas):
    nombre = input("Ingrese el nombre de la mascota a eliminar: ")
    posicion = buscarMascota(mascotas, nombre)
    if posicion != -1:
        mascotas.pop(posicion)
        print("Mascota eliminada.")
    else:
        print(f"La mascota con apodo '{nombre}' no se encuentra registrada.")


def actualizarEstado(mascotas):
    for mascota in mascotas:
        if mascota["temperatura"] <= 38.5:
            mascota["vacunado"] = True
        else:
            mascota["vacunado"] = False
 

def mostrarMascotas(mascotas):
    actualizarEstado(mascotas)
    print("=== REGISTRO DE MASCOTAS ===")
    for mascota in mascotas:
        estado = "VACUNADO" if mascota["vacunado"] else "PENDIENTE VACUNA"
        print(f"Nombre: {mascota['nombre']}")
        print(f"Edad: {mascota['nombre']}")
        print(f"Temperatura: {mascota['temperatura']}")
        print(f"Estado: {estado}")


def main():
    mascotas = []
    opcion = 0

    while opcion != 6:
            mostrarMenu()
            opcion = leerOpcion()

            if opcion == 1:
                agregarMascota(mascotas)
            elif opcion == 2:
                nombre = input("Ingrese el nombre: ")
                posicion = buscarMascota(mascotas, nombre) 
                if posicion != -1:
                    mascotaEncontrada = mascotas[posicion]
                    estado = "VACUNADO" if mascotaEncontrada["vacunado"] else "PENDIENTE VACUNA"
                    print(f"Encontrada en la posicion {posicion}")
                    print(f"Nombre: {mascotaEncontrada['nombre']}, Edad: {mascotaEncontrada['edad']}, Temperatura: {mascotaEncontrada['temperatura']}, Estado {estado}")
                else:
                    print("Mascota no encontrada")
            elif opcion == 3:
                eliminarMascota(mascotas)
            elif opcion == 4:
                actualizarEstado(mascotas)
                print("Estado actualizado segun la temperatura")
            elif opcion == 5:
                mostrarMascotas(mascotas)
            elif opcion == 6:
                print("Gracias por utilizar el sistema veterinario. ¡Hasta pronto!")

main()