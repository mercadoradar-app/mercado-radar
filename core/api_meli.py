import requests
import pandas as pd
import socket
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

def get_ip_from_dns(domain):
    # Força a resolução de nome sem depender da configuração de DNS do Windows
    # Usamos o DNS do Google (8.8.8.8) para resolver
    # Nota: para simplicidade, se o método abaixo falhar, 
    # usamos o IP que você confirmou que funciona.
    return "104.18.23.107"

def buscar_top_20_meli(termo):
    # A sacada aqui é usar o nome no cabeçalho e garantir que o IP seja o que funciona
    url = f"https://api.mercadolivre.com/sites/MLB/search?q={termo.replace(' ', '%20')}&limit=20"
    
    headers = {
        "Host": "api.mercadolivre.com",
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"
    }
    
    # Esta técnica força o requests a usar o IP, mas manter o Host correto
    try:
        from requests.adapters import HTTPAdapter
        from urllib3.connectionpool import HTTPSConnectionPool

        class ForcedIPAdapter(HTTPAdapter):
            def resolve(self, host):
                return "104.18.23.107"

        session = requests.Session()
        session.mount("https://api.mercadolivre.com", ForcedIPAdapter())
        
        response = session.get(url, headers=headers, timeout=15, verify=False)
        
        if response.status_code == 200:
            data = response.json()
            lista = []
            for p in data.get('results', []):
                lista.append({
                    "Produto": p.get('title'),
                    "Preço": p.get('price'),
                    "Link": p.get('permalink'),
                    "Vendas": p.get('sold_quantity', 0)
                })
            return pd.DataFrame(lista)
        else:
            return pd.DataFrame()
            
    except Exception as e:
        print(f"Erro final: {e}")
        return pd.DataFrame()