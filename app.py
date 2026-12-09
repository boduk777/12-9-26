import streamlit as st

st.set_page_config(page_title="Моята колекция от игри", layout="wide")

# Заглавие на приложението
st.header("🎮 Моите любими игри")
st.markdown("---")

# Масиви с информация за игрите
games = [
    "Minecraft",
    "FIFA",
    "Minecraft Dungeons",
    "The Sims 4",
    "GTA V"
]

genres = [
    "Приключенска",
    "Спортна",
    "Екшън",
    "Симулация",
    "Екшън"
]

images = [
    "https://www.theguardian.com/technology/2014/sep/15/minecraft-mojang-microsoft#img-1",
    "https://upload.wikimedia.org/wikipedia/en/a/a6/FIFA_23_Cover.jpg",
    "https://www.minecraft.net/content/dam/minecraftnet/games/dungeons/key-art/Dungeons-PMP_Hero-Art_ParallaxB_1920x1080.jpg",
    "https://upload.wikimedia.org/wikipedia/en/7/7f/Sims4_Rebrand.png",
    "https://upload.wikimedia.org/wikipedia/en/a/a5/Grand_Theft_Auto_V.png"
]

# Създаване на две колони за разпределение на игрите
col1, col2 = st.columns(2)

# Обхождане на масивите чрез цикъл for с разместени елементи
for i in range(len(games)):
    # Редуваме показването в лявата (col1) и дясната (col2) колона
    current_col = col1 if i % 2 == 0 else col2
    
    with current_col:
        # Използваме контейнер, за да стои всяка игра в отделно "картонче"
        with st.container(border=True):
            # РАЗМЕСТВАНЕ: Първо показваме картинката горе
            st.image(images[i], width=220)
            
            # Второ - името на играта като подзаглавие
            st.subheader(games[i])
            
            # Трето - жанрът с малко стил (badge / pill ефект)
            st.markdown(f"🏷️ **Жанр:** `{genres[i]}`")
            
            # Малък бутон за интерактивност към всяка игра
            if st.button(f"Харесвам {games[i]} ❤️", key=f"btn_{i}"):
                st.success(f"Ти хареса {games[i]}!")
