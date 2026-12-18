import streamlit as st
from agent import make_sql, run_sql

st.set_page_config(page_title="AskLokSabha AI", layout="wide")
st.title("AskLokSabha AI")
st.write("Ask a question about Lok Sabha election data in simple English.")

question = st.text_input(
    "Your question",
    placeholder="How many seats did INC win in Maharashtra?"
)

if st.button("Get Answer"):
    if not question.strip():
        st.warning("Please write a question first.")
    else:
        try:
            with st.spinner("Thinking..."):
                sql = make_sql(question)
                result = run_sql(sql)

            st.subheader("Answer")
            st.dataframe(result, use_container_width=True)
            st.subheader("SQL used")
            st.code(sql, language="sql")
        except Exception as error:
            st.error(f"Something went wrong: {error}")