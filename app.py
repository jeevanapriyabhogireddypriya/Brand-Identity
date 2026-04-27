import streamlit as st

st.set_page_config(page_title="AI Brand Platform", layout="wide")

st.title("🧠 AI Brand Super Platform")

st.write("Enter your brand details")

brand = st.text_input("Brand Name")
color = st.text_input("Preferred Color")
type_choice = st.selectbox("Type", ["Luxury", "Normal"])

if st.button("Save & Continue"):
    st.session_state["brand"] = brand
    st.session_state["color"] = color
    st.session_state["type"] = type_choice
    st.success("Saved! Use sidebar to explore categories 👉")

st.info("Go to sidebar → Select category (Shoes, Clothes, Electronics...)")

