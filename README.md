# Projeto de Análise RFM 

Este repositório contém um projeto didático de análise RFM (Recência, Frequência, Valor Monetário) para segmentação de clientes, ideal para iniciantes em análise de dados e como item de portfólio.

## O que é RFM?

RFM é uma técnica de marketing utilizada para segmentar clientes com base em seu comportamento de compra. Ela se baseia em três métricas:

*   **Recência (R):** Há quanto tempo o cliente fez sua última compra.
*   **Frequência (F):** Com que frequência o cliente compra.
*   **Valor Monetário (M):** Quanto dinheiro o cliente gastou.

Essas métricas ajudam a identificar os clientes mais valiosos e a adaptar estratégias de marketing para diferentes segmentos.

## Descrição do Dataset

O dataset utilizado neste projeto é o **Online Retail Dataset** da UCI Machine Learning Repository. Ele contém todas as transações de um varejista online não-físico baseado no Reino Unido, entre 01/12/2010 e 09/12/2011.

**Link para download do dataset:** [https://archive.ics.uci.edu/dataset/352/online+retail](https://archive.ics.uci.edu/dataset/352/online+retail)

As colunas relevantes para este projeto são:

*   `CustomerID`: Identificador único do cliente.
*   `InvoiceNo`: Número da fatura. Se começa com 'c', indica uma transação cancelada.
*   `InvoiceDate`: Data e hora da fatura.
*   `Quantity`: Quantidade de produtos.
*   `UnitPrice`: Preço unitário do produto.

## Como Rodar o Notebook

O projeto foi desenvolvido para ser executado no Google Colab, sem a necessidade de instalações locais. Siga os passos abaixo:

1.  **Acessar o Google Colab:** Abra o Google Colab em seu navegador.
2.  **Fazer upload do notebook:** No Colab, clique em `Arquivo > Fazer upload do notebook` e selecione o arquivo `notebook.ipynb` deste repositório.
3.  **Executar as células:** Execute as células do notebook sequencialmente. As instruções e explicações detalhadas estão presentes no próprio notebook.

## Etapas do Projeto (Resumo)

1.  **Carregamento e Exploração dos Dados:** Entendimento inicial da estrutura e conteúdo do dataset.
2.  **Limpeza dos Dados:** Tratamento de valores nulos, duplicados e transações canceladas.
3.  **Cálculo das Métricas RFM:** Derivação das métricas de Recência, Frequência e Valor Monetário.
4.  **Classificação de RFM Score e Segmentação:** Atribuição de scores RFM e criação de segmentos de clientes.
5.  **Segmentação de Clientes com KMeans:** Aplicação do algoritmo KMeans para agrupar clientes em clusters.
6.  **Visualização e Interpretação:** Criação de gráficos para visualizar os clusters e interpretação dos resultados com sugestões de ações.

## Resultados Obtidos

Após a execução do notebook, foram obtidos os seguintes resultados:

### Médias RFM por Segmento (RFM Score)

```
                              Recency  Frequency  Monetary  CustomerID
Segment                                                               
Clientes Campeões                 5.4       18.2   11221.7         348
Clientes Leais                    6.7        7.6    1487.9          91
Clientes Perdidos               278.1        1.0     544.6         366
Novos Clientes de Alto Valor      7.1        4.0    6802.6          48
Outros                           85.2        3.1    1246.8        3485
```

### Médias RFM por Cluster (KMeans)

```
         Recency  Frequency  Monetary  CustomerID
Cluster                                          
0           43.7        3.7    1359.0        3054
1          248.1        1.6     480.6        1067
2            7.4       82.5  127338.3          13
3           15.5       22.3   12709.1         204
```

Estes resultados mostram as características médias de Recência, Frequência e Valor Monetário para cada segmento (baseado no RFM Score) e para cada cluster (gerado pelo KMeans). É possível observar que os "Clientes Campeões" e o "Cluster 2" (que provavelmente representa os clientes de altíssimo valor) possuem as melhores métricas de RFM, enquanto os "Clientes Perdidos" e o "Cluster 1" apresentam as piores.

## Visualizações

Aqui estão as visualizações geradas durante a análise:

### Método do Cotovelo para KMeans

![Método do Cotovelo](elbow_method.png)

### Médias RFM por Cluster

![Médias RFM por Cluster](rfm_cluster_comparison.png)

## Requisitos (requirements.txt)

As bibliotecas Python utilizadas neste projeto estão listadas no arquivo `requirements.txt`. Você pode instalá-las usando pip:

```bash
pip install -r requirements.txt
```

