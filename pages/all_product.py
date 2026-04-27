import streamlit as st
from data.brands import BRAND_LINKS

st.title("🔍 Search Official Brands")

search = st.text_input("Enter brand name")

if search:
    found = False
    for brand, link in BRAND_LINKS.items():
        if search.lower() in brand.lower():
            st.markdown(f"👉 [{brand} Official Website]({link})")
            found = True

    if not found:
        st.warning("No official brand found")