# Lesson 11.3 - Streamlit exercises 1-3
# Run with:  streamlit run app.py
import streamlit as st  # Importing the Streamlit library

# ---- Exercise 1: Text and data display
st.title("My First Streamlit App")
st.header("Section 1")
st.subheader("Header")
st.subheader("Subheader")
st.text("Simple text")
st.markdown("**Bold** and *italic* text")

st.write("Automatic data display")  # st.write handles strings, numbers, DataFrames and more
st.code("print('Hello World')", language='python')
st.latex(r"\int_{a}^{b} x^2 dx")

# ---- Exercise 2: Data input components
st.header("Section 2")
name = st.text_input("Enter your name", "Amara Diallo")
description = st.text_area("Description", "Write something...")

age = st.number_input("Age", min_value=0, max_value=120, value=25)
score = st.slider("Score", 0, 100, 50)

option = st.selectbox("Choose an option", ["A", "B", "C"])
options = st.multiselect("Multiple options", ["X", "Y", "Z"])

date = st.date_input("Select date")
time = st.time_input("Select time")

if st.button("Click me"):  # True only on the rerun caused by the click
    st.write("Button clicked!")

if st.checkbox("Show/Hide"):  # A checkbox keeps its value between reruns
    st.write("Visible content")

# ---- Exercise 3: Layout and containers
st.header("Section 3")

col1, col2 = st.columns(2)
with col1:
    st.header("Column 1")
    st.write("Content for column 1")
with col2:
    st.header("Column 2")
    st.write("Content for column 2")

with st.expander("Click to expand"):
    st.write("Expanded content here")

st.sidebar.title("Sidebar")
sidebar_option = st.sidebar.selectbox("Select option", ["A", "B", "C"])

# ---- AI prompt: predict-then-check (stateless buttons)
st.header("Counter App")
if st.button("Click to add 1"):
    st.write("You clicked the button!")
st.write("Current status: Waiting...")
