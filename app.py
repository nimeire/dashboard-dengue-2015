import streamlit as st
from pymongo import MongoClient
import pandas as pd
import matplotlib.pyplot as plt
from dotenv import load_dotenv
import os

load_dotenv()
uri = os.getenv("MONGO_URI") 

st.set_page_config(
    page_title="Dashboard Dengue",
    page_icon="🦟",
    layout="wide"
)

st.markdown("""
<style>
.main {
    background-color: #eaf3ff;
}

.titulo {
    text-align: center;
    background-color: #ffffff;
    padding: 15px;
    border-radius: 10px;
    font-size: 30px;
    font-weight: bold;
    color: #1f3b73;
    margin-bottom: 20px;
}

.card {
    background-color: white;
    padding: 18px;
    border-radius: 12px;
    text-align: center;
    box-shadow: 0px 2px 8px rgba(0,0,0,0.15);
}

.card h3 {
    color: #1f3b73;
    font-size: 18px;
}

.card p {
    font-size: 28px;
    font-weight: bold;
    color: #111;
}

.box {
    background-color: white;
    padding: 18px;
    border-radius: 12px;
    box-shadow: 0px 2px 8px rgba(0,0,0,0.15);
    margin-top: 20px;
}
</style>
""", unsafe_allow_html=True)

cliente = MongoClient(uri)
db = cliente["DengueBrasil"]
colecao = db["casos_dengue_2015"]
colecao_baixada = db["casos_baixada_santista_2015"]

dados = list(colecao.find())
df = pd.DataFrame(dados)
df = df.drop(columns=["_id"])

dados_baixada = list(colecao_baixada.find())
df_baixada = pd.DataFrame(dados_baixada)
df_baixada = df_baixada.drop(columns=["_id"])


st.markdown('<div class="titulo">🦟 DASHBOARD DE CASOS DE DENGUE - 2015</div>', unsafe_allow_html=True)


total_casos = df["casos"].sum()
total_registros = len(df)
maior_estado = df.loc[df["casos"].idxmax(), "estado"]
maior_casos = df["casos"].max()

c1, c2, c3 = st.columns(3)

with c1:
    st.markdown(f"""
    <div class="card">
        <h3>Total de Casos</h3>
        <p>{total_casos}</p>
    </div>
    """, unsafe_allow_html=True)

with c2:
    st.markdown(f"""
    <div class="card">
        <h3>Total de Registros</h3>
        <p>{total_registros}</p>
    </div>
    """, unsafe_allow_html=True)

with c3:
    st.markdown(f"""
    <div class="card">
        <h3>Maior Estado</h3>
        <p>{maior_estado} - {maior_casos}</p>
    </div>
    """, unsafe_allow_html=True)


regiao_soma = df.groupby("regiao")["casos"].sum()
estado_soma = df.groupby("estado")["casos"].sum()
media_regiao = df.groupby("regiao")["casos"].mean()

cores = ["#4361EE", "#3A0CA3", "#7209B7", "#F72585", "#4CC9F0"]

# parte de cima do grafico(região, estado)
col_graf1, col_graf2 = st.columns(2)

with col_graf1:
    st.markdown('<div class="box">', unsafe_allow_html=True)
    st.subheader("Casos por Região")

    fig1, ax1 = plt.subplots(figsize=(5,3))

    ax1.bar(regiao_soma.index, regiao_soma.values, color="#7209B7")
    ax1.set_title("Total de Casos por Região")
    ax1.set_xlabel("Região")
    ax1.set_ylabel("Casos")
    ax1.tick_params(axis="x", labelrotation=15)
    ax1.grid(axis="y", linestyle="--", alpha=0.3)

    st.pyplot(fig1)
    st.markdown('</div>', unsafe_allow_html=True)

with col_graf2:
    st.markdown('<div class="box">', unsafe_allow_html=True)
    st.subheader("Casos por Estado")

    fig2, ax2 = plt.subplots(figsize=(5,3))

    ax2.bar(estado_soma.index, estado_soma.values, color="#F72585")
    ax2.set_title("Total de Casos por Estado")
    ax2.set_xlabel("Estado")
    ax2.set_ylabel("Casos")
    ax2.grid(axis="y", linestyle="--", alpha=0.3)

    st.pyplot(fig2)
    st.markdown('</div>', unsafe_allow_html=True)

# graficos(media, baixada santista
col_graf3, col_graf4 = st.columns(2)

with col_graf3:
    st.markdown('<div class="box">', unsafe_allow_html=True)
    st.subheader("Média por Região")

    fig3, ax3 = plt.subplots(figsize=(5,3))

    barras = ax3.bar(media_regiao.index, media_regiao.values, color="#4361EE")
    ax3.set_title("Média de Casos por Região")
    ax3.set_xlabel("Região")
    ax3.set_ylabel("Média")
    ax3.tick_params(axis="x", labelrotation=15)
    ax3.grid(axis="y", linestyle="--", alpha=0.3)

    for barra in barras:
        altura = barra.get_height()
        ax3.text(
            barra.get_x() + barra.get_width()/2,
            altura + 100,
            f"{altura:.0f}",
            ha="center",
            fontsize=9,
            fontweight="bold"
        )

    st.pyplot(fig3)
    st.markdown('</div>', unsafe_allow_html=True)

with col_graf4:
    st.markdown('<div class="box">', unsafe_allow_html=True)
    st.subheader("Baixada Santista")

    fig4, ax4 = plt.subplots(figsize=(5,3))

    cores_baixada = [
        "#4361EE", "#3A0CA3", "#7209B7", "#F72585", "#4CC9F0",
        "#4895EF", "#560BAD", "#B5179E", "#F15BB5"
    ]

    barras_baixada = ax4.bar(
        df_baixada["municipio"],
        df_baixada["casos"],
        color=cores_baixada
    )

    ax4.set_title("Casos por Município")
    ax4.set_xlabel("Município")
    ax4.set_ylabel("Casos")
    ax4.tick_params(axis="x", labelrotation=25)
    ax4.grid(axis="y", linestyle="--", alpha=0.3)

    for barra in barras_baixada:
        altura = barra.get_height()
        ax4.text(
            barra.get_x() + barra.get_width()/2,
            altura + 50,
            f"{altura}",
            ha="center",
            fontsize=8,
            fontweight="bold"
        )

    st.pyplot(fig4)
    st.markdown('</div>', unsafe_allow_html=True)
    
estado_filtro = st.selectbox(
    "Filtrar Estado",
    df["estado"].unique()
)

df_filtrado = df[df["estado"] == estado_filtro]

st.dataframe(df_filtrado)

st.markdown("---")

st.caption("Projeto acadêmico desenvolvido utilizando MongoDB Atlas, Python, Pandas, Matplotlib, Folium e Streamlit.")



