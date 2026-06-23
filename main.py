from datetime import datetime

import streamlit as st
from scrape import (scrape_website, split_dom_content, extract_body_content, clean_body_content)
from parse import parse_with_ollama
import json

st.title("AI Web Scraper")
if "history" not in st.session_state:
    st.session_state.history = []
url = st.text_input("Enter the URL of the website you want to scrape: ")

if st.button("Scrape Site"):
    st.write(f"Scraping {url}...")



    result = scrape_website(url)
    body_content = extract_body_content(result)
    cleaned_content = clean_body_content(body_content)
    

    st.session_state.dom_content = cleaned_content

    with st.expander("View DOM Content"):
        st.text_area("DOM Content", cleaned_content, height=300)


if "dom_content" in st.session_state:
    parse_description = st.text_area("Koju bi ste informaciju zeleli da dobijete")

    if st.button("Izvuci informaciju"):
        if parse_description:
            st.write("Izvlacenje informacije...")

            dom_chunks = split_dom_content(st.session_state.dom_content)
            result = parse_with_ollama(dom_chunks, parse_description)
            if result:
              st.write(result)

              timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")
              entry = f"[{timestamp}]\nURL: {url}\nQuery: {parse_description}\nResult:\n{result}\n{'='*50}\n"
              st.session_state.history.append(entry)

              with open("rezultati.txt", "w", encoding="utf-8") as f:
                  f.write("\n".join(st.session_state.history))
              st.download_button("Skinite rezultat", "\n".join(st.session_state.history), file_name="rezultati.txt")
if st.session_state.history:
    st.sidebar.title("Istorija pretraga")
    for i, item in enumerate(st.session_state.history):
        lines = item.split('\n')
        st.sidebar.write(f"**{i+1}.** {lines[2][:50]}...")