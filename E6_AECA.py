import pyfiglet 
from rich.console import Console

console = Console()
from colorama import init, Fore, Back, Style

titulo = pyfiglet.figlet_format("Andersson Cuc")
init()
print(Fore.BLUE + titulo + Style.RESET_ALL)
print("*** Ejercicio 5 ***\n")
print(Fore.MAGENTA)

# funciones en Python
menu = []

# Mostramos mensaje de bienvenida al usuario
print("🍽️ Bienvenido al sistema de pedidos del restaurante")

#Iniciamos un bucle infinito que solo se rompera cuando el usuario elija salir 
while True:
    # Mostramos las opciones del menu al usario 
    print("\n📋 Seleccione una opcion  :" )
    print("1.🍔 Agregar un plato ")
    print("2.❌ Eliminar un plato")
    print("3.📋 Mostrar el menu actual ")
    print("4.🚪 Salir del sistema")

    # Solicitamos al usario que ingrese su opcion 
    opcion = input("Ingrese el numero de la opcion deseada: ")

    # Opcion 1: Agregar un plato 
    if opcion == "1":
        plato = input("Ingrese el nombre del plato a agregar: ")
        menu.append(plato) # Agrega el plato a la lista del menu 
        console.print(f"✅ [bold GREEN] Plato '{plato}' agregado al menu")

    # Opcion 2: Eliminar un plato 
    elif opcion == "2":
          eliminar_plato =input("Ingrese el nombre del plato a eliminar: ")
          if eliminar_plato in menu:
            menu.remove(eliminar_plato)
            console.print(f"❌ [bold RED] Plato '{eliminar_plato}' eliminado del menu")
          else:
            console.print(f"❌ [bold RED] El plato '{eliminar_plato}' no está en el menu")

    # Opcion 3: Mostrar el menu actual
    elif opcion == "3":
        if menu:
            console.print("📋 [bold BLUE] Menu actual:")
            for plato in menu:
                console.print(f"- {plato}")
        else:
            console.print("📋 [bold BLUE] El menu está vacio")

    # Opcion 4: Salir del sistema
    elif opcion == "4":
        console.print("🚪 [bold MAGENTA] Gracias por usar el sistema de pedidos. ¡Hasta luego!")
        break # Rompe el bucle infinito para salir del programa

    # Si el usuario escribe una opcion invalida 
    else:
        console.print("❌ [bold RED] Opcion invalida. Por favor, ingrese un numero del 1 al 4.")