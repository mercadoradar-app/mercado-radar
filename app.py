import streamlit as st
from core.api_meli import buscar_top_20_meli

st.set_page_config(page_title="Mercado Radar", layout="wide")

st.title("🔍 Mercado Radar - Rastreador de Preços")

termo = st.text_input("Digite o nome do produto para pesquisar:")

if st.button("Executar Varredura"):
    if termo:
        with st.spinner("Buscando dados na API do Mercado Livre..."):
            # Aqui chamamos a função da API
            df = buscar_top_20_meli(termo)
            
            if not df.empty:
                st.success(f"Busca concluída! Encontrados {len(df)} itens.")
                # Tabela organizada
                st.dataframe(df, width='stretch')
            else:
                st.error("Erro: Não foi possível obter dados da API.")
    else:
        st.warning("Por favor, digite um termo de busca.")