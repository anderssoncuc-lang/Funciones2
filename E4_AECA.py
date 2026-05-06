import pyfiglet 
from rich.console import Console

console = Console()
from colorama import init, Fore, Back, Style

titulo = pyfiglet.figlet_format("Andersson Cuc")
init()
print(Fore.GREEN + titulo + Style.RESET_ALL)
print("*** Ejercicio 4 ***\n")
print(Fore.BLUE)

# funciones en Python

# Funcion que genera un correo institucional con formato nombre.apellido@dominio
def generar_correo(nombre, apellido, dominio):
    correo = nombre.lower() + "." + apellido.lower() + "@" + dominio.lower()
    return correo # Devuelve el correo generado

# Solicitamos datos al usuario 
nombre = input (" 🧑 Ingrese su nombre: ")
apellido = input (" 🧑 Ingrese su apellido: ")
dominio = input (" 🌐 Ingrese el dominio institucional: ")

# Generamos al correo usundo la funcion 
correo_final = generar_correo(nombre, apellido, dominio)

# Mostramos el correo resultante 
console.print(f"📧 [bold BLUE] Su correo institucional es: {correo_final}")