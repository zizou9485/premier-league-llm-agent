import pandas as pd
from sqlalchemy import create_engine
import os
import numpy as np

# Je configure mes fichiers avant de commencer
FILE_NAME = "PL_10_ans.csv"
DB_NAME = "sqlite:///premier_league.db"

if not os.path.exists(FILE_NAME):
    exit(f"Erreur : le fichier {FILE_NAME} est introuvable dans ce dossier.")

# Je lis le CSV et je rends les colonnes plus lisibles
# en remplaçant les espaces par des tirets du bas et les points par rien
df = pd.read_csv(FILE_NAME)
df.columns = [c.replace(' ', '_').replace('.', '').strip() for c in df.columns]

# Nettoyage : on remplace les valeurs vides par NaN puis on supprime ces lignes
df['HomeTeam'] = df['HomeTeam'].replace('', np.nan)
df.dropna(subset=['HomeTeam'], inplace=True)

# Je crée la base de données SQL
engine = create_engine(DB_NAME)

# J'envoie toutes mes données Pandas dans une table SQL : matchs
df.to_sql("matchs", engine, index=False, if_exists="replace")
print(f"{len(df)} matchs importés dans 'premier_league.db'")