import pyfiglet 
from rich.console import Console

console = Console()
from colorama import init, Fore, Back, Style

titulo = pyfiglet.figlet_format("Andersson Cuc")
init()
print(Fore.RED + titulo + Style.RESET_ALL)
print("*** Ejercicio 8 ***\n")
print(Fore.YELLOW)

# funciones en Python
inventario = []

# Mensaje de bienvenida
console.print("📦 [bold BLUE] Bienvenido al sistema de inventario")

# Bucle principal del programa 
while True:
    # Mostrar el menu de opciones 
    print("\n📋 Seleccione una opción:")
    print("1. 📦 Agregar Producto:")
    print("2. ❌ Eliminar Producto:")
    print("3. 📋 Mostrar Inventario:")
    print("4. 🚪 Salir del Sistema:")

    # Capturasr la opcion del usuario 
    opcion = input("Ingrese el número de la opción deseada: ")

    # Opcion 1: Agregar producto
    if opcion == "1":
        producto = input("Ingrese el nombre del producto a agregar: ")
        inventario.append(producto) # Agrega el producto al inventario 
        console.print(f"✅ [bold GREEN] Producto '{producto}' agregado al inventario")
    # Opcion 2: Eliminar producto
    elif opcion == "2":
        eliminar_producto = input("Ingrese el nombre del producto a eliminar: ")
        if eliminar_producto in inventario:
            inventario.remove(eliminar_producto)
            console.print(f"❌ [bold RED] Producto '{eliminar_producto}' eliminado del inventario")
        else:
            console.print(f"❌ [bold RED] El producto '{eliminar_producto}' no está en el inventario")

    # Opcion 3: Mostrar inventario
    elif opcion == "3":
        if inventario:
            console.print("📋 [bold BLUE] Inventario actual:")
            for producto in inventario:
                console.print(f"- {producto}")
        else:
            console.print("📋 [bold BLUE] El inventario está vacío")
                          
    # Opcion 4: Salir del sistema)
    elif opcion == "4":
        console.print("🚪 [bold MAGENTA] Gracias por usar el sistema de inventario. ¡Hasta Luego!")
        break # Rompe el bucle para salir del programa
    
    # Opcion invalida
    else:
        console.print("❌ [bold RED] Opción inválida. Por favor, ingrese un número del 1 al 4.")