import streamlit as st
import requests
from PIL import Image

st.set_page_config(
    page_title="MNIST Project",
    layout="centered"
)

st.title("MNIST Project")

st.header("Загрузить изображение с цифрой")

uploaded_file = st.file_uploader("Выберите изображение", type=["png", "jpg", "jpeg"])

if uploaded_file is not None:

    image = Image.open(uploaded_file)

    st.image(
        image,
        caption="Загруженное изображение",
        width=200
    )

    if st.button("Проверка"):

        prediction = 5

        st.success(
            f"Модель думает, что это цифра: {prediction}"
        )

