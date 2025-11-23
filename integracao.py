# integracao.py
import pandas as pd
import requests
from dotenv import load_dotenv
import os

load_dotenv()
API_URL = os.getenv("API_ENDPOINT", "https://httpbin.org/post")

df = pd.read_excel("entrada.xlsx")
resultados = []
for _, row in df.iterrows():
    payload = {"nome": row.get("nome"), "valor": row.get("valor")}
    r = requests.post(API_URL, json=payload, timeout=10)
    resultados.append({"request": payload, "response_status": r.status_code})

saida = pd.DataFrame(resultados)
saida.to_excel("saida.xlsx", index=False)
print("Processo finalizado. Arquivo salvo: saida.xlsx")
