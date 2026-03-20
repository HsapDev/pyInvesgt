import random
import statistics

def entrada():
    capital_inicial = float(input("Insira valor: "))
    if capital_inicial < 0:
        exit("capital menor que zero")

    prazo_investimento = float(input("Insira o prazo: "))
    if prazo_investimento < 0:
        exit("prazo menor que zero")

    aporte = float(input("Insira seu aporte: "))
    if aporte < 0:
        exit("aporte menor que zero")

    cdi_anual = float(input("Insira o CDI: "))
    Cdi_aplicado_cdb = float(input("Insira o percentual do CDB: "))
    Cdi_aplicado_lci_lca = float(input("Insira o percentual da LCI/LCA: "))
    rentabilidade_mensal_fii = float(input("Insira a rentabilidade do FII: "))
    meta_financeira = float(input("Insira a meta: "))

    return capital_inicial, prazo_investimento, aporte, cdi_anual, Cdi_aplicado_cdb, Cdi_aplicado_lci_lca, rentabilidade_mensal_fii, meta_financeira
capital_inicial, prazo_investimento, aporte, cdi_anual, Cdi_aplicado_cdb, Cdi_aplicado_lci_lca, rentabilidade_mensal_fii, meta_financeira =entrada()


def converter_anual_mensal (cdi_anual):
    cdi_mensal = (1+cdi_anual)**(1/12)-1

    return cdi_mensal

def total_investido (capital_inicial,aporte,prazo_investimento):
    total_investido = capital_inicial+(aporte*prazo_investimento)
    return total_investido


def cdb (Cdi_aplicado_cdb,capital_inicial,aporte,prazo_investimento):
   
    cdi_mensal = converter_anual_mensal (cdi_anual)
    taxa = cdi_mensal * (Cdi_aplicado_cdb/100)
    montante = (
        capital_inicial * (1 + taxa)**prazo_investimento
        + aporte * (((1 + taxa)**prazo_investimento - 1) / taxa)
    )
    
    meses_to_dias = prazo_investimento * 30.41
    if (meses_to_dias<=180):
        taxair=0.225
    elif (meses_to_dias>=181 and meses_to_dias<=360):
        taxair=0.20
    elif (meses_to_dias>=361 and meses_to_dias<=720):
        taxair=0.175
    else:
        taxair=0.15
    
    lucro  = montante-capital_inicial
    imposto = lucro *taxair
    lucroLiquido = montante-imposto
     
    return montante, lucroLiquido


def lci_lca (Cdi_aplicado_lci_lca,capital_inicial,aporte,prazo_investimento):
    cdi_mensal = converter_anual_mensal(cdi_anual)
    taxa = cdi_mensal *(Cdi_aplicado_lci_lca/100)
    
    montante = (
        capital_inicial * (1 + taxa)**prazo_investimento
        + aporte * (((1 + taxa)**prazo_investimento - 1) / taxa)
    )
    return montante

def poupanca (capital_inicial,aporte,prazo_investimento):
    taxa = 0.005
    montante = (
        capital_inicial * (1 + taxa)**prazo_investimento
        + aporte * (((1 + taxa)**prazo_investimento - 1) / taxa)
    )
    return montante

def fii(rentabilidade_mensal_fii,aporte,capital_inicial,prazo_investimento):
    taxa =   rentabilidade_mensal_fii/100
    montante = (
        capital_inicial * (1 + taxa)**prazo_investimento
        + aporte * (((1 + taxa)**prazo_investimento - 1) / taxa)
    )
    variacao = random.uniform(-0.03,0.03)
    return montante * (1+variacao) 

def fii_estatistico (rentabilidade_mensal_fii,capital_inicial,aporte,prazo_investimento):
    ##dados aleatorios, para fazer funcionar
    s1= fii(rentabilidade_mensal_fii,capital_inicial,aporte,prazo_investimento)
    s2 =fii(rentabilidade_mensal_fii,capital_inicial,aporte,prazo_investimento)
    s3 =fii(rentabilidade_mensal_fii,capital_inicial,aporte,prazo_investimento)
    s4 = fii(rentabilidade_mensal_fii,capital_inicial,aporte,prazo_investimento)
    s5 = fii(rentabilidade_mensal_fii,capital_inicial,aporte,prazo_investimento)

    simulacao = [s1,s2,s3,s4,s5]
    media  =statistics.mean(simulacao)
    mediana  =statistics.median(simulacao)
    desvio  =statistics.stdev(simulacao)

    return media,mediana,desvio



