import streamlit as st
import pandas as pd
import plotly.express as px
import io

# --- 1. CONFIGURAÇÃO DA PÁGINA ---
st.set_page_config(page_title="Gabarito: Lab 2 - Turismo", layout="wide")

# --- 2. DADOS (Copiados do tourism_Data.csv) ---
csv_data = """Month,Region,Tourist_Visits,Revenue,Customer_Satisfaction
Jan,North,1200,48000,4.2
Feb,North,1100,44000,4.0
Mar,North,1500,60000,4.5
Apr,North,1400,56000,4.3
May,North,1700,68000,4.7
Jun,North,1600,64000,4.6
Jul,South,2000,80000,4.8
Aug,South,1900,76000,4.7
Sep,South,1800,72000,4.6
Oct,South,1700,68000,4.5
Nov,South,1600,64000,4.3
Dec,South,1500,60000,4.2
Jan,East,800,32000,3.8
Feb,East,850,34000,3.9
Mar,East,900,36000,4.0
Apr,East,950,38000,4.1
May,East,1000,40000,4.3
Jun,East,1100,44000,4.5
Jul,West,1800,72000,4.5
Aug,West,1750,70000,4.4
Sep,West,1700,68000,4.3
Oct,West,1650,66000,4.2
Nov,West,1600,64000,4.1
Dec,West,1550,62000,4.0
Jan,Central,1400,56000,4.1
Feb,Central,1300,52000,4.0
Mar,Central,1250,50000,3.9
Apr,Central,1200,48000,3.8
May,Central,1150,46000,3.7
Jun,Central,1100,44000,3.6"""

@st.cache_data
def load_data():
    df = pd.read_csv(io.StringIO(csv_data))
    # Ordenar meses corretamente (Power BI faz isso, no Pandas precisamos forçar)
    order = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
    df['Month'] = pd.Categorical(df['Month'], categories=order, ordered=True)
    df = df.sort_values('Month')
    return df

df = load_data()

# --- 3. SIDEBAR (Filtros) ---
st.sidebar.header("Filtros")
selected_region = st.sidebar.multiselect(
    "Selecione a Região:",
    options=df["Region"].unique(),
    default=df["Region"].unique()
)

df_filtered = df[df["Region"].isin(selected_region)]

# --- 4. CABEÇALHO E KPIs ---
st.title("📊 Análise de Tendências de Turismo")
st.markdown("Este dashboard reproduz a análise solicitada no **Lab 2 do Power BI**, focando em Visitas, Receita e Satisfação.")

# Cálculo de KPIs
total_visits = df_filtered["Tourist_Visits"].sum()
total_revenue = df_filtered["Revenue"].sum()
avg_satisfaction = df_filtered["Customer_Satisfaction"].mean()

col1, col2, col3 = st.columns(3)
col1.metric("Total de Visitas", f"{total_visits:,.0f}")
col2.metric("Receita Total (USD)", f"$ {total_revenue:,.0f}")
col3.metric("Satisfação Média (1-5)", f"{avg_satisfaction:.2f}")

st.markdown("---")

# --- 5. VISUALIZAÇÕES (O Coração do Lab) ---

# Objetivo 1: Tendências de Visitas (Linha do Tempo)
st.subheader("1. Tendência de Visitas por Mês")
fig_trend = px.line(
    df_filtered, 
    x="Month", 
    y="Tourist_Visits", 
    color="Region", 
    markers=True,
    title="Evolução do fluxo de turistas",
    labels={"Tourist_Visits": "Visitas", "Month": "Mês"}
)
st.plotly_chart(fig_trend, use_container_width=True)

# Objetivo 2: Identificar Causas (Satisfação vs Visitas)
# Aqui mostramos a correlação crítica: Quando a satisfação cai, as visitas caem?
st.subheader("2. Análise de Causa: Satisfação do Cliente")
st.caption("Observe a região **Central**: A queda nas visitas está correlacionada com a queda na satisfação?")

col_chart1, col_chart2 = st.columns(2)

with col_chart1:
    # Gráfico de Barras para Receita (Comparativo)
    fig_bar = px.bar(
        df_filtered, 
        x="Region", 
        y="Revenue", 
        color="Region", 
        title="Receita Total por Região",
        text_auto='.2s'
    )
    st.plotly_chart(fig_bar, use_container_width=True)

with col_chart2:
    # Heatmap ou Linha de Satisfação (Onde está o problema)
    fig_sat = px.line(
        df_filtered, 
        x="Month", 
        y="Customer_Satisfaction", 
        color="Region",
        title="Evolução da Satisfação do Cliente",
        markers=True
    )
    # Destaque visual para a região problemática (opcional, mas didático)
    fig_sat.update_traces(line=dict(width=3)) 
    st.plotly_chart(fig_sat, use_container_width=True)

# --- 6. STORYTELLING / RECOMENDAÇÕES ---
st.markdown("---")
st.subheader("3. Relatório Executivo e Recomendações")

with st.expander("Ver Insights Gerados Automaticamente", expanded=True):
    # Lógica simples para gerar "storytelling" baseado nos dados filtrados
    # Isso simula a parte de "escrever anotações" do lab
    
    if "Central" in selected_region:
        st.error("🚨 **Alerta Crítico - Região Central:** Detectamos uma tendência de queda contínua tanto no volume de visitas quanto na satisfação do cliente (de 4.1 para 3.6). **Recomendação:** Investigar urgentemente a qualidade dos serviços ou infraestrutura nesta região.")
    
    if "North" in selected_region:
        st.success("✅ **Destaque - Região Norte:** Apresenta crescimento consistente e alta satisfação, indicando que as estratégias atuais estão funcionando.")
        
    st.info("💡 **Insight Geral:** A Receita acompanha perfeitamente o volume de visitas. Para aumentar o faturamento, o foco deve ser recuperar o tráfego de turistas através da melhoria da experiência (satisfação).")
