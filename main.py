import os
from classes.base import arquivo_mais_recente, ler_arquivo
import pandas as pd


# Usar o diretório do script como referência
dir_script = os.path.dirname(os.path.abspath(__file__)) #local onde o script está sendo executado
pasta_extrato = os.path.join(dir_script, 'extratos')#local onde estão os extratos
pasta_espelho = os.path.join(dir_script, 'espelhos')#local onde estão os espelhos

# Encontrar os arquivos mais recentes 
caminho_estrato = arquivo_mais_recente(pasta_extrato)
caminho_espelho = arquivo_mais_recente(pasta_espelho)

#verificar se os arquivos foram encontrados e caso nao tenham sido encontrados, exibir mensagens de erro e encerrar o programa
if caminho_estrato is None or caminho_espelho is None:
    if caminho_estrato is None:
        print("\n❌ Nenhum arquivo de extrato encontrado.")
    if caminho_espelho is None:
        print("\n❌ Nenhum arquivo de espelho encontrado.")
    print("\n⚠️  Os dois arquivos (extrato e espelho) são necessários para continuar. Verifique as pastas e tente novamente. \n")
    exit(1)

# Ler os arquivos usando a função ler_arquivo
df_extrato = ler_arquivo(caminho_estrato)
df_espelho = ler_arquivo(caminho_espelho)


"""print("_" * 130)
print("\n Extrato:")
print(df_extrato.dtypes)
print("_" * 130)
print("\n Espelho:")
print(df_espelho.dtypes) 
print("_" * 130)
print("\n✅ Arquivos carregados com sucesso!\n")"""


extrato = df_extrato.iloc[:, [0, 1, 4, 5, 7 ]]
extrato = extrato.rename(columns={
    'DATA INICIAL': 'Data Inicial', 
    'DATA FINAL': 'Data Final',
    'PRODUTO': 'Produto',
    'PREÇO MÉDIO REVENDA': 'Preço Médio Revenda',
    'NÚMERO DE POSTOS PESQUISADOS': 'QTD de Postos'
})
extrato['Data Inicial'] = pd.to_datetime(extrato['Data Inicial'])
#extrato['Data Inicial'] = extrato['Data Inicial'].dt.strftime('%d/%m/%Y') # Se quiser manter o formato de data como string, descomente esta linha e comente a linha acima
extrato['Data Final'] = pd.to_datetime(extrato['Data Final'])
extrato['Produto'] = extrato['Produto'].astype('string')
extrato['dias'] = (extrato['Data Final'] - extrato['Data Inicial']).dt.days

print(extrato.dtypes)
print(extrato)
