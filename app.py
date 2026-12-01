
import streamlit as st
from main import analyze_feedback

st.set_page_config(
    page_title="Customer Feedback Analyzer",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 Customer Feedback Analyzer")

st.write(
    "Analyze customer feedback using Generative AI."
)

user_input = st.text_area(
    "Enter customer feedback",
    placeholder="Enter your feedback here...",
    height=150
)

if st.button("Analyze Feedback", type="primary"):

    if not user_input.strip():

        st.warning("Please enter customer feedback.")

    else:

        try:
            with st.spinner("Analyzing feedback..."):

                result = analyze_feedback(user_input)

            st.success("Analysis completed!")

            st.subheader("Analysis Result")

            st.json(result.model_dump())

        except Exception as e:

            st.error(f"Error: {str(e)}")
