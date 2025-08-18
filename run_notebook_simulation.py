
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
import datetime as dt


df = pd.read_excel("Online Retail.xlsx")
print("Dataset carregado.")

print("\nPrimeiras 5 linhas do dataset:")
print(df.head())

print("\nInformações do dataset:")
df.info()

print("\nEstatísticas descritivas:")
print(df.describe())

# 3. Limpeza e Pré-processamento dos Dados
print("\nIniciando limpeza e pré-processamento dos dados...")
df_cleaned = df.dropna(subset=['CustomerID'])
print(f"Linhas após remover CustomerID nulo: {len(df_cleaned)}")

df_cleaned = df_cleaned[~df_cleaned['InvoiceNo'].astype(str).str.startswith('C')]
print(f"Linhas após remover transações canceladas: {len(df_cleaned)}")

df_cleaned = df_cleaned[(df_cleaned['Quantity'] > 0) & (df_cleaned['UnitPrice'] > 0)]
print(f"Linhas após remover Quantity/UnitPrice inválidos: {len(df_cleaned)}")

df_cleaned['TotalPrice'] = df_cleaned['Quantity'] * df_cleaned['UnitPrice']
print("\nDataFrame após limpeza e cálculo de TotalPrice:")
print(df_cleaned.head())

# 4. Cálculo das Métricas RFM
print("\nCalculando métricas RFM...")
df_cleaned['InvoiceDate'] = pd.to_datetime(df_cleaned['InvoiceDate'])
snapshot_date = df_cleaned['InvoiceDate'].max() + dt.timedelta(days=1)
print(f"Data de referência para cálculo da Recência: {snapshot_date}")

rfm = df_cleaned.groupby('CustomerID').agg(
    Recency=('InvoiceDate', lambda date: (snapshot_date - date.max()).days),
    Frequency=('InvoiceNo', 'nunique'),
    Monetary=('TotalPrice', 'sum')
).reset_index()

print("\nDataFrame RFM:")
print(rfm.head())
print("\nEstatísticas descritivas do RFM:")
print(rfm.describe())

print("\nClassificando RFM Score e criando segmentos...")
rfm["R_Score"] = pd.qcut(rfm["Recency"].rank(method="first"), 5, labels=[5, 4, 3, 2, 1])
rfm["F_Score"] = pd.qcut(rfm["Frequency"].rank(method="first"), 5, labels=[1, 2, 3, 4, 5])
rfm["M_Score"] = pd.qcut(rfm["Monetary"].rank(method="first"), 5, labels=[1, 2, 3, 4, 5])

rfm["RFM_Score"] = rfm["R_Score"].astype(str) + rfm["F_Score"].astype(str) + rfm["M_Score"].astype(str)

print("\nDataFrame RFM com Scores:")
print(rfm.head())

def rfm_segment(df):
    if df["RFM_Score"] == "555":
        return "Clientes Campeões"
    elif df["R_Score"] == 5 and df["F_Score"] == 5:
        return "Clientes Leais"
    elif df["R_Score"] == 5 and df["M_Score"] == 5:
        return "Novos Clientes de Alto Valor"
    elif df["R_Score"] == 1 and df["F_Score"] == 1:
        return "Clientes Perdidos"
    else:
        return "Outros"

rfm["Segment"] = rfm.apply(rfm_segment, axis=1)

print(rfm["Segment"].value_counts())

print("\nMédias RFM por segmento:")
print(rfm.groupby("Segment").agg({
    "Recency": "mean",
    "Frequency": "mean",
    "Monetary": "mean",
    "CustomerID": "count"
}).round(1))

# 6. Segmentação de Clientes Usando KMeans
print("\nIniciando segmentação com KMeans...")
rfm_scaled = rfm[["Recency", "Frequency", "Monetary"]]

scaler = StandardScaler()
rfm_scaled = scaler.fit_transform(rfm_scaled)

rfm_scaled = pd.DataFrame(rfm_scaled, columns=["Recency", "Frequency", "Monetary"])
print("\nDataFrame RFM escalado:")
print(rfm_scaled.head())

sse = {}
for k in range(1, 11):
    kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
    kmeans.fit(rfm_scaled)
    sse[k] = kmeans.inertia_

plt.figure(figsize=(10, 6))
plt.plot(list(sse.keys()), list(sse.values()), marker="o")
plt.xlabel("Número de Clusters (k)")
plt.ylabel("SSE (Soma dos Quadrados dos Erros)")
plt.title("Método do Cotovelo para KMeans")
plt.grid(True)
plt.savefig("elbow_method.png") # Salvar o gráfico
plt.close() # Fechar a figura para liberar memória
print("Gráfico do método do cotovelo salvo como elbow_method.png")

n_clusters = 4
kmeans = KMeans(n_clusters=n_clusters, random_state=42, n_init=10)
rfm["Cluster"] = kmeans.fit_predict(rfm_scaled)

print(f"\nSegmentação com KMeans (k={n_clusters}):")
print(rfm.head())

print("\nMédias RFM por Cluster (KMeans):")
print(rfm.groupby("Cluster").agg({
    "Recency": "mean",
    "Frequency": "mean",
    "Monetary": "mean",
    "CustomerID": "count"
}).round(1))

# 7. Visualização dos Clusters e Interpretação dos Resultados
print("\nGerando visualizações dos clusters...")
cluster_avg = rfm.groupby("Cluster").agg({
    "Recency": "mean",
    "Frequency": "mean",
    "Monetary": "mean"
}).round(1)


cluster_avg.plot(kind='bar', figsize=(10, 6))
plt.title('Médias RFM por Cluster')
plt.xlabel('Cluster')
plt.ylabel('Valor Médio')
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("rfm_cluster_comparison.png")
plt.close()
print("Gráfico de comparação de clusters salvo como rfm_cluster_comparison.png")




