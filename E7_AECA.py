import pyfiglet 
from rich.console import Console

console = Console()
from colorama import init, Fore, Back, Style

titulo = pyfiglet.figlet_format("Andersson Cuc")
init()
print(Fore.GREEN + titulo + Style.RESET_ALL)
print("*** Ejercicio 7 ***\n")
print(Fore.BLUE)

# funciones en Python
catalogo = []

#Muestra un mensaje de bienvenida al usuario
print("👋 Bienvenido al sistema de gestión de Biblioteca \n")
      
# Bucle principal del sistema 
while True:
    print("📚 Menú de opciones:")
    print("1.📖 Agregar libro")
    print("2.❌ Eliminar libro")
    print("3.📋 Mostrar catálogo")
    print("4.🚪 Salir del sistema")

    # Solicitamos la opcion al usuario 
    opcion = input("Ingrese el número de la opción deseada: ")

    # Opcion 1: Agregar libro
    if opcion == "1":
        titulo_libro = input("Ingrese el título del libro: ")
        autor_libro = input("Ingrese el autor del libro: ")
        libro = f"{titulo_libro} por {autor_libro}"
        catalogo.append(libro) # Agrega el libro al catálogo 
        console.print(f"✅ [bold GREEN] Libro '{libro}' agregado al catálogo")

    # Opcion 2: Eliminar libro
    elif opcion == "2":
        eliminar_libro = input("Ingrese el título del libro a eliminar: ")
        encontrado = False
        for libro in catalogo:
            if eliminar_libro in libro:
                catalogo.remove(libro)
                console.print(f"❌ [bold RED] Libro '{libro}' eliminado del catálogo")
                encontrado = True
                break
        if not encontrado:
            console.print(f"❌ [bold RED] El libro '{eliminar_libro}' no está en el catálogo")
    
    # Opcion 3: Mostrar catálogo
    elif opcion == "3":
        if catalogo:
            console.print("📋 [bold BLUE] Catálogo de libros:")
            for libro in catalogo:
                console.print(f"- {libro}")
        else:
            console.print("📋 [bold BLUE] El catálogo está vacío")

    # Opcion 4: Salir del sistema
    elif opcion == "4": 
        console.print("🚪 [bold MAGENTA] Gracias por usar el sistema de gestión de Biblioteca. ¡Hasta luego!")
        break # Rompe el bucle para salir del programa
        
    # opcion invalida
    else: 
     print("❌ Opción inválida. Por favor, ingrese un número del 1 al 4.")  



    
