import mysql.connector
import pandas as pd

# Conexão com o banco
con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="aluno@123",
    database="dados_covid"
)

# Consulta os dados
query = """
SELECT city, city_ibge_code, estimated_population, confirmed, deaths
FROM covid_dados
"""
df = pd.read_sql(query, con)

# 1️⃣ Casos de morte por cidade (agrupado e ordenado)
mortes_por_cidade = df.groupby('city')['deaths'].sum().sort_values(ascending=False)

# 2️⃣ População estimada antes e depois dos casos (sem duplicar cidades)
df['populacao_pos_casos'] = df['estimated_population'] - df['confirmed']

# Agrupar por cidade e pegar o registro com maior número de casos (mais representativo)
populacao_comparativa = df.loc[df.groupby('city')['confirmed'].idxmax()][
    ['city', 'estimated_population', 'populacao_pos_casos']
].sort_values(by='estimated_population', ascending=False)

# 3️⃣ Cidade com maior número de casos
cidade_maior_casos = df.loc[df['confirmed'].idxmax()]

# 4️⃣ Cidade com menor número de casos
cidade_menor_casos = df.loc[df['confirmed'].idxmin()]

# 5️⃣ Exibir relatório
print("\n📊 RELATÓRIO COVID POR CIDADE\n")

print("🔹 Casos de morte por cidade:")
print(mortes_por_cidade.head(10))  # mostra as 10 cidades com mais mortes

print("\n🔹 População estimada antes e depois dos casos :")
print(populacao_comparativa.head(10))  # mostra as 10 cidades com maior população

print("\n🔹 Cidade com MAIOR número de casos:")
print(f"{cidade_maior_casos['city']} — {cidade_maior_casos['confirmed']} casos")

print("\n🔹 Cidade com MENOR número de casos:")
print(f"{cidade_menor_casos['city']} — {cidade_menor_casos['confirmed']} casos")

# Fechar conexão
con.close()