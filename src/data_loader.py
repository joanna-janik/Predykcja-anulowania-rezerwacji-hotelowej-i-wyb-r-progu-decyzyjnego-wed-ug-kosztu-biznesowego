import pandas as pd

def wczytaj_dane(sciezka):
    df = pd.read_csv(sciezka)
    return df