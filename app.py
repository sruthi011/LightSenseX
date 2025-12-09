import streamlit as st
import pandas as pd

#title and layout
st.set_page_config(
    page_title="Light Pollution Tracker",
    layout="wide"
)

#Sidebar
st.sidebar.title("Navigation")
page = st.sidebar.radio(
    "Go to:",
    ["Home", "Submit Observation", "Data Dashboard"]
)
st.sidebar.markdown("---")
st.sidebar.write("Light Pollution Tracker")

if page == "Home":
    st.title("Light Pollution Tracker")
    st.write("Welcome!")

elif page == "Submit Observation":
    st.header("Submit Your Observation")

    with st.form(key="observation_form"):
        location = st.text_input("Enter your city or location:")
        brightness = st.slider("Sky brightness (0 = dark, 10 = bright):", 0, 10, 5)
        stars = st.number_input("Number of visible stars:", min_value=0, max_value=5000, step=1)
        submit = st.form_submit_button("Submit Observation")

    #Submit button
    if submit:
        if not location:
            st.warning("Please fill out all spaces.")

        else:
            new_data = pd.DataFrame({
                "Location": [location],
                "Brightness": [brightness],
                "Stars": [stars]
            })

            #Append
            try:
                existing_data = pd.read_csv("observations.csv")
                updated_data = pd.concat([existing_data, new_data], ignore_index=True)
            except FileNotFoundError:
                updated_data = new_data

            updated_data.to_csv("observations.csv", index=False)

            st.success(f"Observation submitted!\nLocation: {location}\nBrightness: {brightness}\nStars visible: {stars}")


elif page == "Data Dashboard":
    st.header("Data Dashboard")
    st.write("Data and graphs will appear here.")