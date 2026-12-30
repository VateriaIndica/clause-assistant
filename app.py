import streamlit as st
from google import genai

MODEL = "gemini-3.5-flash-lite"
client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])

st.title("Federal clause explainer")
st.caption("Practice project. Paste public text only. Not legal advice.")

clause = st.text_area("Paste a clause", height=200)
audience = st.selectbox("Explain it for", ["a CFO", "a lawyer", "a contracting officer"])

if st.button("Explain it") and clause.strip():
    with st.spinner("Reading..."):
        try:
            reply = client.models.generate_content(
                model=MODEL,
                contents=f"Explain this contract clause in plain English for {audience}. "
                         f"Use 4 short bullets, then one risk to watch.\n\n{clause}",
            )
            st.markdown(reply.text)
        except Exception as error:
            st.error(f"The model call failed: {error}")
