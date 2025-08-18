# Plataforma de Monitoramento Climático e Saúde Pública Global

## Visão Geral do Projeto

Este projeto visa desenvolver uma plataforma automatizada de inteligência climática para processar dados globais de mudanças climáticas e saúde pública. O objetivo é fornecer insights acionáveis e alertas precoces para organizações governamentais, ONGs e instituições de pesquisa, auxiliando na tomada de decisões baseadas em evidências para combater os impactos das mudanças climáticas.

## Arquitetura Técnica

A plataforma é construída com uma arquitetura robusta e escalável, utilizando as seguintes tecnologias:

- **Database:** PostgreSQL (local com Docker)
- **Linguagem:** Python 3.9+
- **Transformação de Dados:** DBT Core
- **Orquestração:** Apache Airflow
- **Visualização:** Streamlit + Plotly
- **Qualidade de Dados:** Great Expectations
- **Containerização:** Docker Compose

## Estrutura de Diretórios

```
plataforma_clima_saude/
├── dags/                     # DAGs do Apache Airflow para orquestração de pipelines
├── dbt_project/              # Modelos e configurações do DBT para transformação de dados
│   ├── models/               # Modelos SQL do DBT (raw, silver, gold, marts)
│   └── profiles.yml          # Configurações de conexão do DBT
├── docker/                   # Dockerfiles e configurações para os serviços
│   ├── airflow/              # Dockerfile e requisitos para o Airflow
│   └── streamlit_app/        # Dockerfile e requisitos para o Streamlit
├── sql/                      # Scripts SQL para inicialização do PostgreSQL
├── src/                      # Código fonte da aplicação
│   ├── extractors/           # Módulos para extração de dados (CSV, PostgreSQL, API)
│   ├── validators/           # Configurações e expectativas do Great Expectations
│   └── utils/                # Funções utilitárias (logging, idempotência)
├── streamlit_app/            # Aplicação Streamlit para o dashboard interativo
├── tests/                    # Testes unitários e de integração
├── docker-compose.yml        # Definição dos serviços Docker para o ambiente de desenvolvimento
├── README.md                 # Este arquivo
└── todo.md                   # Lista de tarefas do projeto
```

## Como Iniciar (Quickstart)

Para configurar e executar o projeto localmente, siga os passos abaixo:

### Pré-requisitos

Certifique-se de ter o Docker e o Docker Compose instalados em sua máquina.

- [Docker Installation Guide](https://docs.docker.com/get-docker/)
- [Docker Compose Installation Guide](https://docs.docker.com/compose/install/)

### 1. Clonar o Repositório

```bash
git clone https://github.com/knotheadmetal/analise-rfm-python-sql.git
cd analise-rfm-python-sql
```

### 2. Construir e Iniciar os Serviços Docker

Navegue até o diretório raiz do projeto (`plataforma_clima_saude`) e execute o seguinte comando para construir as imagens Docker e iniciar os contêineres:

```bash
docker-compose up --build -d
```

Este comando irá:
- Construir as imagens Docker para Airflow e Streamlit.
- Iniciar os serviços PostgreSQL, Airflow Webserver e Streamlit.
- Executar o script `sql/init.sql` para criar as tabelas iniciais no PostgreSQL.

### 3. Acessar as Interfaces

Após os serviços estarem em execução, você pode acessá-los através das seguintes URLs:

- **Apache Airflow UI:** [http://localhost:8080](http://localhost:8080)
  - **Usuário:** `admin`
  - **Senha:** `admin`
- **Streamlit Dashboard:** [http://localhost:8501](http://localhost:8501)

### 4. Executar os Pipelines do Airflow

No Airflow UI, você pode ativar e disparar as DAGs (`daily_climate_pipeline` e `weekly_maintenance_pipeline`) para iniciar o processamento e a transformação dos dados.

### 5. Visualizar o Dashboard

Após a execução dos pipelines do Airflow e a transformação dos dados pelo DBT, o dashboard do Streamlit em [http://localhost:8501](http://localhost:8501) será populado com os dados processados, fornecendo insights sobre o clima e a saúde pública.

## Desenvolvimento e Contribuição

### Ambiente de Desenvolvimento

Para desenvolvimento, você pode entrar nos contêineres em execução:

- **Airflow Worker:**
  ```bash
docker-compose exec airflow-webserver bash
  ```
- **Streamlit App:**
  ```bash
docker-compose exec streamlit bash
  ```

### Executando Comandos DBT

Para executar comandos DBT, você pode usar o contêiner do Airflow:

```bash
docker-compose exec airflow-webserver bash -c "cd /opt/airflow/dbt_project && dbt debug --profiles-dir ."
```

Para rodar os modelos DBT:

```bash
docker-compose exec airflow-webserver bash -c "cd /opt/airflow/dbt_project && dbt run --profiles-dir ."
```

### Adicionando Novas Fontes de Dados

Para adicionar novas fontes de dados, você pode estender os extratores em `src/extractors/` e atualizar as DAGs do Airflow para incluir as novas etapas de ingestão.

### Testes

Os testes de qualidade de dados são configurados com Great Expectations em `src/validators/`. Para executar os testes, você pode integrar as chamadas de validação nas DAGs do Airflow ou executá-las manualmente.

## Monitoramento e Qualidade de Dados

- **Logs:** Os logs dos serviços Docker podem ser visualizados com `docker-compose logs -f <service_name>`.
- **Great Expectations:** As validações de dados garantem a qualidade dos dados em cada etapa do pipeline.
- **Airflow UI:** Monitore o status e o desempenho das DAGs através da interface do Airflow.

## Próximos Passos e Melhorias Futuras

- Integração com APIs de dados climáticos e de saúde em tempo real.
- Implementação de modelos de Machine Learning para alertas preditivos.
- Expansão do dashboard com mais visualizações e funcionalidades interativas.
- Otimização de performance para grandes volumes de dados.
- Implementação de autenticação e autorização para o dashboard.

## Licença

Este projeto está licenciado sob a [MIT License](LICENSE). (A ser criada)

## Contato

Para dúvidas ou sugestões, entre em contato com [Seu Nome/Organização].


