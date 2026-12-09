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

# Инициализиране на Session State за съхранение на игрите
if "games" not in st.session_state:
    st.session_state.games = [
        {
            "name": "Minecraft", 
            "genre": "Приключенска", 
            "image": "https://upload.wikimedia.org/wikipedia/en/5/51/Minecraft_cover.png", 
            "link": "https://www.minecraft.net/", 
            "favorite": False,
            "description": "Светът е изграден от блокове, които можеш да чупиш, поставяш и комбинираш, за да построиш всичко, което си представиш, или да оцелееш срещу чудовища през нощта."
        },
        {
            "name": "Cyberpunk 2077", 
            "genre": "Екшън", 
            "image": "https://upload.wikimedia.org/wikipedia/en/9/9f/Cyberpunk_2077_box_art.jpg", 
            "link": "https://www.cyberpunk.net/", 
            "favorite": True,
            "description": "Действието се развива в мегаполиса Найт Сити — опасен свят, обсебен от технологии, модификации на тялото и власт на корпорациите, където играеш като наемен киберпънк."
        },
        {
            "name": "The Witcher 3", 
            "genre": "Приключенска", 
            "image": "https://upload.wikimedia.org/wikipedia/en/0/0c/Witcher_3_cover_art.jpg", 
            "link": "https://www.witcher.com/", 
            "favorite": False,
            "description": "Историята проследява Гералт от Ривия — вещер и убиец на чудовища, който търси осиновената си дъщеря в огромен фентъзи свят, изпълнен с избори и последствия."
        }
    ]

# Инициализиране на състоянието за показване на описанията
if "show_desc" not in st.session_state:
    st.session_state.show_desc = {}

st.title("⚡ NEXUS GAME VAULT ⚡")
st.markdown("Добре дошли в кибернетичната библиотека за игри.")

# Страничен панел (Sidebar)
st.sidebar.header("🛠️ Управление")

# 1. Форма за добавяне на нова игра в системата
with st.sidebar.expander("➕ Добави нова игра в каталога"):
    with st.form("add_game_form"):
        new_name = st.text_input("Име на играта")
        new_genre = st.selectbox("Жанр", ["Екшън", "Приключенска", "Спортна", "Симулация", "Стратегия"])
        new_image = st.text_input("Линк към снимка (URL)")
        new_link = st.text_input("Линк за покупка (URL)")
        new_desc = st.text_area("За какво се разказва?")
        submit_button = st.form_submit_button(label="Добави")

        if submit_button:
            if new_name and new_image and new_link:
                st.session_state.games.append({
                    "name": new_name,
                    "genre": new_genre,
                    "image": new_image,
                    "link": new_link,
                    "favorite": False,
                    "description": new_desc if new_desc else "Няма добавено описание."
                })
                st.sidebar.success(f"'{new_name}' е добавена успешно!")
                st.rerun()
            else:
                st.sidebar.error("Моля, попълнете задължителните полета.")

st.sidebar.markdown("---")

# 2. Поле за добавяне в любими само с написване на името
st.sidebar.subheader("⭐ Бързо добавяне в любими")
search_to_fav = st.sidebar.text_input("Въведи име на игра:")
if st.sidebar.button("Маркирай като любима"):
    found = False
    for game in st.session_state.games:
        if game["name"].lower() == search_to_fav.strip().lower():
            game["favorite"] = True
            found = True
            st.sidebar.success(f"Играта '{game['name']}' беше добавена в любими!")
            break
    if not found and search_to_fav:
        st.sidebar.error("Няма игра с такова име в колекцията.")

# Главно меню: Всички игри срещу Любими
tab1, tab2 = st.tabs(["🚀 Всички игри", "💖 Любими игри"])

with tab1:
    st.subheader("Каталог с игри")
    
    for i, game in enumerate(st.session_state.games):
        with st.container():
            col1, col2 = st.columns([1, 3])
            with col1:
                st.image(game["image"], width=130)
            with col2:
                st.subheader(game["name"])
                st.write(f"**Жанр:** `{game['genre']}`")
                
                # Бутони за покупка, любими и Explore
                btn_col1, btn_col2, btn_col3 = st.columns(3)
                with btn_col1:
                    st.link_button(f"🛒 Купи", game["link"])
                with btn_col2:
                    fav_label = "❤️ В любими" if game["favorite"] else "🤍 Добави"
                    if st.button(fav_label, key=f"fav_{i}"):
                        st.session_state.games[i]["favorite"] = not game["favorite"]
                        st.rerun()
                with btn_col3:
                    # Бутон Explore за разказване на играта
                    if st.button("🔍 Explore", key=f"explore_{i}"):
                        st.session_state.show_desc[i] = not st.session_state.show_desc.get(i, False)
                
                # Ако бутонът Explore е натиснат, показваме описанието
                if st.session_state.show_desc.get(i, False):
                    st.info(f"📖 **За какво се разказва:** {game['description']}")
                    
        st.markdown("---")

with tab2:
    st.subheader("Вашите запазени любими игри")
    favorites = [g for g in st.session_state.games if g["favorite"]]
    
    if not favorites:
        st.info("Все още нямате добавени игри в любими.")
    else:
        for game in favorites:
            col1, col2 = st.columns([1, 3])
            with col1:
                st.image(game["image"], width=130)
            with col2:
                st.subheader(game["name"])
                st.write(f"**Жанр:** `{game['genre']}`")
                st.write(f"📖 {game['description']}")
                st.link_button(f"🛒 Купи играта", game["link"])
            st.markdown("---")
