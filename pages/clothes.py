import streamlit as st
from data.brands import BRAND_LINKS

st.title("👕 Clothes")

category = st.selectbox("Select Category", ["Men", "Women", "Kids"])

st.subheader(f"{category} Brands")

for b in ["Zara", "H&M", "Levis"]:
    st.markdown(f"👉 [{b}]({BRAND_LINKS[b]})")