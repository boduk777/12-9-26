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
page_options = [f"Страница {i+1}"
