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
    new_name = st.text_input("Име на играта")
    new_genre = st.selectbox("Жанр", ["Екшън", "Приключенска", "Спортна", "Симулация", "Стратегия"])
    new_image = st.text_input("Линк към снимка (URL)")
    new_link = st.text_input("Линк за покупка (URL)")
    submit_button = st.form_submit_button(label="Добави в системата")

    if submit_button:
        if new_name and new_image and new_link:
            st.session_state.games.append({
                "name": new_name,
                "genre": new_genre,
                "image": new_image,
                "link": new_link,
                "favorite": False
            })
            st.sidebar.success(f"Играта '{new_name}' беше добавена успешно!")
            st.rerun()
        else:
            st.sidebar.error("Моля, попълнете всички задължителни полета.")

# Главно меню: Разглеждане на всички игри срещу Любими
tab1, tab2 = st.tabs(["🚀 Всички игри", "💖 Любими игри"])

with tab1:
    st.subheader("Каталог с игри")
    
    # Извеждане на игрите през цикъл for с колони
    for i, game in enumerate(st.session_state.games):
        with st.container():
            col1, col2 = st.columns([1, 3])
            with col1:
                st.image(game["image"], width=130)
            with col2:
                st.subheader(game["name"])
                st.write(f"**Жанр:** `{game['genre']}`")
                
                # Бутони за линк и любими
                btn_col1, btn_col2 = st.columns(2)
                with btn_col1:
                    st.link_button(f"🛒 Купи играта", game["link"])
                with btn_col2:
                    fav_label = "❤️ Премахни от любими" if game["favorite"] else "🤍 Добави в любими"
                    if st.button(fav_label, key=f"fav_{i}"):
                        st.session_state.games[i]["favorite"] = not game["favorite"]
                        st.rerun()
        st.markdown("---")

with tab2:
    st.subheader("Вашите запазени любими игри")
    favorites = [g for g in st.session_state.games if g["favorite"]]
    
    if not favorites:
        st.info("Все още нямате добавени игри в любими. Кликнете на сърчицето под някоя игра в общия списък!")
    else:
        for game in favorites:
            col1, col2 = st.columns([1, 3])
            with col1:
                st.image(game["image"], width=130)
            with col2:
                st.subheader(game["name"])
                st.write(f"**Жанр:** `{game['genre']}`")
                st.link_button(f"🛒 Купи играта", game["link"])
            st.markdown("---")
