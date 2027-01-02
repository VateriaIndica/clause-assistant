# pages/3_Ask.py: the screen for the answer engine.
import streamlit as st
from answer_engine import answer

st.title("Ask the federal clauses")
st.caption("Practice project using plain-English summaries, not official text. Not legal advice.")

question = st.text_input("Ask a question")
if question:
    try:
        result = answer(question)
        st.markdown(result["text"])
        if result["invented"]:
            st.error("Cites clauses it was never shown: " + ", ".join(result["invented"]))
        elif not result["cited"]:
            st.warning("No citations. Treat this as unanswered.")
        with st.expander("What it was given to read"):
            for hit in result["hits"]:
                st.write(f"**{hit['id']}** ({hit['score']}) {hit['text']}")
    except Exception as error:
        st.error(f"Could not answer: {error}")
