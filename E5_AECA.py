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

# Funcion para mostrar una lista de taresas asignadas 
def mostrar_tareas(t1, t2, t3, t4):
    resumen = "tareas Asignadas: \n- " + t1 + "\n- " + t2 + "\n- " + t3 + "\n- " + t4
    return resumen # Devuelve el resumen completo 

# Solicitamos al usuario que ingrese las 4 tareas 
tarea1 = input(" 📝 Ingrese la tarea 1: ")
tarea2 = input(" 📝 Ingrese la tarea 2: ")
tarea3 = input(" 📝 Ingrese la tarea 3: ")
tarea4 = input(" 📝 Ingrese la tarea 4: ")

# Obtenemos el resumen usando la funcion 
resultado = mostrar_tareas(tarea1, tarea2, tarea3, tarea4)

# Mostramos las tareas 
console.print(f"📋 [bold RED] Resumen de Tareas: {resultado}")