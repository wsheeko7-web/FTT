
import streamlit as st
from datetime import date
import pandas as pd

# Настройки страницы
st.set_page_config(
    page_title="MY STUDY SPACE",
    page_icon="🌙",
    layout="wide"
)

# Темный дизайн
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #10101c, #17152b);
    color: #ffffff;
}
section[data-testid="stSidebar"] {
    background-color: #19182b;
}
h1, h2, h3 {
    color: #c6a5ff !important;
}
div.stButton > button {
    background: linear-gradient(90deg, #7041c5, #4169c5);
    color: white;
    border: none;
    border-radius: 12px;
    padding: 10px 22px;
}
div.stButton > button:hover {
    background: #895be0;
    color: white;
}
div[data-testid="stMetric"] {
    background: #24223b;
    padding: 18px;
    border-radius: 15px;
}
</style>
""", unsafe_allow_html=True)

# Заголовок
st.title("🌙 MY STUDY SPACE")
st.caption("YOUR PERSONAL STUDENT DASHBOARD")
st.divider()

# Боковое меню
st.sidebar.title("💜 Навигация")
page = st.sidebar.radio(
    "Выберите раздел",
    [
        "Главная",
        "Личная информация",
        "Возраст",
        "Температура",
        "Оценки",
        "Покупки"
    ]
)

# Главная
if page == "Главная":
    st.header("Добро пожаловать!")
    st.write("Твое пространство для обучения и расчетов.")

    col1, col2, col3 = st.columns(3)

    col1.metric("Задания", "5")
    col2.metric("Разделы", "6")
    col3.metric("Статус", "Active")

    st.subheader("📌 Возможности приложения")

    st.info("👤 Создай свою личную анкету")
    st.info("🎂 Рассчитай свой возраст")
    st.info("🌡️ Переводи температуру")
    st.info("📊 Проверяй средний балл")
    st.info("🛒 Рассчитывай стоимость покупок")

# Личная информация
elif page == "Личная информация":
    st.header("👤 Мой профиль")

    with st.form("profile"):
        name = st.text_input("Имя и фамилия")
        group = st.text_input("Учебная группа")
        specialty = st.text_input("Специальность")
        city = st.text_input("Город")

        submit = st.form_submit_button("Сохранить профиль")

    if submit:
        if name and group and specialty and city:
            st.success("Профиль успешно заполнен!")
            st.write("### Ваша информация")
            st.write(f"**Имя:** {name}")
            st.write(f"**Группа:** {group}")
            st.write(f"**Специальность:** {specialty}")
            st.write(f"**Город:** {city}")
        else:
            st.warning("Заполните все поля.")

# Возраст
elif page == "Возраст":
    st.header("🎂 Калькулятор возраста")

    birthday = st.date_input(
        "Введите дату рождения",
        value=date(2005, 1, 1),
        min_value=date(1900, 1, 1),
        max_value=date.today()
    )

    if st.button("Рассчитать возраст"):
        today = date.today()
        age = today.year - birthday.year

        if (today.month, today.day) < (birthday.month, birthday.day):
            age -= 1

        next_birthday = date(today.year, birthday.month, birthday.day)

        if next_birthday < today:
            next_birthday = date(today.year + 1, birthday.month, birthday.day)

        days_left = (next_birthday - today).days

        st.metric("Ваш возраст", f"{age} лет")
        st.success(f"До следующего дня рождения осталось {days_left} дней!")

# Температура
elif page == "Температура":
    st.header("🌡️ Конвертер температуры")

    value = st.number_input("Введите температуру", value=25.0)

    conversion = st.selectbox(
        "Выберите преобразование",
        [
            "Цельсий → Фаренгейт",
            "Фаренгейт → Цельсий",
            "Цельсий → Кельвин"
        ]
    )

    if st.button("Конвертировать"):
        if conversion == "Цельсий → Фаренгейт":
            result = value * 9 / 5 + 32
            unit = "°F"

        elif conversion == "Фаренгейт → Цельсий":
            result = (value - 32) * 5 / 9
            unit = "°C"

        else:
            result = value + 273.15
            unit = "K"

        st.success(f"Результат: {result:.2f} {unit}")

# Оценки
elif page == "Оценки":
    st.header("📊 Калькулятор успеваемости")

    grades = []

    for i in range(1, 6):
        grade = st.number_input(
            f"Оценка по предмету {i}",
            min_value=0,
            max_value=100,
            value=75,
            key=f"grade_{i}"
        )
        grades.append(grade)

    if st.button("Анализировать оценки"):
        average = sum(grades) / len(grades)

        col1, col2 = st.columns(2)
        col1.metric("Средний балл", f"{average:.2f}")
        col2.metric("Максимальная оценка", max(grades))

        st.subheader("Диаграмма успеваемости")

        chart_data = pd.DataFrame({
            "Предмет": [f"Предмет {i}" for i in range(1, 6)],
            "Балл": grades
        })

        st.bar_chart(chart_data.set_index("Предмет"))

        if average >= 90:
            st.success("Отличная успеваемость!")
        elif average >= 70:
            st.info("Хороший результат!")
        elif average >= 50:
            st.warning("Есть возможность улучшить результат.")
        else:
            st.error("Стоит уделить больше внимания учебе.")

# Покупки
elif page == "Покупки":
    st.header("🛒 Калькулятор покупок")

    product = st.text_input("Название товара")

    price = st.number_input(
        "Цена за одну единицу",
        min_value=0.0,
        value=1000.0
    )

    quantity = st.number_input(
        "Количество",
        min_value=1,
        value=1,
        step=1
    )

    discount = st.slider(
        "Скидка (%)",
        min_value=0,
        max_value=50,
        value=0
    )

    if st.button("Рассчитать стоимость"):
        total = price * quantity
        saving = total * discount / 100
        final_total = total - saving

        st.write(f"Товар: {product or 'Без названия'}")
        st.metric("Первоначальная стоимость", f"{total:,.2f} ₸")
        st.metric("Экономия", f"{saving:,.2f} ₸")
        st.success(f"ИТОГО: {final_total:,.2f} ₸")

st.sidebar.divider()
st.sidebar.caption("MY STUDY SPACE © 2026")
st.sidebar.caption("Made with Python 💜")
