import pyfiglet 
from rich.console import Console

console = Console()
from colorama import init, Fore, Back, Style

titulo = pyfiglet.figlet_format("Andersson Cuc")
init()
print(Fore.RED + titulo + Style.RESET_ALL)
print("*** Ejercicio 2 ***\n")
print(Fore.GREEN)

# funciones en Python

# Funcion para concatenar tres proyectos en una sola cadena
def concatenar_proyectos(p1,p2,p3 ):
    resultado = p1 + " | " + p2 + " | " + p3 # Separa los proyectos con " | "
    return resultado # Devuelve la cadena concatenada

#Solicitamos losn nombres de tres proyectos 
proyecto1 = input(" 🖼️Ingrese el nombre del proyecto 1:")
proyecto2 = input(" 👷 Ingrese el nomnbre del proyecto 2: ")
proyecto3 = input(" 🔒 Ingrese el nombre del proyecto 3: ")

#Llamamos a la funcion para combinar los nombres 
lista = concatenar_proyectos(proyecto1, proyecto2, proyecto3)

#Mostramos la lista de proyectos al usuario
console.print(f"📋 [bold BLUE] Lista de proyectos: {lista}")