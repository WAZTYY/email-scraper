import streamlit as st
import re
import requests
from bs4 import BeautifulSoup

st.title("📧 Email Scraper")

url = st.text_input("Web sitesi URL'si girin")

if st.button("Tara"):
    if url:
        try:
            response = requests.get(url)
            soup = BeautifulSoup(response.text, "html.parser")
            emails = set(re.findall(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", soup.get_text()))
            
            if emails:
                st.success(f"{len(emails)} email bulundu:")
                for email in emails:
                    st.write(email)
            else:
                st.warning("Email bulunamadı.")
        except Exception as e:
            st.error(f"Hata: {e}")
    else:
        st.warning("Lütfen bir URL girin.")
