import streamlit as st

st.title("🎮 Моята колекция от игри")

# Масиви с информация за нови игри
games = [
    "Fortnite",
    "Rocket League",
    "Valorant",
    "Cyberpunk 2077",
    "Among Us"
]

genres = [
    "Батъл Роял",
    "Спортна / Екшън",
    "Шутър",
    "Ролева (RPG)",
    "Парти / Социална"
]

# Нови снимки с директни линкове
images = [
    "https://images.unsplash.com/photo-1589241062272-c0a000072dfa",
    "https://images.unsplash.com/photo-1511512578047-dfb367046420",
    "https://images.unsplash.com/photo-1542751371-adc38448a05e",
    "https://images.unsplash.com/photo-1605899435973-ca2d1a8861cf",
    "https://images.unsplash.com/photo-1612287230202-1ff1d85d1bdf"
]

st.header("🕹️ Моите любими игри")

col1, col2 = st.columns(2)

for i in range(len(games)):
    if i % 2 == 0:
        with col1:
            st.subheader(games[i])
            st.write("Жанр:", genres[i])
            st.image(images[i], width=250)
            st.divider()
    else:
        with col2:
            st.subheader(games[i])
            st.write("Жанр:", genres[i])
            st.image(images[i], width=250)
            st.divider()
