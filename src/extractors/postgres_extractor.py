import pandas as pd
from sqlalchemy import create_engine

def extract_from_postgres(db_url, table_name):
    try:
        engine = create_engine(db_url)
        df = pd.read_sql_table(table_name, engine)
        print(f"Dados da tabela {table_name} do PostgreSQL extraídos com sucesso.")
        return df
    except Exception as e:
        print(f"Erro ao extrair dados do PostgreSQL da tabela {table_name}: {e}")
        return None


