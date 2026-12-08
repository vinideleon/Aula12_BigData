import pandas as pd

estoque = [
    25, 48, 12, 35, 60,
    18, 42, 15, 75, 30,
    55, 20, 90, 10, 38,
    65, 45, 28, 80, 50,
    32, 70, 15, 95, 40,
    22, 58, 50, 100, 18,
    45, 62, 25, 85, 30,
    55, 12, 75, 42, 68,
    20, 90, 35, 48, 110,
    15, 52, 28, 72, 40
]

serie_estoque = pd.Series(estoque)
print(serie_estoque)

print('\nindices especifico 8ª produto: ')
print(serie_estoque[9])

print('\nareas especificas 20 a 30: ')
print(serie_estoque[20:30])

print('\nquantidades de produtos nas posições 3,7 e 15: ')
print(serie_estoque[[4, 8, 16]])

print('\nAcrescente 10 unidades ao estoque: ')
print(serie_estoque + 10)

print('\nCalcule uma redução de 5 unidades em cada posição: ')
print(serie_estoque - 5)

print('\n estoque superior a 50 unidades: ')
print(serie_estoque[serie_estoque > 50])

print('\nIdentifique os produtos que possuem exatamente 30: ')
print(serie_estoque[serie_estoque == 30])