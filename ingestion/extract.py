import time
import requests
from config import URL_ARCHIVE, DATE_DEBUT, DATE_FIN, VARIABLES, VILLES

PAUSE_ENTRE_VILLES = 5     # secondes de pause entre deux appels
ATTENTE_SI_429 = 60        # secondes d'attente si l'API dit "trop de requêtes"
NB_ESSAIS = 3              # nombre maximum de tentatives par ville


def extraire_ville(ville):
    """Appelle l'API pour UNE ville et renvoie la réponse JSON brute."""
    params = {
        "latitude": ville["latitude"],
        "longitude": ville["longitude"],
        "start_date": DATE_DEBUT,
        "end_date": DATE_FIN,
        "daily": ",".join(VARIABLES),
        "timezone": "GMT",
    }
    for essai in range(1, NB_ESSAIS + 1):      # essai = 1, puis 2, puis 3
        reponse = requests.get(URL_ARCHIVE, params=params, timeout=30)
        if reponse.status_code == 429:          # l'API demande de ralentir
            print(f"  429 pour {ville['ville']} : pause de {ATTENTE_SI_429} s (essai {essai}/{NB_ESSAIS})")
            time.sleep(ATTENTE_SI_429)          # on attend...
            continue                            # ...puis on recommence la boucle (nouvel essai)
        reponse.raise_for_status()              # toute autre erreur : on arrête
        return reponse.json()                   # succès : on renvoie les données
    # Si on arrive ici, les 3 essais ont échoué
    raise RuntimeError(f"Échec pour {ville['ville']} après {NB_ESSAIS} essais")


if __name__ == "__main__":
    for ville in VILLES:
        data = extraire_ville(ville)
        nb_jours = len(data["daily"]["time"])
        print(ville["ville"], ":", nb_jours, "jours")
        time.sleep(PAUSE_ENTRE_VILLES)          # politesse envers l'API