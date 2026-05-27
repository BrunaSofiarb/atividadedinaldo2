import streamlit as st

# =========================================
# CONFIGURAÇÃO DA PÁGINA
# =========================================
st.set_page_config(
    page_title="Empresas Parceiras",
    page_icon="🌐",
    layout="wide"
)

# =========================================
# TÍTULO
# =========================================
st.title("🌎 Empresas Parceiras")
st.write("Confira algumas empresas incríveis abaixo.")

# =========================================
# COLUNAS
# =========================================
col1, col2, col3 = st.columns(3)

# =========================================
# EMPRESA 1
# =========================================
with col1:
    st.image("prada.png", use_container_width=True)
    st.subheader("Prada")
    st.write("Marca de luxo de roupas e acessórios.")
    st.link_button(
        "Acessar Site",
        "https://www.prada.com/br/pt.html?utm_campaign=GoogleSearch_BR&utm_medium=CPC&utm_source=Google&utm_content=Pure_Brand_Exact&s_kwcid=AL!8549!3!806328492646!e!!g!!prada&gclsrc=aw.ds&gad_source=1&gad_campaignid=10504306257&gbraid=0AAAAADgVuh_G4zCblEw5WecRVRza2xe_P&gclid=CjwKCAjwrNrQBhBjEiwAoR4VO4DkamblUwrlnM4wL3jNBX_duv0BD4e7f2DWxFW_amCYxe5DBOMheBoCQ58QAvD_BwE"
    )

# =========================================
# EMPRESA 2
# =========================================
with col2:
    st.image("versace.png", use_container_width=True)
    st.subheader("Versace")
    st.write("Marca mundialmente conhecida por roupas e acessórios.")
    st.link_button(
        "Acessar Site",
        "https://www.versace.com/br/en/?utm_source=google&utm_medium=cpc&utm_campaign=ROW.SEM.Google.Text.01_Top_Brand_Exact_INT-BR.Exact&utm_content=br-en&utm_term=versace&gclid=CjwKCAjwrNrQBhBjEiwAoR4VO7XcfcNMRqSX-_tn_yhMXkBJx2CiIN4Kj1uVHAyJdenygd3QexCHVxoCbpEQAvD_BwE&gclsrc=aw.ds&gad_source=1&gad_campaignid=21092317182&gbraid=0AAAAADnzP0b-ywhw7HJxUjOzP23eaYo8Z"
    )

# =========================================
# EMPRESA 3
# =========================================
with col3:
    st.image("chanel.png", use_container_width=True)
    st.subheader("Chanel")
    st.write("Marca conhecida por tudo que envolve o mundo da moda.")
    st.link_button(
        "Acessar Site",
        "https://www.chanel.com/br/"
    )

# =========================================
# RODAPÉ
# =========================================
st.write("---")
st.write("Desenvolvido por Bruna Sofia")
