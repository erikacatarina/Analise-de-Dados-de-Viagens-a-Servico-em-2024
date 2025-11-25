# Análise exploratória do dataset de viagens (GOV) em 2024

import pandas as pd

caminho_dados = '/content/drive/MyDrive/AD/Viagens a serviço/2024_Viagem.csv'
pd.set_option('display.max_columns', None)
pd.set_option('display.float_format', '{:2f}'.format)
df_viagens = pd.read_csv(caminho_dados, encoding='windows-1252', sep=';', decimal=',')

# Checando as principais informações

df_viagens.info()
print(df_viagens)

# Formatando os dados e criando colunas para análise exploratória

df_viagens['Nome órgão solicitante'].str.upper().str.replace('Ministério', 'Min.')
df_viagens['Valor total gasto'] = (df_viagens['Valor diárias'] + df_viagens['Valor passagens'] + df_viagens['Valor outros gastos']) - df_viagens['Valor devolução']
df_viagens['Valor total gasto'].round(2)
print(df_viagens)

# Correlação entre cargos, instituições e viagens

df_viagens['Nome órgão solicitante'].value_counts().reset_index() # contando os órgãos solicitantes de viagens

(df_viagens['Cargo'].value_counts(normalize=True) * 100).rename('Proporção de viagem por cargo').reset_index() # contando quantos cargos tem na tabela, normalizando-os para mostrar em % e renomeando a coluna nova com os valores

df_viagens.groupby("Cargo")["Valor total gasto"].sum().reset_index().sort_values(by="Valor total gasto", ascending=False) # agrupando a quantia total (soma) gasta em viagens por cargo em ordem decrescente

df_viagens.groupby("Cargo")["Valor total gasto"].mean().reset_index().sort_values(by="Valor total gasto", ascending=False) # agrupando a quantia média gasta em viagens por cargo em ordem decrescente

df_viagens.groupby("Cargo")["Valor total gasto"].max().reset_index().sort_values(by="Valor total gasto", ascending=False) # agrupando a quantia máxima gasta em uma viagem e descobrindo em qual cargo ocorreu em ordem decrescente

menor_valor_gasto = df_viagens.groupby("Cargo")["Valor total gasto"].min().reset_index().sort_values(by="Valor total gasto", ascending=False)
valor_minimo_gasto_positivo = menor_valor_gasto[menor_valor_gasto['Valor total gasto'] > 0]  # agrupando a quantia mínima gasta em uma viagem e descobrindo em qual cargo ocorreu em ordem decrescente

# Encontrando as viagens que representam mais de 1% do total

viagens_por_cargo = (df_viagens['Cargo'].value_counts(normalize=True) * 100).rename('Proporção de viagem por cargo').reset_index()
filtro_mais_1_pct = viagens_por_cargo['Proporção de viagem por cargo'] > 1
print(viagens_por_cargo[filtro_mais_1_pct])


# Filtrando gastos por cargos

    ## Total por cargo específico

filtro_tecnico = viagens_por_cargo['Cargo'].str.startswith('TECNICO')
print(viagens_por_cargo[filtro_mais_1_pct & filtro_tecnico])

filtro_professor = viagens_por_cargo['Cargo'].str.startswith('PROFESSOR')
print(viagens_por_cargo[filtro_mais_1_pct & filtro_professor])

filtro_auditor = viagens_por_cargo['Cargo'].str.startswith('AUDITOR')
print(viagens_por_cargo[filtro_mais_1_pct & filtro_auditor])

    ## Total por cargo (abrangente)

soma_tecnico = viagens_por_cargo[filtro_mais_1_pct & filtro_tecnico]['Proporção de viagem por cargo'].sum().round(2)
soma_professor = viagens_por_cargo[filtro_mais_1_pct & filtro_professor]['Proporção de viagem por cargo'].sum().round(2)
soma_auditor = viagens_por_cargo[filtro_mais_1_pct & filtro_auditor]['Proporção de viagem por cargo'].sum().round(2)

print(soma_tecnico, soma_professor, soma_auditor)

# Viagem mais cara

gastos_totais_por_cargo = df_viagens.groupby("Cargo")["Valor total gasto"].sum().reset_index()
gastos_totais_por_cargo
viagens_acima_100k = gastos_totais_por_cargo[gastos_totais_por_cargo['Valor total gasto'] > 100_000].idxmax()
viagens_acima_100k

# Qtde de cargos desconhecidos

df_viagens['Cargo'].isnull().sum()

# Transformando colunas para o padrão do python

df_viagens['Período - Data de início'] = pd.to_datetime(
    df_viagens['Período - Data de início'], 
    format='%d/%m/%Y', 
    errors='coerce'
    )

df_viagens['Período - Data de fim'] = pd.to_datetime(
    df_viagens['Período - Data de fim'], 
    format='%d/%m/%Y', 
    errors='coerce'
    )

# Criando a coluna "mês das viagens"

df_viagens['Mês da viagem'] = df_viagens['Período - Data de início'].dt.month_name()

# Duração das viagens

df_viagens['Duração da viagem(em dias)'] = df_viagens['Período - Data de fim'] - df_viagens['Período - Data de início']

media_duracao_viagens = df_viagens['Duração da viagem(em dias)'].mean()
media_duracao_viagens

# Viagem que mais durou

viagens_por_mes = df_viagens['Mês da viagem'].value_counts().reset_index().sort_values(by='Mês da viagem')

# Mês mais recorrente de viagens

porcentagem_mes_sobre_total = (df_viagens['Mês da viagem']
                               .value_counts(normalize=True)*100).reset_index().sort_values(by='Mês da viagem')
porcentagem_mes_sobre_total.round(2)
porcentagem_mes_sobre_total
