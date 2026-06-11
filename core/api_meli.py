import requests
import time
import pandas as pd
import random

def buscar_top_20_meli(termo):
    # Atraso aleatório para parecer um humano navegando
    time.sleep(random.uniform(2, 5)) 
    
    url = f"https://api.mercadolivre.com/sites/MLB/search?q={termo.replace(' ', '%20')}&limit=20"
    
    # Cabeçalhos robustos para parecer um navegador Chrome real
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36",
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,*/*;q=0.8",
        "Accept-Language": "pt-BR,pt;q=0.9,en-US;q=0.8,en;q=0.7",
        "Connection": "keep-alive",
        "Upgrade-Insecure-Requests": "1",
        "Cache-Control": "max-age=0"
    }
    
    try:
        response = requests.get(url, headers=headers, timeout=15)
        if response.status_code == 200:
            # ... resto do seu código de processamento ...
        else:
            return pd.DataFrame()
    except Exception as e:
        return pd.DataFrame()
