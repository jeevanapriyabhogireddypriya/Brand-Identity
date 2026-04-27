import streamlit as st
from data.brands import BRAND_LINKS

st.title("⌚ Watches")

for b in ["Fossil", "Titan", "Casio"]:
    st.markdown(f"👉 [{b}]({BRAND_LINKS[b]})")