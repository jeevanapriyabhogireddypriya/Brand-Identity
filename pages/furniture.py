import streamlit as st
from data.brands import BRAND_LINKS

st.title("🛋️ Furniture")

for b in ["Ikea", "Pepperfry"]:
    st.markdown(f"👉 [{b}]({BRAND_LINKS[b]})")