import streamlit as st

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
    div[data-testid="stMetricValue"] {
        color: #ff007f !important;
    }
</style>
""", unsafe_allow_html=True)

# Инициализиране на Session State
if "games" not in st.session_state:
    st.session_state.games = [
        {
            "name": "Minecraft",
            "genre": "Приключенска",
            "image": "https://upload.wikimedia.org/wikipedia/en/5/51/Minecraft_cover.png",
            "link": "https://www.minecraft.net/",
            "favorite": False,
            "rating": 5,
            "description": "Светът е изграден от блокове, които можеш да чупиш, поставяш и комбинираш, за да построиш всичко, което си представиш, или да оцелееш срещу чудовища през нощта."
        },
        {
            "name": "Cyberpunk 2077",
            "genre": "Екшън",
            "image": "https://upload.wikimedia.org/wikipedia/en/9/9f/Cyberpunk_2077_box_art.jpg",
            "link": "https://www.cyberpunk.net/",
            "favorite": True,
            "rating": 4,
            "description": "Действието се развива в мегаполиса Найт Сити — опасен свят, обсебен от технологии, модификации на тялото и власт на корпорациите, където играеш като наемен киберпънк."
        },
        {
            "name": "The Witcher 3",
            "genre": "Приключенска",
            "image": "https://upload.wikimedia.org/wikipedia/en/0/0c/Witcher_3_cover_art.jpg",
            "link": "https://www.witcher.com/",
            "favorite": False,
            "rating": 5,
            "description": "Историята проследява Гералт от Ривия — вещер и убиец на чудовища, който търси осиновената си дъщеря в огромен фентъзи свят, изпълнен с избори и последствия."
        }
    ]

if "show_desc" not in st.session_state:
    st.session_state.show_desc = {}

st.title("⚡ NEXUS GAME VAULT ⚡")
st.markdown("Добре дошли в кибернетичната библиотека за игри.")

# --- НОВО: Статистика най-отгоре ---
total_games = len(st.session_state.games)
fav_count = sum(1 for g in st.session_state.games if g["favorite"])
avg_rating = round(sum(g["rating"] for g in st.session_state.games) / total_games, 1) if total_games > 0 else 0

stat1, stat2, stat3 = st.columns(3)
stat1.metric("🎮 Общо игри", total_games)
stat2.metric("💖 В любими", fav_count)
stat3.metric("⭐ Среден рейтинг", f"{avg_rating} / 5")
st.markdown("---")

# Страничен панел (Sidebar)
st.sidebar.header("🛠️ Управление")

with st.sidebar.expander("➕ Добави нова игра в каталога"):
    with st.form("add_game_form"):
        new_name = st.text_input("Име на играта")
        new_genre = st.selectbox("Жанр", ["Екшън", "Приключенска", "Спортна", "Симулация", "Стратегия"])
        new_image = st.text_input("Линк към снимка (URL)")
        new_link = st.text_input("Линк за покупка (URL)")
        new_rating = st.slider("Твоята оценка", 1, 5, 5)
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
                    "rating": new_rating,
                    "description": new_desc if new_desc else "Няма добавено описание."
                })
                st.sidebar.success(f"'{new_name}' е добавена успешно!")
                st.rerun()
            else:
                st.sidebar.error("Моля, попълнете задължителните полета.")

st.sidebar.markdown("---")

st.sidebar.subheader("⭐ Бързо добавяне в любими")
search_to_fav = st.sidebar.text_input("Въведи име на игра:")
if st.sidebar.button("Маркирай като любима"):
    found = False
    for game in st.session_state.games:
        if game["name"].lower() == search_to_fav.strip().lower():
            game["favorite"] = True
            found = True
            st.sidebar.success(f"Играта '{game['name']}' беше добавена в любими!")
            st.rerun()
    if not found and search_to_fav:
        st.sidebar.error("Няма игра с такова име в колекцията.")

# Главно меню
tab1, tab2 = st.tabs(["🚀 Всички игри", "💖 Любими игри"])

with tab1:
    # --- НОВО: Търсачка и филтър по жанр ---
    filter_col1, filter_col2 = st.columns([2, 1])
    with filter_col1:
        search_query = st.text_input("🔍 Търси игра по име...", "")
    with filter_col2:
        genre_filter = st.selectbox("🎯 Филтрирай по жанр:", ["Всички", "Екшън", "Приключенска", "Спортна", "Симулация", "Стратегия"])

    st.markdown("---")

    for i, game in enumerate(st.session_state.games):
        # Проверка за търсачката и филтъра
        matches_search = search_query.lower() in game["name"].lower()
        matches_genre = (genre_filter == "Всички") or (game["genre"] == genre_filter)

        if matches_search and matches_genre:
            with st.container():
                col1, col2 = st.columns([1, 3])
                with col1:
                    st.image(game["image"], width=130)
                with col2:
                    st.subheader(f"{game['name']} {'⭐' * game['rating']}")
                    st.write(f"**Жанр:** `{game['genre']}`")

                    # --- НОВО: Промяна на рейтинг на живо ---
                    new_r = st.select_slider(
                        "Оцени играта:",
                        options=[1, 2, 3, 4, 5],
                        value=game["rating"],
                        key=f"rate_{i}"
                    )
                    if new_r != game["rating"]:
                        st.session_state.games[i]["rating"] = new_r
                        st.rerun()

                    # Бутони за действие
                    btn_col1, btn_col2, btn_col3, btn_col4 = st.columns(4)
                    with btn_col1:
                        st.link_button("🛒 Купи", game["link"])
                    with btn_col2:
                        fav_label = "❤️ В любими" if game["favorite"] else "🤍 Любима"
                        if st.button(fav_label, key=f"fav_{i}"):
                            st.session_state.games[i]["favorite"] = not game["favorite"]
                            st.rerun()
                    with btn_col3:
                        if st.button("🔍 Explore", key=f"explore_{i}"):
                            st.session_state.show_desc[i] = not st.session_state.show_desc.get(i, False)
                    with btn_col4:
                        # --- НОВО: Бутон за изтриване ---
                        if st.button("🗑️ Изтрий", key=f"del_{i}"):
                            st.session_state.games.pop(i)
                            st.rerun()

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
                st.subheader(f"{game['name']} {'⭐' * game['rating']}")
                st.write(f"**Жанр:** `{game['genre']}`")
                st.write(f"📖 {game['description']}")
                st.link_button("🛒 Купи играта", game["link"])
            st.markdown("---")
