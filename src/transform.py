import pandas as pd 

def transform_data(df):
    
    if df is None:
        return None
    
    df['email'] = df['email'].apply(lambda x: x if '@' in str(x) else None)

    df['city'] = df['city'].fillna('Unknown')

    df['age'] = pd.to_numeric(df['age'], errors='coerce')
    df['age'] = df['age'].fillna(-1)

    df = df.dropna(subset=['email'])


    print("Dados transformados com sucesso")
    return df 

