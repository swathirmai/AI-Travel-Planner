import streamlit as st
from llm import generate_itinerary

st.set_page_config(page_title="AI Travel Planner")

st.title("🌍 AI Travel Planner")

# User inputs
city = st.text_input("Enter destination city")
days = st.number_input("Number of days", min_value=1, max_value=14, value=3)

interests = st.text_input("Interests (e.g., food, history, adventure)")
budget = st.selectbox("Budget", ["Low", "Medium", "High"])

if st.button("Generate Plan"):

    if not city:
        st.error("Please enter a city")
    else:
        with st.spinner("Planning your trip... ✈️"):
            result = generate_itinerary(city, days, interests, budget)

        if "error" in result:
            st.error("Something went wrong")
            st.text(result["raw"])
        else:
            for day in result["days"]:
                st.subheader(f"Day {day['day']}")
                st.write(f"🌅 Morning: {day['morning']}")
                st.write(f"🌇 Afternoon: {day['afternoon']}")
                st.write(f"🌃 Evening: {day['evening']}")