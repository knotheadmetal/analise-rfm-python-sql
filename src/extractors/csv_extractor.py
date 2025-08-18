import pandas as pd

def extract_csv(file_path):
    try:
        df = pd.read_csv(file_path)
        print(f"Dados CSV de {file_path} extraídos com sucesso.")
        return df
    except Exception as e:
        print(f"Erro ao extrair CSV de {file_path}: {e}")
        return None


