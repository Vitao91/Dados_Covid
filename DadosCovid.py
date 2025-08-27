import pandas as pd
import mysql.connector

# Carregar os dados (ajuste o separador se necessário)
df = pd.read_csv("C:/Users/victo/Downloads/caso_full.csv/python.csv")

# Padronizar nomes das cidades
df['city'] = df['city'].astype(str).str.strip().str.title()

# Manter apenas registros de cidades (eliminar place_type != city)
df = df[df['place_type'] == 'city']

# Remover registros sem informações essenciais
df = df.dropna(subset=['city', 'city_ibge_code', 
                       'estimated_population', 
                       'last_available_confirmed', 
                       'last_available_deaths'])

df_relatorio = df[['city', 'city_ibge_code', 
                   'estimated_population', 
                   'last_available_confirmed', 
                   'last_available_deaths']].copy()

con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="aluno@123",
    database="dados_covid"
)

cursor = con.cursor()

for _, row in df_relatorio.iterrows():
    cursor.execute("""
        INSERT INTO covid_dados (city, city_ibge_code, estimated_population, confirmed, deaths)
VALUES (%s, %s, %s, %s, %s)
    """, (row['city'], row['city_ibge_code'], 
          row['estimated_population'], 
          row['last_available_confirmed'], 
          row['last_available_deaths']))

con.commit()
con.close()
print(f"{len(df_relatorio)} registros inseridos no banco.")

