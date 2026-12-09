import streamlit as st

# 1. Разширени начални данни
games = [
    "Minecraft", "FIFA", "Minecraft Dungeons", 
    "The Sims 4", "GTA V", "Cyberpunk 2077", 
    "The Witcher 3", "Among Us", "Roblox"
]

genres = [
    "Приключенска", "Спортна", "Екшън", 
    "Симулация", "Екшън", "Екшън", 
    "Приключенска", "Стратегия", "Симулация"
]

images = [
    "https://upload.wikimedia.org/wikipedia/en/5/51/Minecraft_cover.png",
    "https://upload.wikimedia.org/wikipedia/en/a/a6/FIFA_23_Cover.jpg",
    "https://upload.wikimedia.org/wikipedia/en/2/23/Minecraft_Dungeons_cover_art.jpg",
    "https://upload.wikimedia.org/wikipedia/en/7/7f/Sims4_Rebrand.png",
    "https://upload.wikimedia.org/wikipedia/en/a/a5/Grand_Theft_Auto_V.png",
    "https://upload.wikimedia.org/wikipedia/en/9/9f/Cyberpunk_2077_box_art.jpg",
    "https://upload.wikimedia.org/wikipedia/en/0/0c/Witcher_3_cover_art.jpg",
    "https://upload.wikimedia.org/wikipedia/en/a/a9/Among_Us_cover_art.png",
    "https://upload.wikimedia.org/wikipedia/en/9/93/Roblox_Logo_2022.jpg"
]

# Линкове за покупка на игрите
buy_links = [
    "https://www.minecraft.net/",
    "https://www.ea.com/games/ea-sports-fc",
    "https://www.minecraft.net/en-us/about-dungeons",
    "https://www.ea.com/games/the-sims/the-sims-4",
    "https://www.rockstargames.com/gta-v",
    "https://www.cyberpunk.net/",
    "https://www.witcher.com/",
    "https://innersloth.com/game/among-us/",
    "https://www.roblox.com/"
]

st.title("Моята колекция от игри")

# Брой игри чрез цикъл for
count = 0
for game in games:
    count += 1

st.write(f"Общ брой на игрите в колекцията: **{count}**")
st.markdown("---")

# --- ЗАДАЧА: Разлистване на страници ---
st.subheader("Разглеждане по страници")

# Определяме колко игри да се показват на една страница
games_per_page = 3
total_pages = (len(games) + games_per_page - 1) // games_per_page

# Избор на страница чрез падащо меню
page_options = [f"Страница {i+1}" for i in range(total_pages)]
selected_page = st.selectbox("Изберете страница:", page_options)

# Намираме индекса на избраната страница
page_index = page_options.index(selected_page)

# Изчисляваме кои игри да се покажат за тази страница
start_idx = page_index * games_per_page
end_idx = min(start_idx + games_per_page, len(games))

st.write(f"Показване на игри от {start_idx + 1} до {end_idx}:")
st.markdown("---")

# Извеждане на игрите за текущата страница чрез цикъл for
for i in range(start_idx, end_idx):
    col1, col2 = st.columns([1, 3])
    
    with col1:
        st.image(images[i], width=120)
        
    with col2:
        st.write(f"### {games[i]}")
        st.write(f"Жанр: *{genres[i]}*")
        # Линк (бутон) за купуване на играта
        st.link_button(f"Купи {games[i]}", buy_links[i])
        
    st.markdown("---")

# Проверка за наличие на игра
st.subheader("Проверка за наличие на игра")
search_game = st.text_input("Въведете име на игра за проверка:")

if st.button("Провери"):
    found = False
    for g in games:
        if g.lower() == search_game.strip().lower():
            found = True
            break
            
    if found:
        st.success("Играта е в колекцията!")
    else:
        st.error("Тази игра не е намерена!")

st.markdown("---")

# Падащо меню за избор на жанр
st.subheader("Изберете любим жанр:")
unique_genres = ["Приключенска", "Спортна", "Екшън", "Симулация", "Стратегия"]
selected_genre = st.selectbox("Изберете жанр от списъка:", unique_genres)

if selected_genre == "Приключенска":
    st.info("Обичате приключения!")
elif selected_genre == "Спортна":
    st.info("Обичате спортни игри!")
elif selected_genre == "Екшън":
    st.info("Обичате динамични игри!")
elif selected_genre == "Симулация":
    st.info("Обичате игри, в които създавате свой свят!")
elif selected_genre == "Стратегия":
    st.info("Обичате стратегически игри!")
else:
    st.warning("Моля, изберете валиден жанр.")
