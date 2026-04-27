import streamlit as st
from data.brands import BRAND_LINKS

st.title("💻 Electronics")

for b in ["Samsung", "Apple", "Sony"]:
    st.markdown(f"👉 [{b}]({BRAND_LINKS[b]})")