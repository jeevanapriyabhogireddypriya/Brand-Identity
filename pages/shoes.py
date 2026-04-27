import streamlit as st
from data.brands import BRAND_LINKS

st.title("👟 Shoes - Official Brands")

for b in ["Nike", "Adidas", "Puma"]:
    st.markdown(f"👉 [{b}]({BRAND_LINKS[b]})")