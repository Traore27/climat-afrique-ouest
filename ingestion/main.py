import time

import pandas as pd

from config import VILLES
from extract import extraire_ville, PAUSE_ENTRE_VILLES
from load import json_vers_dataframe, charger


def main():
    """Extrait la météo des 10 villes, puis charge tout dans raw."""
    morceaux = []

    for ville in VILLES:
        print("Extraction :", ville["ville"])
        data = extraire_ville(ville)
        morceaux.append(json_vers_dataframe(ville["ville"], data))
        time.sleep(PAUSE_ENTRE_VILLES)

    df = pd.concat(morceaux, ignore_index=True)
    print("Tableau final (lignes, colonnes) :", df.shape)
    charger(df)


if __name__ == "__main__":
    main()