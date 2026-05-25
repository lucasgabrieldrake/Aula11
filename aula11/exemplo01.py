import pandas as pd 

dados = {
    'cargos': ['assistente','auxiliar','gerente'],
    'salarios': [2500, 1800, 7500]
}

print('\nInformações dos Funcionários: ')
print(30*'_')
print(dados)
print(dados['cargos'])
print(dados['salarios'])
print(dados['salarios'][2]) #Imprmindo um salário especifico

#Pandas:
# --------------------------------------------------------------

print('\nDATAFRAME (PANDAS)')
print(30*'_')
df_dados = pd.DataFrame(dados)
print(df_dados)
print(df_dados['cargos']) # Series
print(df_dados['salarios'].sum()) # Total
print(df_dados['salarios'].max()) # Maior
print(df_dados['salarios'].min()) # Menor
print(df_dados['salarios'].mean()) 