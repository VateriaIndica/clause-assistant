# pages/1_Extract_facts.py: turns a clause into a filled-in form.
import streamlit as st
from google import genai
from pydantic import BaseModel

MODEL = "gemini-3.5-flash-lite"
# Paid prices in dollars per 1 million tokens. Check the pricing page and update.
PRICE_IN, PRICE_OUT = 0.30, 2.50

client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])

# This is the form the model must fill in.
class ClauseFacts(BaseModel):
    clause_title: str
    who_must_act: str
    what_they_must_do: str
    deadline: str
    money_at_risk: str
    confidence: str          # high, medium or low

st.title("Clause fact extractor")
st.caption("Practice project. Paste public text only. Not legal advice.")
clause = st.text_area("Paste a clause", height=200)

if st.button("Extract facts") and clause.strip():
    try:
        reply = client.models.generate_content(
            model=MODEL,
            contents="Fill in the fields using only this text. "
                     "Write 'not stated' when the text does not say.\n\n" + clause,
            config={"response_mime_type": "application/json",
                    "response_schema": ClauseFacts},
        )
        facts = ClauseFacts.model_validate_json(reply.text).model_dump()
        st.table([{"Field": k, "Value": v} for k, v in facts.items()])

        missing = [k for k, v in facts.items() if "not stated" in v.lower()]
        if missing or facts["confidence"].lower() != "high":
            st.warning("Needs human review: " + (", ".join(missing) or "low confidence"))

        used = reply.usage_metadata
        tokens_in = used.prompt_token_count or 0
        tokens_out = (used.total_token_count or 0) - tokens_in
        cost = (tokens_in * PRICE_IN + tokens_out * PRICE_OUT) / 1_000_000
        st.metric("Cost per 1,000 clauses at paid prices", f"${cost * 1000:.2f}")
    except Exception as error:
        st.error(f"Extraction failed: {error}")
