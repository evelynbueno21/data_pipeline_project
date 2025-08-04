from sqlalchemy import create_engine
import pandas as pd

def load_data(df, db_uri, table_name):

    if df is None or df.empty:
        print("Nenhum dado para carregar")
        return
    
    try:
        engine = create_engine(db_uri)

        df.to_sql(table_name, engine, if_exists='replace', index=False)
        print(f"Dados carregados com sucesso na tablea '{table_name}'.")
    
    except Exception as e:
        print(f"Ocorreu um erro ao carregar os dados: {e}")