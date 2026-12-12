from statsbombpy import sb
import pandas as pd

def load_match_events(match_id: int) -> pd.DataFrame:
    """Función que recibe el id de un partido y devuelve un DataFrame
       del partido con todos los eventos del mismo, siendo cada fila
       una acción del partido"""
    try:
        events = sb.events(match_id=match_id)
        return events
    
    except Exception as error:
        print("Se ha producido el error: ", error)
        return pd.DataFrame()


