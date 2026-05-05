import os
from dotenv import load_dotenv
from langchain_community.utilities import SQLDatabase
from langchain_openai import ChatOpenAI
from langchain_community.agent_toolkits import create_sql_agent

# Importation de ma clé API
load_dotenv()

# Connexion à la base de données
db = SQLDatabase.from_uri("sqlite:///premier_league.db")

# On configure le LLM
# temperature=0 pour avoir une précision accrue
llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0)

# On crée l'Agent
agent_executor = create_sql_agent(llm, db=db, agent_type="openai-tools", verbose=True)

# On pose la question à notre agent
question = "Quelles sont toutes les équipes qui ont inscrit le plus de buts lors d'un seul match, et quel était le score exact pour chaque match ?"
print(f"\nQuestion : {question}")

# L'agent génère la requête SQL et retourne la réponse sous forme de phrase
reponse = agent_executor.invoke({"input": question})
print(f"\nRéponse : {reponse['output']}")