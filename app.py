import streamlit as st
from agent import build_master_prompt
from openai_client import call_openai

st.set_page_config(page_title="Test Case Builder AI", layout="centered")

st.title("🤖 Test Case Builder AI Agent")

if "step" not in st.session_state:
    st.session_state.step = 0
    st.session_state.data = {}

steps = [
    ("role", "What role should I assume?"),
    ("context", "Provide application context"),
    ("instruction", "What instructions should I follow?"),
    ("input", "Provide functional inputs / business rules"),
    ("constraints", "Any constraints or standards?"),
    ("format", "Preferred output format?")
]

if st.session_state.step < len(steps):
    key, question = steps[st.session_state.step]
    answer = st.text_area(question)

    if st.button("Next"):
        st.session_state.data[key] = answer
        st.session_state.step += 1
        st.rerun()

else:
    st.success("All inputs collected.")

    # 🔍 Optional: show prompt preview
    with st.expander("🔎 View Master Prompt (Read-only)"):
        master_prompt = build_master_prompt(st.session_state.data)
        st.text(master_prompt)

    # ✅ Confirmation step
    confirm = st.checkbox(
        "I confirm that OpenAI API billing is enabled and I want to generate test cases"
    )

    if confirm:
        if st.button("🚀 Generate Test Cases"):
            with st.spinner("Generating test cases..."):
                result = call_openai(master_prompt)

            st.subheader("📋 Generated Test Cases")
            st.write(result)