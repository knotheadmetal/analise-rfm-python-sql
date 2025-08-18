# Tarefas do Projeto: Plataforma de Monitoramento Climático e Saúde Pública Global

## Fase 1: Configuração Inicial do Projeto e Estrutura de Diretórios
- [x] Criar a estrutura de diretórios do projeto.
- [x] Criar o arquivo `docker-compose.yml` com os serviços iniciais (PostgreSQL, Airflow, Streamlit).
- [x] Criar Dockerfiles básicos para Airflow e Streamlit.

## Fase 2: Desenvolvimento da Camada de Ingestão de Dados e Configuração do PostgreSQL
- [x] Configurar o PostgreSQL no `docker-compose.yml`.
- [x] Criar scripts SQL para inicialização do banco de dados (migrations, índices).
- [x] Desenvolver conectores de dados em `src/extractors/` para CSV/Excel, PostgreSQL e simulação de APIs (FastAPI).
- [x] Implementar pattern de idempotência e tratamento de falhas.
- [x] Configurar logging estruturado.

## Fase 3: Desenvolvimento da Camada de Transformação de Dados (DBT)
- [x] Configurar o projeto DBT (`dbt_project/`).
- [x] Criar modelos DBT para `raw/`, `silver/`, `gold/` e `marts/`.
- [x] Implementar testes de qualidade, documentação automática, lineage tracking e modelos incrementais.

## Fase 4: Desenvolvimento da Orquestração com Apache Airflow
- [x] Criar DAG principal diária em `dags/`.
- [x] Criar DAG secundária semanal em `dags/`.
- [x] Configurar as tarefas de ingestão, transformação, validação e notificação.

## Fase 5: Desenvolvimento do Dashboard Interativo com Streamlit
- [x] Criar o aplicativo Streamlit em `streamlit_app/`.
- [x] Desenvolver as páginas do dashboard: Painel de Emergência Climática, Correlações Clima-Saúde, Impacto Socioeconômico, Monitoramento de Emissões.
- [x] Integrar com Plotly para visualizações interativas.

## Fase 6: Implementação de Qualidade de Dados e Monitoramento
- [x] Configurar Great Expectations para validação de dados.
- [x] Implementar monitoramento de performance e disponibilidade.
- [x] Configurar logs locais e relatórios por e-mail.

## Fase 7: Configuração e Upload para o Repositório GitHub
- [ ] Inicializar um repositório Git local.
- [ ] Adicionar o código ao repositório.
- [ ] Criar um repositório remoto no GitHub.
- [ ] Fazer o primeiro commit e push para o GitHub.

## Fase 8: Geração da Documentação do Projeto
- [ ] Criar `README.md` técnico com quickstart.
- [ ] Desenvolver guia do usuário para o dashboard.
- [ ] Criar runbook operacional para troubleshooting.
- [ ] Gerar diagramas de arquitetura da solução.

## Fase 9: Entrega dos Resultados e Instruções ao Usuário
- [ ] Fornecer o link do repositório GitHub.
- [ ] Apresentar as instruções para clonar, configurar e executar o projeto.
- [ ] Oferecer suporte para dúvidas e próximos passos.

