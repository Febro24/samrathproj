import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from samrath_projupdated import samarth_query, crop_trend,compare_rainfall

st.set_page_config(page_title="Project Samarth", page_icon="🌾", layout="wide")

# --- Header Section ---
st.title("🇮🇳 Project Samarth")
st.markdown("""
**An Intelligent Q&A System for India's Agriculture and Climate Data**
> Powered by real datasets from [data.gov.in](https://data.gov.in)
""")

# --- Input Section ---
st.markdown("### 💬 Ask Your Question")
query = st.text_input(
    "Example: Compare rainfall in Kerala and Maharashtra for last 5 years",
    placeholder="Type your question here..."
)

# --- Answer Section ---
if st.button("Ask Samarth"):
    if query.strip():
        with st.spinner("Analyzing data... please wait ⏳"):
            result = samarth_query(query)

            # If result is a DataFrame → show as table
            if isinstance(result, pd.DataFrame):
                st.success("📊 Here's what I found:")
                st.dataframe(result)

            # If it's a string → show as text
            elif isinstance(result, str):
                st.info(result)

            else:
                st.warning("🤔 Couldn't interpret the response format.")
    else:
        st.warning("Please type a question first!")

# --- Example Queries ---
st.markdown("""
### 🔍 Try these:
- Compare rainfall in Maharashtra and Gujarat for last 3 years  
- Show top crops in Punjab  
- Show production trend of Rice in Tamil Nadu  
""")

# --- Footer Section ---
st.markdown("""
---
**Data Sources:**  
- IMD Rainfall Data (via [data.gov.in](https://data.gov.in))  
- Ministry of Agriculture Crop Production Data (via [data.gov.in](https://data.gov.in))  

Developed by **Feb** for the Project Samarth internship challenge 🌾  
""")
