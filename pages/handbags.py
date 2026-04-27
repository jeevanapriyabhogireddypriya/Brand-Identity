import streamlit as st
from data.brands import BRAND_LINKS

st.title("👜 Handbags")

for b in ["Gucci", "Louis Vuitton"]:
    st.markdown(f"👉 [{b}]({BRAND_LINKS[b]})")