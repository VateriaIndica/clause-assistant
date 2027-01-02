# pages/2_Search.py: the screen for the search engine.
import streamlit as st
from search_engine import search

st.title("Federal clause search")
st.caption("Practice project using plain-English summaries, not official text. Not legal advice.")

question = st.text_input("What do you want to know?",
                         placeholder="Can they cancel on us without a reason?")
if question:
    try:
        for hit in search(question):
            st.subheader(f"{hit['id']}: {hit['title']}")
            st.write(hit["text"])
            st.caption(f"Similarity {hit['score']} | "
                       f"[Official text](https://www.acquisition.gov/far/{hit['id']})")
    except Exception as error:
        st.error(f"Search failed: {error}")
