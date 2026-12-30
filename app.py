import streamlit as st
from google import genai

MODEL = "gemini-3.5-flash-lite"

st.title("Federal Clause Assistant")
st.caption("Public contract text only. Never paste confidential documents.")

client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])

DEFAULT_CLAUSE = """52.208-5 Condition of Leased Vehicles.
As prescribed in 8.1104(b), insert the following clause in solicitations and contracts for leasing motor vehicles, unless the motor vehicles are leased in foreign countries:
Condition of Leased Vehicles (Apr 1984)
Each vehicle furnished under this contract shall be of good quality and in safe operating condition, and shall comply with the Federal Motor Vehicle Safety Standards (49 CFR571) and State safety regulations applicable to the vehicle. The Government shall accept or reject the vehicles promptly after receipt. If the Contracting Officer determines that any vehicle furnished is not in compliance with this contract, the Contracting Officer shall promptly inform the Contractor in writing. If the Contractor fails to replace the vehicle or correct the defects as required by the Contracting Officer, the Government may-
(a) By contract or otherwise, correct the defect or arrange for the lease of a similar vehicle and shall charge or set off against the Contractor any excess costs occasioned thereby; or
(b) Terminate the contract under the Default clause of this contract."""

clause = st.text_area("Paste the official clause", value=DEFAULT_CLAUSE, height=300)

if st.button("Explain it"):
    if not clause.strip():
        st.warning("Paste a clause first.")
    else:
        with st.spinner("Reading the clause..."):
            try:
                answer = client.models.generate_content(
                    model=MODEL,
                    contents="Explain this contract clause in plain English for a Contracting Officer, "
                             "in 4 short bullets:\n\n" + clause,
                )
                st.write(answer.text)
            except Exception as e:
                st.error(f"The model call failed: {e}")
