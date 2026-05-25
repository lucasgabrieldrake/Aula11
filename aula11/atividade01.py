import pandas as pd

cinema = {
    'Filmes': ['V de Vingança', 'Interestelar', 'Jogos Vorazes'],
    'Lançamento': [2005, 2013, 2014],
    'Genero': ['Ação', 'Ficção Cientifica', 'Distópia'],
}

print('\nDATAFRAME (PANDAS)')
print(30*'_')
df_cinema = pd.DataFrame(cinema)
print(df_cinema)
print(df_cinema['Filmes'])

