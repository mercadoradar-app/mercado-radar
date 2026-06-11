def calcular_precificacao(preco_venda, custo_gobox, tipo_anuncio): 
    """Calcula margem líquida considerando taxas estimadas do Mercado Livre""" 
    # Taxas aproximadas do ML 
    tarifa_porcentagem = 0.12 if tipo_anuncio == "Clássico" else 0.17 
    taxa_fixa = 6.00 if preco_venda < 79.00 else 0.00 
     
    comissao_meli = (preco_venda * tarifa_porcentagem) + taxa_fixa 
    lucro_liquido = preco_venda - custo_gobox - comissao_meli 
    margem_lucro = (lucro_liquido / preco_venda) * 100 if preco_venda > 0 else 0 
     
    return { 
        'comissao_meli': comissao_meli, 
        'lucro_liquido': lucro_liquido, 
        'margem_lucro': margem_lucro 
    } 
