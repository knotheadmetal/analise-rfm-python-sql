# Runbook Operacional: Plataforma de Monitoramento Climático e Saúde Pública Global

Este runbook fornece diretrizes e procedimentos para a operação, monitoramento e solução de problemas da Plataforma de Monitoramento Climático e Saúde Pública Global.

## 1. Visão Geral do Sistema

A plataforma é composta pelos seguintes serviços principais, orquestrados via Docker Compose:

- **`postgres`**: Banco de dados PostgreSQL para armazenamento de dados brutos e transformados.
- **`airflow-webserver`**: Interface de usuário do Apache Airflow e agendador para orquestração de pipelines.
- **`streamlit`**: Aplicação Streamlit que serve o dashboard interativo.

## 2. Monitoramento de Serviços

### 2.1. Status dos Contêineres Docker

Para verificar o status de todos os serviços Docker:

```bash
docker-compose ps
```

**Saída Esperada:** Todos os serviços devem estar com o status `Up`.

**Ação em Caso de Falha:** Se um serviço estiver `Exited` ou `unhealthy`, tente reiniciá-lo:

```bash
docker-compose restart <service_name>
```

Exemplo: `docker-compose restart airflow-webserver`

### 2.2. Logs dos Serviços

Para visualizar os logs de um serviço específico em tempo real:

```bash
docker-compose logs -f <service_name>
```

Exemplo: `docker-compose logs -f postgres`

Para visualizar os logs de todos os serviços:

```bash
docker-compose logs
```

### 2.3. Monitoramento do Airflow

- **Acessar UI:** [http://localhost:8080](http://localhost:8080)
- **Verificar DAGs:** Certifique-se de que as DAGs (`daily_climate_pipeline`, `weekly_maintenance_pipeline`) estão ativadas e sem erros de parsing.
- **Histórico de Execuções:** Monitore o status das execuções das tarefas. Tarefas com falha serão marcadas em vermelho.

## 3. Solução de Problemas Comuns

### 3.1. Dashboard do Streamlit Não Carrega ou Mostra Erros

**Sintoma:** Ao acessar [http://localhost:8501](http://localhost:8501), a página está em branco, mostra um erro ou os dados não são exibidos.

**Causas Potenciais:**
- Serviço `streamlit` não está em execução.
- Erros no código Python do Streamlit.
- Problemas de conexão com o PostgreSQL.
- Dados não foram processados pelo Airflow/DBT.

**Passos para Solução:**
1. **Verificar status do serviço `streamlit`:**
   ```bash
docker-compose ps streamlit
   ```
   Se não estiver `Up`, reinicie-o: `docker-compose restart streamlit`.
2. **Verificar logs do `streamlit`:**
   ```bash
docker-compose logs -f streamlit
   ```
   Procure por mensagens de erro no código Python.
3. **Verificar conexão com PostgreSQL:**
   - Acesse o contêiner do Streamlit: `docker-compose exec streamlit bash`
   - Tente conectar ao PostgreSQL a partir de dentro do contêiner (ex: `psql -h postgres -U climate_user -d climate_data`).
4. **Verificar dados no PostgreSQL:**
   - Acesse o contêiner do PostgreSQL: `docker-compose exec postgres psql -U climate_user -d climate_data`
   - Verifique se as tabelas `raw_climate_data`, `raw_health_data`, etc., contêm dados.
   - Verifique se os modelos DBT (`silver_climate_data`, `gold_daily_climate_summary`, `mart_climate_health_impact`) foram criados e populados.

### 3.2. DAGs do Airflow Falhando

**Sintoma:** Tarefas no Airflow UI são marcadas como `failed`.

**Causas Potenciais:**
- Erros no código Python das DAGs ou scripts chamados.
- Falha na conexão com o PostgreSQL.
- Erros na execução dos comandos DBT.
- Permissões de arquivo.

**Passos para Solução:**
1. **Verificar logs da tarefa falha:** No Airflow UI, clique na tarefa falha e visualize os logs para identificar a causa raiz do erro.
2. **Verificar logs do serviço `airflow-webserver`:**
   ```bash
docker-compose logs -f airflow-webserver
   ```
3. **Testar componentes individualmente:**
   - **Extração:** Execute os scripts de extração manualmente dentro do contêiner do Airflow para depurar (`docker-compose exec airflow-webserver bash`).
   - **DBT:** Execute os comandos DBT manualmente dentro do contêiner do Airflow (`dbt run`, `dbt test`).

### 3.3. Problemas de Conexão com o PostgreSQL

**Sintoma:** Serviços não conseguem conectar ao `postgres`.

**Causas Potenciais:**
- Serviço `postgres` não está em execução.
- Credenciais de banco de dados incorretas.
- Problemas de rede entre os contêineres.

**Passos para Solução:**
1. **Verificar status do serviço `postgres`:** `docker-compose ps postgres`.
2. **Verificar logs do `postgres`:** `docker-compose logs -f postgres`.
3. **Verificar variáveis de ambiente:** Confirme se as variáveis de ambiente `POSTGRES_DB`, `POSTGRES_USER`, `POSTGRES_PASSWORD` no `docker-compose.yml` e as strings de conexão nos serviços `airflow-webserver` e `streamlit` estão corretas e consistentes.

## 4. Manutenção e Limpeza

### 4.1. Parar e Remover Serviços

Para parar todos os serviços e remover os contêineres, redes e volumes anônimos:

```bash
docker-compose down
```

Para remover também os volumes de dados (o que apagará todos os dados do PostgreSQL):

```bash
docker-compose down -v
```

### 4.2. Limpeza de Imagens Docker

Para remover imagens Docker não utilizadas:

```bash
docker image prune
```

## 5. Backup e Restauração (Básico)

Os dados do PostgreSQL são persistidos no volume `./postgres_data` no diretório raiz do projeto. Para backup, basta copiar este diretório.

Para restaurar, substitua o conteúdo de `./postgres_data` pelo backup e inicie o serviço `postgres`.

## 6. Escalabilidade e Performance

Para ambientes de produção, considere:

- **Escalabilidade do Airflow:** Utilizar um executor distribuído (ex: CeleryExecutor).
- **Otimização do PostgreSQL:** Ajustar configurações de memória, cache e índices.
- **Recursos do Servidor:** Aumentar CPU e RAM para os contêineres conforme a demanda.
- **Monitoramento Avançado:** Implementar ferramentas de monitoramento de infraestrutura (Prometheus, Grafana).

Este runbook será atualizado conforme a evolução da plataforma e a identificação de novos cenários operacionais.


