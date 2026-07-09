def cargar_productos():
    try:
        with open("productos.txt", "r") as archivo:
            productos = []
            for linea in archivo:
                partes = linea.strip().split(",")
                producto = {
                    "nombre": partes[0],
                    "precio": int(partes[1]),
                    "stock": int(partes[2]),
                }
                productos.append(producto)
            return productos
    except FileNotFoundError:
        return []
    except Exception as e:
        print(f"Error: {e}")
        return []

def guardar_productos(productos):
    try:
        with open("productos.txt", "w") as archivo:
            for producto in productos:
                linea = f"{producto['nombre']},{producto['precio']},{producto['stock']}\n"
                archivo.write(linea)
    except Exception as e:
        print(f"Error: {e}")

def agregar_producto(productos):
    producto = {
        "nombre": input("Ingrese el nombre del producto: "),
        "precio": int(input("Ingrese el precio del producto: ")),
        "stock": int(input("Ingrese el stock del producto: ")),
    }
    productos.append(producto)
    guardar_productos(productos)

def buscar_producto(productos, nombre):
    for producto in productos:
        if producto["nombre"].lower() == nombre.lower():
            return producto
    return None

def mostrar_busqueda(productos):
    nombre = input("Ingrese el nombre del producto a buscar: ")
    resultado = buscar_producto(productos, nombre)
    if resultado:
        print(f"Producto encontrado: {resultado}")
    else:
        print("Producto no encontrado.")

def menu_principal():
    productos = cargar_productos()
    while True:
        print("\n--- Menú Principal ---")
        print("1. Ver todos los productos")
        print("2. Agregar producto")
        print("3. Buscar producto")
        print("4. Salir")
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            print("=== Todos los productos ===")
            for producto in productos:
                print(f"Nombre: {producto['nombre']}, Precio: {producto['precio']}, Stock: {producto['stock']}")
        elif opcion == "2":
            agregar_producto(productos)
        elif opcion == "3":
            mostrar_busqueda(productos)
        elif opcion == "4":
            print("Saliendo del programa...")
            break
        else:
            print("Opción no válida. Intente nuevamente.")

menu_principal()