# Guia do Usuário: Dashboard de Monitoramento Climático e Saúde Pública

Este guia fornece instruções sobre como utilizar o dashboard interativo da Plataforma de Monitoramento Climático e Saúde Pública Global, desenvolvido com Streamlit.

## Acessando o Dashboard

Para acessar o dashboard, certifique-se de que todos os serviços Docker estejam em execução (conforme as instruções no `README.md`). Em seguida, abra seu navegador e navegue para:

[http://localhost:8501](http://localhost:8501)

## Navegação no Dashboard

O dashboard é dividido em várias seções, acessíveis através do menu de navegação na barra lateral esquerda. As seções disponíveis são:

- **Painel de Emergência Climática**
- **Correlações Clima-Saúde**
- **Impacto Socioeconômico**
- **Monitoramento de Emissões**

### 1. Painel de Emergência Climática

Esta seção oferece uma visão geral dos dados climáticos críticos. Você encontrará:

- **Temperatura Média por País:** Um gráfico de barras mostrando a temperatura média em diferentes países.
- **Emissões de CO2 por País:** Um gráfico de pizza que ilustra a proporção de emissões de CO2 por país.
- **Projeções de Risco (Próximas 72h):** Uma área dedicada a informações sobre projeções de risco de eventos climáticos extremos. (Atualmente, esta seção é um placeholder e pode ser expandida com dados reais no futuro).

### 2. Correlações Clima-Saúde

Esta seção explora a relação entre o clima e os indicadores de saúde pública. Os gráficos incluem:

- **Doenças Respiratórias vs. Temperatura:** Um gráfico de dispersão que mostra a correlação entre a temperatura e o número de casos de doenças respiratórias por região.
- **Mortalidade por Calor por Região:** Um gráfico de barras que exibe os casos de mortalidade relacionados ao calor em diferentes regiões.
- **Tendências de Mortalidade Relacionada ao Clima:** Uma área para gráficos e análises de tendências de mortalidade. (Atualmente, esta seção é um placeholder).

### 3. Impacto Socioeconômico

Esta seção analisa os custos e impactos socioeconômicos das mudanças climáticas:

- **Custos Econômicos de Eventos Climáticos:** Um gráfico de barras que estima os custos econômicos de eventos climáticos por país.
- **Índice de Segurança Alimentar por Região:** Um gráfico de barras que compara o índice de segurança alimentar entre diferentes países.
- **ROI de Investimentos em Adaptação Climática:** Uma área para análises de Retorno sobre Investimento em adaptação climática. (Atualmente, esta seção é um placeholder).

### 4. Monitoramento de Emissões

Esta seção foca no acompanhamento das emissões de gases de efeito estufa:

- **Emissões de CO2 ao Longo do Tempo:** Um gráfico de linha que mostra a evolução das emissões de CO2 por país ao longo dos anos.
- **Progresso em Relação às Metas do Acordo de Paris:** Uma área para gráficos e indicadores de progresso em relação às metas do Acordo de Paris. (Atualmente, esta seção é um placeholder).

## Interagindo com os Gráficos

Os gráficos são interativos, permitindo que você:

- **Passe o mouse:** Para ver detalhes específicos dos pontos de dados.
- **Zoom:** Arraste o mouse sobre uma área do gráfico para ampliar.
- **Pan:** Clique e arraste para mover a visualização.
- **Resetar Zoom:** Clique duas vezes no gráfico para retornar à visualização original.
- **Download:** Utilize os ícones no canto superior direito de cada gráfico para baixar a imagem ou os dados.

## Solução de Problemas Comuns

- **Dashboard não carrega:** Verifique se o contêiner `streamlit` está em execução (`docker-compose ps`). Se não estiver, tente reiniciá-lo (`docker-compose restart streamlit`).
- **Dados desatualizados:** Verifique se as DAGs do Airflow foram executadas com sucesso. Você pode dispará-las manualmente na interface do Airflow.

Para problemas mais complexos, consulte o `Runbook Operacional` ou o `README.md` técnico.


