import pandas as pd

def extract_data(file_path):
    try:
        df = pd.read_csv(file_path)
        print(f"Dados extraídos de {file_path} com sucesso.")
        return df
    except FileNotFoundError:
        print(f"Erro: O arquivo {file_path} não foi encontrado.")
        return None
    except Exception as e:
        print(f"Ocorreu um erro ao extrair os dados: {e}")
        return None
    