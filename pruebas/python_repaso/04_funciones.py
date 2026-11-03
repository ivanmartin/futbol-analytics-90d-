import random


#variables globales PARTIDOS, PUNTOS POR VICTORIA, PUNTOS POR EMPATE
NUM_MATCHES = 38
POINTS_WIN = 3
POINTS_TIE = 1

def calculate_points(wins, ties):
    #VARIABLES GLOBALES PARA ASEGURAR COMPORTAMIENTO
    return (wins * POINTS_WIN + ties * POINTS_TIE)

def print_result(points, wins, ties, loses):
    #MODIFICAR PRINT PARA QUE SE VEA BIEN, O PRINT() POR LÍNEA O f"" y siguiente linea 
    # igual dentro de paréntesis
    print(
        f"The team has ended the season with: {points} points,\n"
        f"which are {wins} wins, {ties} ties and {loses} loses in "
        f"{wins+ties+loses} games played"
    )
def simulate_matches(matches):
    """The team has a 20% chance of a win, a 30% chance of a loss, and a 50% chance of a tie."""
    #Victorias, empates y derrotas ARREGLAR E INICIALIZAR A 0 PARA EVITAR CREAR VARIABLES DE MÁS
    season_stats = [0, 0, 0]

    for _ in range(matches):
        result = random.randint(1,10) #CAMBIAR Y QUE EL BUCLE SE ITERE SOBRE VACÍO O CON UN WHILE

        if result <= 2:
            season_stats[0] += 1 #Victorias
            continue
        elif 3 <= result <= 5:
            season_stats[2] += 1 #Derrotas
            continue
        else:
            season_stats[1] += 1 #Empates
    
    return season_stats

### --MAIN--
if __name__ == "__main__":
    simulated_season = simulate_matches(NUM_MATCHES)
    #LA TRIPLE ASIGNACION NO SE HACE CON CADA ELEMENTO, EL DESEMPAQUETADO ES DIRECTO DE LA LISTA
    victories, draws, defeats = simulated_season
    #CAMBIAR ASIGNACIÓN, UNA VEZ TENEMOS WINS Y TIES SE LO PASAMOS A CALC POINTS
    total_points = calculate_points(victories, draws)
    
    print_result(total_points, victories, draws, defeats) 
    #print(f"The team has ended with")