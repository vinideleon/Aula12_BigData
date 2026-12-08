import pandas as pd

df_vendas = pd.read_excel('./aula01/vendas_eletronicos.xlsx')
print(df_vendas.head(10))


print('\nMaior Faturamento Total: ')
# print(df_vendas['Faturamento Total (R$)']) # Imprime somente a serie faturamento total
print(df_vendas['Faturamento Total (R$)'].max()) # Imprime o MAIOR valor


print('\nMENOR Faturamento Total: ')
print(df_vendas['Faturamento Total (R$)'].min()) # Imprime o MENOR valor

print('\nMedia Faturamento: ')
print(df_vendas['Faturamento Total (R$)'].mean())

print('\ntotal Faturamento: ')
print(df_vendas['Faturamento Total (R$)'].sum())
