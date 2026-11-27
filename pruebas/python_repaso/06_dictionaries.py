"""Intentar resolver el ejercicio 04_fuinciones.py pero esta vez con diccionarios"""
import random


#variables globales PARTIDOS, PUNTOS POR VICTORIA, PUNTOS POR EMPATE
NUM_MATCHES = 38
POINTS_WIN = 3
POINTS_TIE = 1

def calculate_points(season):
    #VARIABLES GLOBALES PARA ASEGURAR COMPORTAMIENTO
    return season["victorias"] * POINTS_WIN + season["empates"] * POINTS_TIE

def print_result(points, season):
    #MODIFICAR PRINT PARA QUE SE VEA BIEN, O PRINT() POR LÍNEA O f"" y siguiente linea 
    # igual dentro de paréntesis
    print(
        f"The team has ended the season with: {points} points,\n"
        f"which are {season["victorias"]} wins, {season["empates"]} ties and {season["derrotas"]}"
        f" loses in {NUM_MATCHES} games played"
    )
def simulate_matches(matches):
    """The team has a 50% chance of a win, a 20% chance of a loss, and a 30% chance of a tie."""
    #Victorias, empates y derrotas ARREGLAR E INICIALIZAR A 0 PARA EVITAR CREAR VARIABLES DE MÁS
    season_stats = {}
    while matches >= 1:
        result = random.randint(1, 10)
        if result <= 2:
            season_stats["derrotas"] = season_stats.get("derrotas", 0) + 1
        if result <= 5:
            season_stats["empates"] = season_stats.get("empates", 0) + 1
        else:
            season_stats["victorias"] = season_stats.get("victorias", 0) + 1
        "Empezamos en 38 partidos, simulamos hasta que queden 0"
        matches -= 1
    
    return season_stats

### --MAIN--
if __name__ == "__main__":
    #Simulamos la temporada en 38 partidos según la lógica establecida
    simulated_season = simulate_matches(NUM_MATCHES)
    #Una vez tenemos el número de victorias, derrotas y empates, calculamos los puntos
    total_points = calculate_points(simulated_season)
    #Al obtener los puntos, podemos imprimir por pantalla la simulación global
    print_result(total_points, simulated_season) 
    