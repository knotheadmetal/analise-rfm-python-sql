import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(layout="wide")

st.title("Plataforma de Monitoramento Climático e Saúde Pública Global")

# Placeholder for data loading
# In a real scenario, this would connect to the PostgreSQL database
@st.cache_data
def load_data():
    # Simulate loading data from DBT marts
    climate_data = pd.DataFrame({
        "date": pd.to_datetime(["2023-01-01", "2023-01-02", "2023-01-03"]),
        "country": ["Brazil", "USA", "India"],
        "avg_temperature": [25.5, 10.3, 30.1],
        "co2_emissions": [400.1, 500.5, 600.2],
        "precipitation": [10.2, 5.1, 20.5]
    })
    health_data = pd.DataFrame({
        "date": pd.to_datetime(["2023-01-01", "2023-01-02", "2023-01-03"]),
        "region": ["Brazil", "USA", "India"],
        "respiratory_diseases": [100, 50, 120],
        "heat_mortality": [5, 2, 8],
        "air_quality": [50, 30, 70]
    })
    socioeconomic_data = pd.DataFrame({
        "country": ["Brazil", "USA", "India"],
        "economic_cost": [1000, 2000, 1500],
        "food_security_index": [0.7, 0.9, 0.6]
    })
    emissions_data = pd.DataFrame({
        "year": [2020, 2021, 2022],
        "country": ["Brazil", "USA", "India"],
        "co2_emissions": [10000, 12000, 15000]
    })
    return climate_data, health_data, socioeconomic_data, emissions_data

climate_data, health_data, socioeconomic_data, emissions_data = load_data()

# Sidebar for navigation
st.sidebar.title("Navegação")
page = st.sidebar.radio("Ir para", [
    "Painel de Emergência Climática",
    "Correlações Clima-Saúde",
    "Impacto Socioeconômico",
    "Monitoramento de Emissões"
])

if page == "Painel de Emergência Climática":
    st.header("Painel de Emergência Climática")
    st.write("Alertas críticos em tempo real e mapa global de temperaturas e eventos extremos.")

    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Temperatura Média por País")
        fig_temp = px.bar(climate_data, x="country", y="avg_temperature",
                          title="Temperatura Média por País",
                          labels={"avg_temperature": "Temperatura Média (°C)", "country": "País"})
        st.plotly_chart(fig_temp, use_container_width=True)

    with col2:
        st.subheader("Emissões de CO2 por País")
        fig_co2 = px.pie(climate_data, values="co2_emissions", names="country",
                         title="Emissões de CO2 por País",
                         labels={"co2_emissions": "Emissões de CO2"})
        st.plotly_chart(fig_co2, use_container_width=True)

    st.subheader("Projeções de Risco (Próximas 72h)")
    st.info("Informações sobre projeções de risco de eventos climáticos extremos seriam exibidas aqui.")

elif page == "Correlações Clima-Saúde":
    st.header("Correlações Clima-Saúde")
    st.write("Análise de surtos de doenças vs. temperatura e mapas de calor de vulnerabilidade populacional.")

    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Doenças Respiratórias vs. Temperatura")
        fig_health_temp = px.scatter(health_data, x="temperature", y="respiratory_diseases", color="region",
                                     title="Doenças Respiratórias vs. Temperatura",
                                     labels={
                                         "temperature": "Temperatura (°C)",
                                         "respiratory_diseases": "Casos de Doenças Respiratórias"
                                     })
        st.plotly_chart(fig_health_temp, use_container_width=True)

    with col2:
        st.subheader("Mortalidade por Calor por Região")
        fig_heat_mortality = px.bar(health_data, x="region", y="heat_mortality",
                                    title="Mortalidade por Calor por Região",
                                    labels={
                                        "heat_mortality": "Casos de Mortalidade por Calor",
                                        "region": "Região"
                                    })
        st.plotly_chart(fig_heat_mortality, use_container_width=True)

    st.subheader("Tendências de Mortalidade Relacionada ao Clima")
    st.info("Gráficos e análises de tendências de mortalidade seriam exibidos aqui.")

elif page == "Impacto Socioeconômico":
    st.header("Impacto Socioeconômico")
    st.write("Custos estimados de eventos climáticos e análise de segurança alimentar por região.")

    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Custos Econômicos de Eventos Climáticos")
        fig_economic_cost = px.bar(socioeconomic_data, x="country", y="economic_cost",
                                   title="Custos Econômicos de Eventos Climáticos",
                                   labels={
                                       "economic_cost": "Custo Estimado (US$ Milhões)",
                                       "country": "País"
                                   })
        st.plotly_chart(fig_economic_cost, use_container_width=True)

    with col2:
        st.subheader("Índice de Segurança Alimentar por Região")
        fig_food_security = px.bar(socioeconomic_data, x="country", y="food_security_index",
                                  title="Índice de Segurança Alimentar por Região",
                                  labels={
                                      "food_security_index": "Índice de Segurança Alimentar",
                                      "country": "País"
                                  })
        st.plotly_chart(fig_food_security, use_container_width=True)

    st.subheader("ROI de Investimentos em Adaptação Climática")
    st.info("Análises de Retorno sobre Investimento em adaptação climática seriam exibidas aqui.")

elif page == "Monitoramento de Emissões":
    st.header("Monitoramento de Emissões")
    st.write("Dashboard de CO2 por país/setor e progresso em relação às metas do Acordo de Paris.")

    st.subheader("Emissões de CO2 ao Longo do Tempo")
    fig_emissions_time = px.line(emissions_data, x="year", y="co2_emissions", color="country",
                                 title="Emissões de CO2 por País ao Longo do Tempo",
                                 labels={
                                     "co2_emissions": "Emissões de CO2 (toneladas)",
                                     "year": "Ano",
                                     "country": "País"
                                 })
    st.plotly_chart(fig_emissions_time, use_container_width=True)

    st.subheader("Progresso em Relação às Metas do Acordo de Paris")
    st.info("Gráficos e indicadores de progresso em relação às metas seriam exibidos aqui.")


