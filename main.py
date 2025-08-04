from src.extract import extract_data
from src.transform import transform_data
from src.load import load_data

FILE_PATH = r'C:\Users\evelyn.bueno\data_pipeline_project\data\raw_data.csv'
DB_URI = 'sqlite:///data/processed_data.db'
TABLE_NAME = 'cleaned_users'

def main():
    print("Iniciando pipeline de limpeza de dados...")


    raw_df = extract_data(FILE_PATH)
    if raw_df is None:
        return
    
    print("\nDados originais:")
    print(raw_df)

    cleaned_df = transform_data(raw_df)
    if cleaned_df is None:
        return
    
    print("\nDados transformados:")
    print(cleaned_df)

    load_data(cleaned_df, DB_URI, TABLE_NAME)

    print('\nPipeline finalizado com sucesso')

if __name__ == '__main__':
    main()