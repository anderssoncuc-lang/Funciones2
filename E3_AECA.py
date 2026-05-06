import pyfiglet 
from rich.console import Console

console = Console()
from colorama import init, Fore, Back, Style

titulo = pyfiglet.figlet_format("Andersson Cuc")
init()
print(Fore.MAGENTA + titulo + Style.RESET_ALL)
print("*** Ejercicio 3 ***\n")
print(Fore.CYAN)

# funciones en Python
# Funcion que calcula el pago total multiplicando horas  x tarifa 
def calcular_pago(horas, tarifa):
    total = horas * tarifa #Realiza el calculo 
    return total # duvuelve el pago calculado 

# Solicitamos cantidad de horas trabajadas 
horas = float(input (" 👷 Ingrese cantidad de horas trabajadas:"))

#Solicitamos tarifa por hora
tarifa =float(input(" 💸Ingrese tarifa por hora:"))

# Llamamos a la funcion para obtener el pago total 
pago = calcular_pago(horas, tarifa)

# Mostramos el pago total al usuario 
console.print(f"💰 [bold GREEN] El pago total es: {pago}")