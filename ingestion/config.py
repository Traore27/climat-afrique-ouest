import os
from datetime import date, timedelta

from dotenv import load_dotenv

# Lire le fichier .env et mettre ses variables en mémoire
load_dotenv()

# Adresse de l'API d'historique météo (gratuite, sans clé)
URL_ARCHIVE = "https://archive-api.open-meteo.com/v1/archive"

# Période : du 1er janvier 2021 jusqu'à il y a 7 jours
DATE_DEBUT = "2021-01-01"
DATE_FIN = (date.today() - timedelta(days=7)).isoformat()

# Les mesures journalières qu'on demande à l'API
VARIABLES = [
    "temperature_2m_max",
    "temperature_2m_min",
    "temperature_2m_mean",
    "precipitation_sum",
    "wind_speed_10m_max",
]

# Les 10 villes suivies
VILLES = [
    {"ville": "Abidjan",      "latitude": 5.36,  "longitude": -4.01},
    {"ville": "Yamoussoukro", "latitude": 6.82,  "longitude": -5.28},
    {"ville": "Bouaké",       "latitude": 7.69,  "longitude": -5.03},
    {"ville": "Korhogo",      "latitude": 9.46,  "longitude": -5.63},
    {"ville": "Accra",        "latitude": 5.60,  "longitude": -0.19},
    {"ville": "Lomé",         "latitude": 6.13,  "longitude": 1.22},
    {"ville": "Cotonou",      "latitude": 6.37,  "longitude": 2.39},
    {"ville": "Ouagadougou",  "latitude": 12.37, "longitude": -1.52},
    {"ville": "Bamako",       "latitude": 12.64, "longitude": -8.00},
    {"ville": "Dakar",        "latitude": 14.69, "longitude": -17.44},
]

# Adresse de connexion à PostgreSQL, construite à partir du fichier .env
DB_URL = (
    f"postgresql+psycopg2://{os.getenv('POSTGRES_USER')}:{os.getenv('POSTGRES_PASSWORD')}"
    f"@{os.getenv('POSTGRES_HOST')}:{os.getenv('POSTGRES_PORT')}/{os.getenv('POSTGRES_DB')}"
)


# Petit test : ce bloc ne s'exécute que si on lance CE fichier directement
if __name__ == "__main__":
    print("Période :", DATE_DEBUT, "→", DATE_FIN)
    print("Nombre de villes :", len(VILLES))
    print("Base lue dans .env :", os.getenv("POSTGRES_DB"), "sur le port", os.getenv("POSTGRES_PORT"))