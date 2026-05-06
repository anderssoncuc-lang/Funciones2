import pyfiglet 
from rich.console import Console

console = Console()
from colorama import init, Fore, Back, Style

titulo = pyfiglet.figlet_format("Andersson Cuc")
init()
print(Fore.CYAN + titulo + Style.RESET_ALL)
print("*** Ejercicio 1 ***\n")
print(Fore.YELLOW)

# funciones en Python

# Función para calcular horas totales trabajadas
def calcular_horas_totales(lunes, martes, miercoles, jueves, viernes):
    # Suma las horas de cada dia y guarda en la variable total
    total = lunes + martes + miercoles + jueves + viernes
    return total # Devuelve la suma

# Solicitamos horas trabajadas por cada dia de Lunes a viernes
lunes  = float(input(" 😒 Ingrese las horas trabajadas el lunes: "))
martes = float(input(" 👌Ingrese las horas trabajadas el martes: "))
miercoles = float(input("👍Ingrese las horas trabajadas el miercoles: "))
jueves = float(input(" 😊 Ingrese las horas trabajadas el jueves: "))
viernes = float(input(" 😎 Ingrese las horas trabajadas el viernes: "))

# Llamamos a la funcion con los datos ingresados
total_semana = calcular_horas_totales(lunes, martes, miercoles, jueves, viernes)

# Mostramos el total de horas al usuario
console.print(f"👷⏱️ [bold RED] Total de horas trabajadas en la semana: {total_semana}") 