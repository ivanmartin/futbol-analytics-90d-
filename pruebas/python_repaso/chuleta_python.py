"""En este archivo, en primer lugar vemos qué es f-string, función integrada enumerate y docstring"""

nombre, goles = "Ana", 2    # Doble asignación a dos variables, separamos con comas
print(f"{nombre} marcó {goles} goles")               # f-string: variables dentro del texto

jugadores = ["Ana", "Bea"]
for i, jugador in enumerate(jugadores, start=1):  # enumerate: posición + elemento
# Enumerate: nos permite obtener índice y valor de una tupla, lista, conjunto de
# valores A LA VEZ, de forma sencilla y directa. Útil para llevar la cuenta por ejm
    #print(i, jugador)
    print(f"{i} {jugador}")
# Podemos ver que i no empieza en 0, sino en 1, porque se lo indicamos en start=1

def porcentaje(parte, total):
    """Devuelve parte/total en %, con 1 decimal."""   # docstring: qué hace la función
    return round(parte / total * 100, 1)

########################   En esta parte vemos List Comprehension, Dict Comprehension y Type Hints     ####################################

jugadores = [{"nombre": "Ana", "tiros": 4}, {"nombre": "Bea", "tiros": 1}]

# LIST COMPREHENSION: [expresión|valor for elemento in secuencia if condición]
cuadrados = [n ** 2 for n in range(2, 21, 2)]                     # [4, 16, 36, ...]  (** es potencia; ^ NO lo es)
print(f"Los cuadrados con list comprehension son: {cuadrados}")
# El mismo bucle for, sin comprensión:
cuadrados = []
for n in range(2, 21, 2):
    cuadrados.append(n ** 2)
print(f"Los cuadrados sin list comprehension son: {cuadrados}")

con_muchos_tiros = [j["nombre"] for j in jugadores if j["tiros"] >= 3]   # ["Ana"]
print(f"con_muchos_tiros con list comprehension es: {con_muchos_tiros}")
# Mismo bucle para con_muchos_tiros sin comprensión:
con_muchos_tiros = []
for j in jugadores:
    if j["tiros"] >= 3:
        con_muchos_tiros.append(j["nombre"])
print(f"con_muchos_tiros sin list comprehension es: {con_muchos_tiros}")

# DICT COMPREHENSION: {clave: valor for elemento in secuencia if condición}
tiros = {j["nombre"]: j["tiros"] for j in jugadores}              # {"Ana": 4, "Bea": 1}
print(f"Los tiros de cada jugador con dict comprehension son: {tiros}")
# Mismo diccionatio pero sin dict comprehension
tiros = {}
for j in jugadores:
    tiros[j["nombre"]] = j.get("tiros", 0)
print(f"Los tiros de cada jugador sin dict comprehension son: {tiros}")
# TYPE HINTS: anotan el tipo esperado. Python NO los comprueba al ejecutar.
def porcentaje(parte: int, total: int) -> float:                   # parámetros y tipo de retorno
    ...
def cuadrados_pares() -> list[int]:                                # devuelve una lista de enteros
    ...
x: int = 5                                                         # variable: nombre: tipo = valor