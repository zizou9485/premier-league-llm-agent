\# Premier League LLM Agent



Après avoir fait l'analyse de la Premier League, j'avais une base de données avec 10 ans de matchs et une question qui me trottait dans la tête : est-ce qu'on peut interroger ces données sans toucher au code ?



L'idée c'est simple : au lieu d'écrire une requête SQL à chaque fois, on branche un LLM directement sur la base et on lui pose la question en français. Il comprend la structure de la table, génère la bonne requête et retourne une réponse lisible.



J'ai testé avec une question concrète — quelles équipes ont marqué le plus de buts en un seul match — et l'agent a retrouvé les scores exacts sans que j'écrive une ligne de SQL.



\## Comment ça marche



`setup\_db.py` charge le CSV et crée une base SQLite locale. `agent.py` connecte un agent LangChain à cette base, lui soumet une question en français, et affiche la réponse. La prochaine étape logique serait de laisser l'utilisateur taper sa propre question dans le terminal plutôt que de modifier le code.



\## Installation



```bash

git clone https://github.com/zizou9485/premier-league-llm-agent.git

cd premier-league-llm-agent

python -m venv venv

venv\\Scripts\\activate

pip install -r requirements.txt

```



Créer un fichier `.env` à la racine :

```

OPENAI\_API\_KEY=ta\_clé\_ici

```



\## Utilisation



```bash

python setup\_db.py  # crée la base de données

python agent.py     # lance l'agent

```



\## Fichiers



```

├── agent.py        # Agent LangChain + question

├── setup\_db.py     # Import CSV → SQLite

├── PL\_10\_ans.csv   # Données Premier League 2013-2023

├── requirements.txt

├── .env            # Clé API OpenAI (non pushé)

└── .gitignore

```



\## Source des données



\[football-data.co.uk](https://www.football-data.co.uk/englandm.php) — données libres d'accès.

