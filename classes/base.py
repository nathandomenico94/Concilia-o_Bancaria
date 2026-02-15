import os
import pandas as pd


def arquivo_mais_recente(pasta, extensoes=(".csv", ".xls", ".xlsx")):
    """
    Retorna o caminho do arquivo mais recente de uma pasta.
    Se não encontrar arquivos, retorna None.
    """
    try:
        arquivos = [
            os.path.join(pasta, f)
            for f in os.listdir(pasta)
            if f.endswith(extensoes)
        ]

        if not arquivos:
            return None

        return max(arquivos, key=os.path.getmtime)
    except FileNotFoundError:
        return None
    

def ler_arquivo(caminho):
    """
    Lê um arquivo CSV ou Excel e retorna um DataFrame.
    """
    if caminho is None:
        raise ValueError("Caminho do arquivo é None")

    extensao = os.path.splitext(caminho)[1].lower()

    if extensao == ".csv":
        return pd.read_csv(caminho, sep=';')

    elif extensao in (".xls", ".xlsx"):
        return pd.read_excel(caminho)

    else:
        raise ValueError(f"Formato de arquivo não suportado: {extensao}")