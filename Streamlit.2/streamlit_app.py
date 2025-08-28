import streamlit as st

st.markdown(
    """
    <style>
    .stApp {
        background-image: url("https://images.unsplash.com/photo-1489599849927-2ee91cede3ba?q=80&w=1470&auto=format&fit=crop&ixlib=rb-4.1.0&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D");
        background-size: cover;
        background-repeat: no-repeat;
        background-attachment: fixed;
    }

    /* Fundo escuro translúcido */
    .main > div {
        background-color: rgba(0, 0, 0, 0.7);
        padding: 2rem;
        border-radius: 15px;
    }

    /* Títulos principais */
    h1, h2, h3, h4, h5, h6, .stTitle {
        color: #8B0000 !important;
        text-shadow: 1px 1px 3px black;
    }

    /* Subtítulos e labels (ex: id, título, diretor, escolha id para deletar) */
    .stSubheader, .stMarkdown p, .stMarkdown strong, label {
        color: #FFFFFF !important;   /* Branco */
        font-size: 20px !important;  /* Letra maior */
        font-weight: bold;
        text-shadow: 1px 1px 2px black;
    }

    /* Texto normal */
    .stMarkdown, .stText {
        color: #FFFFFF !important;
        text-shadow: 1px 1px 2px black;
        font-size: 18px !important;
    }

    /* Tabelas */
    .stTable td, .stTable th {
        font-size: 20px !important;
        font-weight: bold !important;
        padding: 10px 15px !important;
        text-shadow: 1px 1px 2px black;
        color: #FFFFFF !important;
    }

    /* Cabeçalho da tabela */
    .stTable th {
        background-color: rgba(139, 0, 0, 0.4);
        color: #FFFFFF !important; 
        font-size: 22px !important;
        text-transform: uppercase;
    }

    /* Campos de entrada */
    .stTextInput > div > input,
    .stNumberInput > div > input,
    .stSelectbox > div > div {
        color: black !important;
        background-color: rgba(255, 255, 255, 0.9);
        border-radius: 5px;
        font-weight: bold;
    }

    /* Botões */
    .stButton > button {
        background-color: #8B0000;
        color: white;
        font-weight: bold;
        border: none;
        padding: 0.5rem 1rem;
        border-radius: 8px;
        box-shadow: 2px 2px 5px black;
    }

    /* Mensagens */
    .stAlert-success {
        background-color: rgba(0, 128, 0, 0.5);
        color: white;
        font-weight: bold;
    }

    .stAlert-error {
        background-color: rgba(139, 0, 0, 0.5);
        color: white;
        font-weight: bold;
    }
    </style>
    """,
    unsafe_allow_html=True
)

if "filmes" not in st.session_state:
    st.session_state.filmes = [
        {"id": 1, "titulo": "Star Wars", "diretor": "George Lucas"},
        {"id": 2, "titulo": "O Senhor dos Anéis", "diretor": "Peter Jackson"},
        {"id": 3, "titulo": "Interestelar", "diretor": "Christopher Nolan"},
    ]

st.title("🎬StreamFlix")

st.subheader("Lista de Filmes")
st.table(st.session_state.filmes)

st.subheader("Adicionar Filme")
with st.form("adicionar_form"):
    id = st.number_input("ID", min_value=1, step=1)
    titulo = st.text_input("Título")
    diretor = st.text_input("Diretor")
    submit = st.form_submit_button("Adicionar")

    if submit:
        if any(f["id"] == id for f in st.session_state.filmes):
            st.error("ID já existente!")
        elif not titulo or not diretor:
            st.error("Título e Diretor são obrigatórios!")
        else:
            st.session_state.filmes.append({"id": id, "titulo": titulo, "diretor": diretor})
            st.success("Filme adicionado com sucesso!")

st.subheader("Deletar Filme")
ids = [f["id"] for f in st.session_state.filmes]
if ids:
    filme_id = st.selectbox("Escolha o ID para deletar", ids)
    if st.button("Deletar"):
        st.session_state.filmes = [f for f in st.session_state.filmes if f["id"] != filme_id]
        st.success(f"Filme com ID {filme_id} deletado!")
else:
    st.info("Nenhum filme cadastrado.")
