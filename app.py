import streamlit as st

# 1. Начални данни (три масива със съответстващи позиции)
games = ["Minecraft", "FIFA", "Minecraft Dungeons", "The Sims 4", "GTA V"]
genres = ["Приключенска", "Спортна", "Екшън", "Симулация", "Екшън"]

# Трети масив с линкове към снимки (може да ги замениш с твои линкове или локални файлове, напр. "minecraft.jpg")
images = [
    "https://i.guim.co.uk/img/static/sys-images/Guardian/Pix/pictures/2014/9/15/1410793019521/55508ad3-2943-4821-8ded-c4f1fd79b744-1024x768.jpeg?width=1300&dpr=2&s=none&crop=none",
    "https://shared.fastly.steamstatic.com/store_item_assets/steam/apps/1506830/header.jpg?t=1712678728",
    "https://gmedia.playstation.com/is/image/SIEPDC/minecraft-dungeons-keyart-01-en-4aug21?$1600px$",
    "https://m.media-amazon.com/images/I/71otyq1xFNL._SY679_.jpg",
    "https://static.dw.com/image/79932845_1004.webp"
]

st.title("Моята колекция от игри")

# Брой игри
count = 0
for game in games:
    count += 1

st.write(f"Общ брой на игрите в колекцията: **{count}**")
st.markdown("---")

# Извеждане на игрите, жанровете и снимките с цикъл for
st.subheader("Списък с игри:")

for i in range(len(games)):
    # Създаваме две колони, за да изглежда по-подредено (снимка вляво, текст вдясно)
    col1, col2 = st.columns([1, 3])
    
    with col1:
        st.image(images[i], width=120) # Показваме снимката от третия масив
        
    with col2:
        st.write(f"### {games[i]}")
        st.write(f"Жанр: *{genres[i]}*")
        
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
unique_genres = ["Приключенска", "Спортна", "Екшън", "Симулация"]
selected_genre = st.selectbox("Изберете жанр от списъка:", unique_genres)

if selected_genre == "Приключенска":
    st.info("Обичате приключения!")
elif selected_genre == "Спортна":
    st.info("Обичате спортни игри!")
elif selected_genre == "Екшън":
    st.info("Обичате динамични игри!")
elif selected_genre == "Симулация":
    st.info("Обичате игри, в които създавате свой свят!")
else:
    st.warning("Моля, изберете валиден жанр.")
