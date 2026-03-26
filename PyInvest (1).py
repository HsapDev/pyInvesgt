import math
import random
import datetime
import statistics
import locale 

locale.setlocale(locale.LC_ALL, "pt_BR.UTF-8")

def entrada():
    print("==================== PYINVEST ====================")
    capital_inicial = float(input("Capital Inicial (R$): "))
    if capital_inicial < 0:
        exit("ERRO: Capital é menor do que zero.")

    aporte = float(input("Aporte Mensal (R$): "))
    if aporte < 0:
        exit("ERRO: Aporte é menor do que zero.")

    prazo_investimento = float(input("Prazo do investimento (meses): "))
    if prazo_investimento < 0:
        exit("ERRO: Prazo é menor do que zero.")

    cdi_anual = float(input("CDI Anual (%): ")) / 100
    cdi_aplicado_cdb = float(input("Percentual CDI no CDB (%): ")) / 100
    cdi_aplicado_lci_lca = float(input("Percentual CDI no LCI/LCA (%): ")) / 100
    rentabilidade_mensal_fii = float(input("Rentabilidade FII (%): ")) / 100
    meta_financeira = float(input("Meta Financeira (R$): "))
    print("\n==================================================")

    return capital_inicial, prazo_investimento, aporte, cdi_anual, cdi_aplicado_cdb, cdi_aplicado_lci_lca, rentabilidade_mensal_fii, meta_financeira

capital_inicial, prazo_investimento, aporte, cdi_anual, cdi_aplicado_cdb, cdi_aplicado_lci_lca, rentabilidade_mensal_fii, meta_financeira = entrada()

def converter_anual_mensal(cdi_anual):
    cdi_mensal = (1 + cdi_anual) ** (1/12) - 1
    return cdi_mensal

def total_investido(capital_inicial, aporte, prazo_investimento):
    total_investido = capital_inicial + (aporte * prazo_investimento)
    return total_investido

def retornar_montante(capital_inicial, taxa, prazo_investimento, aporte):
    montante = capital_inicial * (1 + taxa) ** prazo_investimento + aporte * (((1 + taxa) ** prazo_investimento - 1) / taxa)
    return montante

def cdb(cdi_aplicado_cdb, capital_inicial, aporte, prazo_investimento):
    cdi_mensal = converter_anual_mensal(cdi_anual)
    taxa = cdi_mensal * cdi_aplicado_cdb
    montante = retornar_montante(capital_inicial, taxa, prazo_investimento, aporte)
    
    meses_to_dias = prazo_investimento * 30
    if meses_to_dias <= 180:
        taxair = 0.225
    elif meses_to_dias <= 360:
        taxair = 0.20
    elif meses_to_dias <= 720:
        taxair = 0.175
    else:
        taxair = 0.15
    
    total = capital_inicial + (aporte * prazo_investimento)
    lucro = montante - total
    imposto = lucro * taxair
    lucroLiquido = montante - imposto
     
    return lucroLiquido

def lci_lca(cdi_aplicado_lci_lca, capital_inicial, aporte, prazo_investimento):
    cdi_mensal = converter_anual_mensal(cdi_anual)
    taxa = cdi_mensal * cdi_aplicado_lci_lca
    
    montante = retornar_montante(capital_inicial, taxa, prazo_investimento, aporte)
    return montante

def poupanca(capital_inicial, aporte, prazo_investimento):
    taxa = 0.005

    montante = retornar_montante(capital_inicial, taxa, prazo_investimento, aporte)
    return montante

def fii(rentabilidade_mensal_fii, aporte, capital_inicial, prazo_investimento):
    taxa = rentabilidade_mensal_fii
    montante = retornar_montante(capital_inicial, taxa, prazo_investimento, aporte)

    variacao = random.uniform(-0.03, 0.03)
    return montante * (1 + variacao) 

def fii_estatistico(rentabilidade_mensal_fii, capital_inicial, aporte, prazo_investimento):
    s1 = fii(rentabilidade_mensal_fii, aporte, capital_inicial, prazo_investimento)
    s2 = fii(rentabilidade_mensal_fii, aporte, capital_inicial, prazo_investimento)
    s3 = fii(rentabilidade_mensal_fii, aporte, capital_inicial, prazo_investimento)
    s4 = fii(rentabilidade_mensal_fii, aporte, capital_inicial, prazo_investimento)
    s5 = fii(rentabilidade_mensal_fii, aporte, capital_inicial, prazo_investimento)

    simulacao = [s1, s2, s3, s4, s5]
    media = statistics.mean(simulacao)
    mediana = statistics.median(simulacao)
    desvio = statistics.stdev(simulacao)

    return media, mediana, desvio

def formatar_valores_reais(valor):
    return locale.currency(valor, grouping=True)

def resgatar_data(prazo_investimento):
    data_atual = datetime.date.today()
    data_resgate = data_atual + datetime.timedelta(days=prazo_investimento * 30)

    return data_atual.strftime("%d/%m/%Y"), data_resgate.strftime("%d/%m/%Y")

def gerar_barra(valor, maior_valor):
    blocos = math.floor((valor * 50) / maior_valor)
    return "█" * blocos

def gerar_relatorio():
    data_atual, data_resgate = resgatar_data(prazo_investimento)
    valor_total_investido = formatar_valores_reais(total_investido(capital_inicial, aporte, prazo_investimento))

    lucro_liquido_cdb = cdb(cdi_aplicado_cdb, capital_inicial, aporte, prazo_investimento)
    montante_lci = lci_lca(cdi_aplicado_lci_lca, capital_inicial, aporte, prazo_investimento)
    montante_poupanca = poupanca(capital_inicial, aporte, prazo_investimento)
    media_fii, mediana_fii, desvio_fii = fii_estatistico(rentabilidade_mensal_fii, capital_inicial, aporte, prazo_investimento)

    maior_valor = max(lucro_liquido_cdb, montante_lci, montante_poupanca, media_fii)

    barra_cdb = gerar_barra(lucro_liquido_cdb, maior_valor)
    barra_lci = gerar_barra(montante_lci, maior_valor)
    barra_poupanca = gerar_barra(montante_poupanca, maior_valor)
    barra_fii = gerar_barra(media_fii, maior_valor)

    if maior_valor == lucro_liquido_cdb:
        melhor_nome = "CDB"
    elif maior_valor == montante_lci:
        melhor_nome = "LCI/LCA"
    elif maior_valor == montante_poupanca:
        melhor_nome = "Poupança"
    else:
        melhor_nome = "FII (Média)"

    print(f"""RELATÓRIO PYINVEST - {data_atual}
Data estimada de resgate: {data_resgate}
Total investido: {valor_total_investido}
--------------------------------------------------
CDB          : {formatar_valores_reais(lucro_liquido_cdb)}
Gráfico      : {barra_cdb}
LCI/LCA      : {formatar_valores_reais(montante_lci)}
Gráfico      : {barra_lci}
Poupança     : {formatar_valores_reais(montante_poupanca)}
Gráfico      : {barra_poupanca}
FII (Média)  : {formatar_valores_reais(media_fii)}
Gráfico      : {barra_fii}
--------------------------------------------------
Estatísticas FII (Mediana): {formatar_valores_reais(mediana_fii)}
Desvio Padrão FII: {formatar_valores_reais(desvio_fii)}
Meta atingida? {"Sim" if maior_valor >= meta_financeira else "Não"}

Melhor opção: {melhor_nome} com {formatar_valores_reais(maior_valor)}""")

gerar_relatorio()