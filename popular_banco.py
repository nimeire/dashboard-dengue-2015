import os
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()
uri = os.getenv("MONGO_URI")

client = MongoClient(uri)
db = client["dengueBrasil"]

# 1. Populando a coleção principal da Região Norte
colecao = db["casos_dengue_2022"]
colecao.delete_many({})

dados_norte = [
    {"regiao": "Norte", "estado": "AM", "cidade": "Manaus", "ano": 2024, "casos": 28000},
    {"regiao": "Norte", "estado": "PA", "cidade": "Belém", "ano": 2024, "casos": 21000},
    {"regiao": "Norte", "estado": "RO", "cidade": "Porto Velho", "ano": 2024, "casos": 14500},
    {"regiao": "Norte", "estado": "AC", "cidade": "Rio Branco", "ano": 2024, "casos": 9800},
    {"regiao": "Norte", "estado": "AP", "cidade": "Macapá", "ano": 2024, "casos": 6500},
    {"regiao": "Norte", "estado": "RR", "cidade": "Boa Vista", "ano": 2024, "casos": 7200},
    {"regiao": "Norte", "estado": "TO", "cidade": "Palmas", "ano": 2024, "casos": 8900},
]
colecao.insert_many(dados_norte)

# 2. Populando a coleção das 8 cidades da Região Norte
colecao_cidades = db["casos_cidades_norte"]
colecao_cidades.delete_many({})

dados_cidades = [
    {"cidade": "Manaus", "casos": 28000},
    {"cidade": "Belém", "casos": 21000},
    {"cidade": "Porto Velho", "casos": 14500},
    {"cidade": "Rio Branco", "casos": 9800},
    {"cidade": "Palmas", "casos": 8900},
    {"cidade": "Boa Vista", "casos": 7200},
    {"cidade": "Macapá", "casos": 6500},
    {"cidade": "Santarém", "casos": 5400}
]
colecao_cidades.insert_many(dados_cidades)

print("Banco de dados populado com sucesso para a Região Norte (2022-2025)!")