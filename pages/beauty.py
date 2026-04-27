import streamlit as st
from data.brands import BRAND_LINKS

st.title("💄 Beauty Products")

for b in ["Lakme", "Maybelline", "Loreal"]:
    st.markdown(f"👉 [{b}]({BRAND_LINKS[b]})")