print("Bienvenido a librería nacional")

libros = [
    {"titulo": "Harry poter",
    "autor": "chanchito",
    "categoria": "aventura",
    "precio": 1500,
    "cantidad": 25,},

    {"titulo": "feliz",
    "autor": "chanchito",
    "categoria": "aventura",
    "precio": 2500,
    "cantidad": 30,},

    {"titulo": "crissman",
    "autor": "juancho",
    "categoria": "accion",
    "precio": 3000,
    "cantidad": 40,},

    {"titulo": "Clash Royale",
    "autor": "supercell",
    "categoria": "estrategia",
    "precio": 20000,
    "cantidad": 100,},

    {"titulo": "Hola_mundo",
    "autor": "fenix",
    "categoria": "documental",
    "precio": 10000,
    "cantidad": 20,}
]

ventas = []

def numero(texto, tipo=float):
    """Pide al usuario un número de forma segura.
       Si escribe algo inválido, vuelve a pedirlo."""
    while True:
        try:
            valor = tipo(input(texto))
            return valor
        except ValueError:
            print(" Entrada inválida. Debes ingresar un número.")

def registrar():

        titulo = input("ingresa el nombre del titulo: ").strip().lower()
        autor = input("ingresa el nombre del autor: ").strip().lower()
        categoria = input("ingresa a que categoria pertenece el libro: ").strip().lower()

        while True:
            try:
                precio = float(input("ingresa el precio del libro: "))
                break
            except:
                print("debes ingresar un dato valido (numero entero o decimal)")


        while True:
            try:
                cantidad = int(input("ingresa la cantidad de libros: "))
                break
            except ValueError:
                print("Error: debes ingresar un numero entero.")
        
        libro = {
            "titulo": titulo,
            "autor": autor,
            "categoria": categoria,
            "precio": precio,
            "cantidad": cantidad
        }

        libros.append(libro)
        print("libro guardado correctamente.\n")

def registro_venta():
    print("\n--- REGISTRAR VENTA ---")

    cliente = input("ingresa el nombre del cliente: ")
    while True:

        ver_libreria()
        titulo = numero("ingresa el numero del libro: ", int) - 1
        break

    if titulo not in range(len(libros)):
        print(" Número inválido.")
        return

    producto = libros[titulo]
    while True:
        try:
            cantidad = int(input("ingresa la cantidad vendida: "))
            break
        except ValueError:
            print("debes ingresar una cantidad entera.")

    if cantidad > producto["cantidad"]:
        print("tock insuficientes")
        return
    while True:
        try:
            descuento = float(input("ingresa el % de descuento: "))
            break
        except:
            print("Error: debes ingresar un valor valido (entero o decimal)")
    fecha = input("ingresa la fecha:")

    producto["cantidad"] -= cantidad

    total_bruto = producto["precio"] * cantidad
    total_neto = total_bruto * (1 - descuento/ 100)

    venta = {
        "cliente": cliente,
        "producto": titulo,
        "cantidad": cantidad,
        "fecha": fecha,
        "descuento": descuento,
        "total_neto": total_neto
    }

    ventas.append(venta)
    print("venta registrada correctamente.\n")

def actualiza_libro():

    ver_libreria()

    indice = numero("Seleccione número de producto a actualizar: ", int) - 1

    if indice not in range(len(libros)):
        print(" Número inválido.")
        return

    print("\nSi deja un campo vacío, se mantiene el valor actual.\n")

    producto = libros[indice]

    nuevo_titulo = input(f"Nuevo titulo ({producto['titulo']}): ") or producto["titulo"]
    nuevo_autor = input(f"Nueva autor ({producto['autor']}): ") or producto["autor"]
    nueva_categoria = input(f"Nueva categoría ({producto['categoria']}): ") or producto["categoria"]
    nuevo_precio = input(f"Nuevo precio ({producto['precio']}): ")
    nueva_cantidad = input(f"Nueva cantidad ({producto['cantidad']}): ")

    producto["titulo"] = nuevo_titulo
    producto["autor"] = nuevo_autor
    producto["categoria"] = nueva_categoria
    try:
        producto["precio"] = float(nuevo_precio) if nuevo_precio else producto["precio"]
    except:
        print("debes ingresar un valor entero o decimal.")
    try:
        producto["cantidad"] = int(nueva_cantidad) if nueva_cantidad else producto["stock"]
    except:
        print("debes ingresar un valor entero.")

    print("✔ Producto actualizado correctamente.\n")

def eliminar_libro():

    titulo = numero("Seleccione el número del titulo a eliminar: ", int) - 1

    if titulo not in range(len(libros)):
        print(" Número inválido.")
        return
    eliminado = libros.pop(titulo)
    print(f"✔ Producto '{eliminado['nombre']}' eliminado.")

def ver_ventas():
    for i, item in enumerate(ventas,start=1):
        print(f"{i}.{item}")

def ver_libreria():
    for i, f in enumerate(libros):
        print(f"{i}.{f}\n")
        print(f"{i+1}. {f['titulo']} | autor: {f['autor']} | categoria: {f['categoria']} | Precio: ${f['precio']} | cantidad: {f['cantidad']}")

def top_venta():
    contador = {}

    for venta in ventas:
        contador[venta["producto"]] = contador.get(venta["producto"], 0) + venta["cantidad"]

    top = sorted(contador.items(), key=lambda x: x[1], reverse=True)

    print(top[:3])

def menu():

    while True:
        print("==> Menú de opciones <==")
        print("Opción 1 -Registrar un libro.")
        print("Opción 2 -registrar venta.")
        print("Opción 3 -actualizar libro.")
        print("Opción 4 -eliminar libro.")
        print("Opción 5 -ver ventas.")
        print("Opción 6 -Mostrar libreria.")
        print("Opción 7 -los 3 libro mas vendido")
        print("Opción 8 -Salír.\n")
              
        opcion = input("ingresa la opcion deseada: ")

        if opcion == "1":
            registrar()
            continue

        elif opcion == "2":
            registro_venta()
            continue

        elif opcion == "3":
            actualiza_libro()
            continue

        elif opcion == "4":
           eliminar_libro()
           continue

        elif opcion == "5":
            ver_ventas()
            continue

        elif opcion == "6":
            ver_libreria()
            continue
        
        elif opcion == "7":
            top_venta()
            continue

        if opcion == "8":
            print("Regresa pronto.")
            break

        else:
            print("opcion invalida.\n")

menu()
