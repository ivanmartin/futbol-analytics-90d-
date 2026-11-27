"""Test de Python v2 · Resumen de un partido.
Escribe las 8 funciones y ejecuta el archivo. Aprobado: 6 o más True."""

jugadores = [
    {"nombre": "Ana",   "equipo": "Rojo", "tiros": 4, "goles": 2, "pases": 40, "pases_ok": 34},
    {"nombre": "Bea",   "equipo": "Rojo", "tiros": 1, "goles": 0, "pases": 55, "pases_ok": 50},
    {"nombre": "Carla", "equipo": "Rojo", "tiros": 3, "goles": 1, "pases": 20, "pases_ok": 15},
    {"nombre": "Dani",  "equipo": "Azul", "tiros": 5, "goles": 1, "pases": 30, "pases_ok": 21},
    {"nombre": "Eli",   "equipo": "Azul", "tiros": 2, "goles": 0, "pases": 8,  "pases_ok": 6},
    {"nombre": "Fran",  "equipo": "Azul", "tiros": 0, "goles": 0, "pases": 0,  "pases_ok": 0},
]


# Tarea 1: devuelve parte / total * 100 redondeado a 1 decimal (round(x, 1)).
# Si total es 0, devuelve 0.0.
def porcentaje(parte, total):
    if total == 0:
        return 0.0
    return round((parte/total) * 100, 1)


# Tarea 2: devuelve la lista de NOMBRES de los jugadores con tiros >= minimo,
# en el mismo orden en el que aparecen.
def con_tiros(jugadores, minimo):
    max_tiradores = []
    for jugador in jugadores:
        if jugador["tiros"] >= minimo:
            max_tiradores.append(jugador["nombre"])
    return max_tiradores


# Tarea 3 (list comprehension): devuelve la lista de los cuadrados de los
# números pares del 1 al 20.
def cuadrados_pares(max_number: int=21) -> list[int]:
    #Dejamos los type hints como ejemplo
    """cuadrados = []
    max_number = 20
    for i in range(1, max_number + 1):
        if i % 2 == 0 and i != 0:
            cuadrados.append(i**2)"""
    return [i**2 for i in range(2, max_number, 2)]


# Tarea 4: devuelve un diccionario con cuántas veces aparece cada palabra del texto.
# Pista: texto.split() separa el texto en palabras.
def frecuencias(texto):
    palabras = texto.lower().split()
    conteo_palabras = {}
    for palabra in palabras:
        conteo_palabras[palabra] = conteo_palabras.get(palabra, 0) + 1
    return conteo_palabras


# Tarea 5: devuelve un diccionario {equipo: goles totales del equipo}.
def goles_por_equipo(jugadores):
    goles_equipo = {}
    """El nuevo diccionario en la clave equipo del diccionario jugadores mirará el valor que tenga
        ya el diccionario en su clave equipo y le sumará los goles del jugador. El valor en la
        clave equipo se actualiza con los goles del diccionario jugadores en cada iteración"""
    for jugador in jugadores:
        goles_equipo[jugador["equipo"]] = goles_equipo.get(jugador["equipo"], 0) + jugador["goles"]
    #print(goles_equipo)  
    return goles_equipo


# Tarea 6: devuelve el diccionario del jugador con el valor más alto en `clave`
# ("tiros", "goles", "pases"...). Si hay empate, el primero que aparezca.
def mejor_jugador(jugadores, clave):
    mvp = {}
    max_value = 0
    for jugador in jugadores:
        if jugador[clave] > max_value:
            max_value = jugador[clave]
            mvp = jugador
    """IMPORTANTE: Si ningún jugador marca, habría que escoger al primero por defecto, con lo que habría que inicializar 
        el diccionario al primer elemento de jugadores."""
    return mvp


# Tarea 7: devuelve {nombre: porcentaje de pases acertados} solo para los jugadores
# con pases >= min_pases. Reutiliza tu función porcentaje.
def precision_por_jugador(jugadores, min_pases):
    jugadores_precision = {}

    for jugador in jugadores:
        if jugador["pases"] >= min_pases:
            #Como tenemos la función porcentaje(parte, total), podemos omitir round((jugador["pases_ok"] / jugador["pases"]) * 100, 1)
            jugadores_precision[jugador["nombre"]] = porcentaje(jugador["pases_ok"], jugador["pases"])

    return jugadores_precision


# Tarea 8: devuelve {"tiros": ..., "goles": ..., "precision_pases": ...} de un equipo.
# precision_pases es el porcentaje de los pases acertados del EQUIPO (suma de todos).
def resumen_equipo(jugadores, equipo):
    resumen = {}
    #los usaremos fuera del blucle para calcular la precisión total en pases del equipo, así no se realiza el cálculo en cada iteración
    pases_realizados = 0
    pases_acertados = 0
    for jugador in jugadores:
        """En caso de usar break, saltaría directamente a calcular la precisión de pases y daría una división por 0
            no daría tiempo a que haya valores para el diccionario y por tanto la operación no se podría realizar. Campos vacíos"""
        if jugador["equipo"] != equipo:
            continue
        #Recordar que en el .get() se mete la clave y no el vlor, se consulta el VALOR que esté ligado a esa CLAVE    
        resumen["tiros"] = resumen.get("tiros", 0) + jugador["tiros"]
        resumen["goles"] = resumen.get("goles", 0) + jugador["goles"]
        pases_realizados += jugador["pases"]
        pases_acertados += jugador["pases_ok"]
    #Como tenemos ya la función porcentaje(parte, total), podemos omitir round((pases_acertados / pases_realizados) * 100, 1)
    resumen["precision_pases"] = porcentaje(pases_acertados, pases_realizados)

    return resumen


# ---------------- COMPROBACIONES (no las modifiques) ----------------
print("T1", porcentaje(34, 40) == 85.0 and porcentaje(0, 0) == 0.0 and porcentaje(1, 3) == 33.3)
print("T2", con_tiros(jugadores, 3) == ["Ana", "Carla", "Dani"] and con_tiros(jugadores, 6) == [])
print("T3", cuadrados_pares() == [4, 16, 36, 64, 100, 144, 196, 256, 324, 400])
print("T4", frecuencias("pase tiro pase gol pase tiro") == {"pase": 3, "tiro": 2, "gol": 1})
print("T5", goles_por_equipo(jugadores) == {"Rojo": 3, "Azul": 1})
print("T6", mejor_jugador(jugadores, "tiros") == jugadores[3] and mejor_jugador(jugadores, "pases") == jugadores[1])
print("T7", precision_por_jugador(jugadores, 10) == {"Ana": 85.0, "Bea": 90.9, "Carla": 75.0, "Dani": 70.0})
print("T8", resumen_equipo(jugadores, "Rojo") == {"tiros": 8, "goles": 3, "precision_pases": 86.1}
      and resumen_equipo(jugadores, "Azul") == {"tiros": 7, "goles": 1, "precision_pases": 71.1})