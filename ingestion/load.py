from datetime import datetime, timezone

import pandas as pd
from sqlalchemy import create_engine, text

from config import DB_URL


def json_vers_dataframe(nom_ville, data):
    """Transforme la réponse de l'API (rangée en colonnes) en tableau pandas."""
    df = pd.DataFrame(data["daily"])
    df.insert(0, "ville", nom_ville)
    df["_charge_le"] = datetime.now(timezone.utc)
    return df


def charger(df):
    """Vide la table raw, puis y écrit tout le tableau, en une seule transaction."""
    moteur = create_engine(DB_URL)
    with moteur.begin() as connexion:
        connexion.execute(text("CREATE SCHEMA IF NOT EXISTS raw"))
        connexion.execute(text("""
            CREATE TABLE IF NOT EXISTS raw.meteo_journaliere (
                ville                TEXT,
                time                 TEXT,
                temperature_2m_max   DOUBLE PRECISION,
                temperature_2m_min   DOUBLE PRECISION,
                temperature_2m_mean  DOUBLE PRECISION,
                precipitation_sum    DOUBLE PRECISION,
                wind_speed_10m_max   DOUBLE PRECISION,
                _charge_le           TIMESTAMPTZ
            )
        """))
        connexion.execute(text("TRUNCATE TABLE raw.meteo_journaliere"))
        df.to_sql("meteo_journaliere", connexion, schema="raw",
                  if_exists="append", index=False)
    print(f"{len(df)} lignes chargées dans raw.meteo_journaliere")


# Test sur une seule ville
if __name__ == "__main__":
    from config import VILLES
    from extract import extraire_ville

    abidjan = VILLES[0]
    data = extraire_ville(abidjan)
    df = json_vers_dataframe(abidjan["ville"], data)
    charger(df)