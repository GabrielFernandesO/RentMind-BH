import streamlit as st
import pandas as pd
import numpy as np
import joblib



# 1. CONFIGURAÇÃO DA PÁGINA (Deve ser a primeira linha)
st.set_page_config(
    page_title="RentMind BH",
    page_icon="🏠",
    layout="wide"
)

# 2. INTERFACE VISUAL (CSS CUSTOMIZADO)
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;700;800&display=swap');

    /* Fundo e Fonte Global */
    html, body, [data-testid="stAppViewContainer"] {
        background-color: #0E1117;
        font-family: 'Inter', sans-serif;
    }

    /* Título com Gradiente */
    .main-title {
        background: -webkit-linear-gradient(#00d2ff, #3a7bd5);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 800;
        font-size: 3rem;
        margin-bottom: 0px;
    }

    /* Estilização da Sidebar */
    [data-testid="stSidebar"] {
        background-color: rgba(255, 255, 255, 0.05);
        border-right: 1px solid rgba(255, 255, 255, 0.1);
    }

    /* Card de Resultado (Destaque) */
    .prediction-box {
        background: linear-gradient(135deg, rgba(58, 123, 213, 0.2), rgba(0, 210, 255, 0.2));
        padding: 40px;
        border-radius: 20px;
        border: 1px solid #3a7bd5;
        text-align: center;
        margin-top: 20px;
    }

    /* Botão Customizado */
    .stButton>button {
        width: 100%;
        background: linear-gradient(to right, #00d2ff, #3a7bd5);
        color: white;
        border: none;
        padding: 12px;
        font-weight: bold;
        border-radius: 10px;
        text-transform: uppercase;
        letter-spacing: 1px;
        transition: 0.3s;
    }
    .stButton>button:hover {
        transform: scale(1.02);
        color: white;
    }

    /* Esconder elementos padrão do Streamlit */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    </style>
    """, unsafe_allow_html=True)

# 3. CARREGAMENTO DE ARTEFATOS (Sua lógica original)
@st.cache_resource
def load_assets():
    modelo = joblib.load("../data/processed/modelo_aluguel.pkl")
    colunas_modelo = joblib.load("../data/processed/colunas_modelo.pkl")
    mapa_bairro = joblib.load("../data/processed/mapa_bairro.pkl")
    return modelo, colunas_modelo, mapa_bairro

modelo, colunas_modelo, mapa_bairro = load_assets()

# 4. SIDEBAR (ENTRADAS DE DADOS)
with st.sidebar:
    st.markdown("<h2 style='color: #00d2ff;'>💎 Parâmetros</h2>", unsafe_allow_html=True)
    st.write("Defina as características do imóvel:")
    st.divider()
    
    # Seus inputs originais
    bairro = st.selectbox("📍 Bairro", sorted(mapa_bairro.keys()))
    area = st.number_input("📏 Área (m²)", min_value=10, max_value=500, value=70)
    quartos = st.number_input("🛏️ Quartos", min_value=0, max_value=10, value=2)
    banheiros = st.number_input("🚿 Banheiros", min_value=0, max_value=10, value=1)
    mobilhado = st.selectbox("🪑 Mobilhado?", ["Não", "Sim"])
    
    st.write("")
    btn_prever = st.button("Calcular Valor Estimado")

# 5. ÁREA PRINCIPAL
st.markdown('<h1 class="main-title">RentMind BH</h1>', unsafe_allow_html=True)
st.markdown("<p style='color: #888; font-size: 1.2rem;'>Previsões de Aluguéis no Mercado Imobiliário de Belo Horizonte</p>", unsafe_allow_html=True)

# Container centralizado para o resultado
if btn_prever:
    # --- SUA LÓGICA DE PROCESSAMENTO (Exatamente como você criou) ---
    input_data = pd.DataFrame(
        np.zeros((1, len(colunas_modelo))),
        columns=colunas_modelo
    )

    if "area" in input_data.columns:
        input_data["area"] = area

    if "quartos" in input_data.columns:
        input_data["quartos"] = quartos

    if "banheiros" in input_data.columns:
        input_data["banheiros"] = banheiros

    if "mobilhado" in input_data.columns:
        input_data["mobilhado"] = 1 if mobilhado == "Sim" else 0

    if "bairro_encoded" in input_data.columns:
        input_data["bairro_encoded"] = mapa_bairro.get(bairro, 0)

    # Garantir ordem correta
    input_data = input_data[colunas_modelo]

    # Predição
    pred = modelo.predict(input_data)

    # --- EXIBIÇÃO PREMIUM DO RESULTADO ---
    st.markdown(f"""
        <div class="prediction-box">
            <p style="color: #00d2ff; font-weight: bold; margin-bottom: 5px; text-transform: uppercase;">Valor sugerido para {bairro}</p>
            <h1 style="color: white; font-size: 4.5rem; margin: 0;">R$ {pred[0]:,.2f}</h1>
            <p style="color: #888; margin-top: 10px;">Estimativa baseada em {area}m² com {quartos} quartos e {banheiros} banheiros.</p>
        </div>
    """, unsafe_allow_html=True)
    st.balloons()

else:
    # Placeholder quando não há predição
    st.markdown(f"""
        <div style="text-align: center; padding: 80px; margin-top: 20px; border: 2px dashed rgba(255,255,255,0.1); border-radius: 20px; color: #555;">
            <h2 style="color: #444;">Aguardando Configuração</h2>
            <p>Selecione as opções na barra lateral e clique em calcular para ver a inteligência em ação.</p>
        </div>
    """, unsafe_allow_html=True)

# Rodapé
st.markdown("<br><br><p style='text-align: center; color: #444;'>Developed by @Gabriel Fernandes de Oliveira | BH Real Estate Analytics</p>", unsafe_allow_html=True)