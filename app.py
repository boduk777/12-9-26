import streamlit as st

# 2. Начални данни
games = ["Minecraft", "FIFA", "Minecraft Dungeons", "The Sims 4", "GTA V"]
genres = ["Приключенска", "Спортна", "Екшън", "Симулация", "Екшън"]

# Задача 1. Заглавие на приложението
st.title("Моята колекция от игри")

# Задача 5 (частично представена тук или в края): Брой игри с цикъл for
count = 0
for game in games:
    count += 1

st.write(f"Общ брой на игрите в колекцията: **{count}**")
st.markdown("---")

# Задача 2. Извеждане на всички игри от масива чрез цикъл for
st.subheader("Списък с игри и техните жанрове:")
for i in range(len(games)):
    st.write(f"- **{games[i]}** (Жанр: *{genres[i]}*)")

st.markdown("---")

# Задача 3. Поле за въвеждане на име на игра и бутон „Провери“
st.subheader("Проверка за наличие на игра")
search_game = st.text_input("Въведете име на игра за проверка:")

if st.button("Провери"):
    # Проверка дали играта съществува в масива (може и с цикъл или директно 'in')
    found = False
    for g in games:
        if g.lower() == search_game.strip().lower():
            found = true
            break
            
    if found:
        st.success("Играта е в колекцията!")
    else:
        st.error("Тази игра не е намерена!")

st.markdown("---")

# Задача 4. Падащо меню за избор на жанр и конструкция if-elif-else
st.subheader("Изберете любим жанр:")
# Вземаме уникалните жанрове за падащото меню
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
