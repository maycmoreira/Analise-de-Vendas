import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# Configuração da página
st.set_page_config(
    page_title="Dashboard de Vendas",
    page_icon="📊",
    layout="wide"
)

# Título
st.title("📊 Dashboard de Análise de Vendas")
st.markdown("---")

@st.cache_data
def carregar_dados():
    """Carrega e processa os dados"""
    df = pd.read_csv('data/vendas.csv')
    df['data'] = pd.to_datetime(df['data'])
    return df

# Carrega dados
df = carregar_dados()

# Sidebar com filtros
st.sidebar.title("Filtros")
vendedores = st.sidebar.multiselect(
    "Vendedores:",
    options=df['vendedor'].unique(),
    default=df['vendedor'].unique()
)

produtos = st.sidebar.multiselect(
    "Produtos:",
    options=df['produto'].unique(),
    default=df['produto'].unique()
)

regioes = st.sidebar.multiselect(
    "Regiões:",
    options=df['regiao'].unique(),
    default=df['regiao'].unique()
)

# Aplica filtros
df_filtrado = df[
    (df['vendedor'].isin(vendedores)) &
    (df['produto'].isin(produtos)) &
    (df['regiao'].isin(regioes))
]

# Métricas principais
col1, col2, col3, col4 = st.columns(4)

with col1:
    total_vendas = df_filtrado['valor_total'].sum()
    st.metric("Total de Vendas", f"R$ {total_vendas:,.2f}")

with col2:
    quantidade_total = df_filtrado['quantidade'].sum()
    st.metric("Quantidade Vendida", f"{quantidade_total} unidades")

with col3:
    ticket_medio = df_filtrado['valor_total'].mean()
    st.metric("Ticket Médio", f"R$ {ticket_medio:.2f}")

with col4:
    dias_analisados = df_filtrado['data'].nunique()
    st.metric("Dias Analisados", dias_analisados)

st.markdown("---")

# Gráficos
col1, col2 = st.columns(2)

with col1:
    # Vendas por produto
    vendas_produto = df_filtrado.groupby('produto')['valor_total'].sum().reset_index()
    fig_produto = px.bar(
        vendas_produto,
        x='produto',
        y='valor_total',
        title='Vendas por Produto',
        color='produto'
    )
    st.plotly_chart(fig_produto, use_container_width=True)

with col2:
    # Vendas por vendedor
    vendas_vendedor = df_filtrado.groupby('vendedor')['valor_total'].sum().reset_index()
    fig_vendedor = px.bar(
        vendas_vendedor,
        x='vendedor',
        y='valor_total',
        title='Vendas por Vendedor',
        color='vendedor'
    )
    st.plotly_chart(fig_vendedor, use_container_width=True)

col3, col4 = st.columns(2)

with col3:
    # Vendas por região
    vendas_regiao = df_filtrado.groupby('regiao')['valor_total'].sum().reset_index()
    fig_regiao = px.pie(
        vendas_regiao,
        values='valor_total',
        names='regiao',
        title='Distribuição por Região'
    )
    st.plotly_chart(fig_regiao, use_container_width=True)

with col4:
    # Evolução temporal
    evolucao = df_filtrado.groupby('data')['valor_total'].sum().reset_index()
    fig_evolucao = px.line(
        evolucao,
        x='data',
        y='valor_total',
        title='Evolução das Vendas',
        markers=True
    )
    st.plotly_chart(fig_evolucao, use_container_width=True)

# Tabela de dados
st.markdown("---")
st.subheader("📋 Dados Detalhados")
st.dataframe(df_filtrado, use_container_width=True)

# Download dos dados filtrados
csv = df_filtrado.to_csv(index=False)
st.download_button(
    label="📥 Baixar dados filtrados (CSV)",
    data=csv,
    file_name="vendas_filtradas.csv",
    mime="text/csv"
)