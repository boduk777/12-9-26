import streamlit as st

# Конфигурация на страницата с тъмна тема
st.set_page_config(page_title="Nexus Game Vault", page_icon="🎮", layout="wide")

# Футуристичен CSS стил (киберпънк дизайн)
st.markdown("""
<style>
    .stApp {
        background-color: #0d0e15;
        color: #00ffcc;
    }
    h1, h2, h3 {
        color: #00ffcc !important;
        text-shadow: 0 0 10px rgba(0, 255, 204, 0.5);
    }
    .game-card {
        background: #161822;
        border: 1px solid #00ffcc;
        padding: 20px;
        border-radius: 12px;
        box-shadow: 0 0 15px rgba(0, 255, 204, 0.2);
        margin-bottom: 20px;
    }
    .stButton>button {
        background: linear-gradient(45deg, #00ffcc, #ff007f);
        color: #0d0e15;
        font-weight: bold;
        border: none;
        border-radius: 8px;
        box-shadow: 0 0 10px rgba(0, 255, 204, 0.4);
    }
    .stButton>button:hover {
        background: linear-gradient(45deg, #ff007f, #00ffcc);
        color: #ffffff;
    }
</style>
""", unsafe_allow_html=True)

# Инициализиране на Session State за съхранение на игрите и любимите в реално време
if "games" not in st.session_state:
    st.session_state.games = [
        {"name": "Minecraft", "genre": "Приключенска", "image": "https://upload.wikimedia.org/wikipedia/en/5/51/Minecraft_cover.png", "link": "https://www.minecraft.net/", "favorite": False},
        {"name": "Cyberpunk 2077", "genre": "Екшън", "image": "https://upload.wikimedia.org/wikipedia/en/9/9f/Cyberpunk_2077_box_art.jpg", "link": "https://www.cyberpunk.net/", "favorite": True},
        {"name": "The Witcher 3", "genre": "Приключенска", "image": "https://upload.wikimedia.org/wikipedia/en/0/0c/Witcher_3_cover_art.jpg", "link": "https://www.witcher.com/", "favorite": False}
    ]

st.title("⚡ NEXUS GAME VAULT ⚡")
st.markdown("Добре дошли в кибернетичната библиотека за игри. Управлявайте колекцията си със стил.")

# Страничен панел (Sidebar) за добавяне на нова игра
st.sidebar.header("🛠️ Добави нова игра")
with st.sidebar.form("add_game_form"):
    new
