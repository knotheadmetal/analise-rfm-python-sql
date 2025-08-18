import hashlib
import json
import logging
from datetime import datetime

# Configuração básica de logging
logging.basicConfig(level=logging.INFO, format=
    '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

def generate_hash(data):
    """Gera um hash SHA256 para os dados fornecidos."""
    if isinstance(data, pd.DataFrame):
        data_str = data.to_json(orient='records', date_format='iso')
    else:
        data_str = json.dumps(data, sort_keys=True, default=str)
    return hashlib.sha256(data_str.encode('utf-8')).hexdigest()

def log_message(level, message, **kwargs):
    """Registra uma mensagem com metadados estruturados."""
    log_entry = {
        "timestamp": datetime.now().isoformat(),
        "level": level,
        "message": message,
        **kwargs
    }
    if level == "INFO":
        logging.info(json.dumps(log_entry))
    elif level == "WARNING":
        logging.warning(json.dumps(log_entry))
    elif level == "ERROR":
        logging.error(json.dumps(log_entry))
    elif level == "DEBUG":
        logging.debug(json.dumps(log_entry))

def handle_failure(task_name, error_message):
    """Trata falhas e registra o erro."""
    log_message("ERROR", f"Falha na tarefa {task_name}", error=error_message)
    # Aqui poderia haver lógica para retries, alertas, etc.

# Exemplo de uso (apenas para demonstração, remover em produção)
if __name__ == "__main__":
    import pandas as pd
    data = {"col1": [1, 2], "col2": ["a", "b"]}
    df = pd.DataFrame(data)
    print(f"Hash do DataFrame: {generate_hash(df)}")
    log_message("INFO", "Dados processados", count=100, source="csv")
    handle_failure("ingestao_csv", "Arquivo não encontrado")


