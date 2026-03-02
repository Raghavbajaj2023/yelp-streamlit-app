import streamlit as st
import requests
from bs4 import BeautifulSoup
import pandas as pd

st.title("Yelp Scraper Web App")

search = st.text_input("Enter Search Term (e.g. Coffee New York)")

if st.button("Scrape"):
    
    if search:
        st.write("Scraping... please wait")

        url = f"https://www.yelp.com/search?find_desc={search.replace(' ', '+')}"

        headers = {
            "User-Agent": "Mozilla/5.0"
        }

        response = requests.get(url, headers=headers)
        soup = BeautifulSoup(response.text, "html.parser")

        businesses = []

        for item in soup.select("h3"):
            businesses.append(item.get_text())

        df = pd.DataFrame(businesses, columns=["Business Name"])

        st.dataframe(df)
    else:
        st.warning("Please enter a search term")
