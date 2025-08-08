import streamlit as st 
import requests
import google.generativeai as genai

genai.configure(api_key="AIzaSyAN6z25FNGi2V5_dzqogKbolxGhYD_VX-c")
model = genai.GenerativeModel(model_name="gemini-2.0-flash")

st.title("📘 Edtech Recommender")

selection = st.sidebar.selectbox("Choose the page", ["Submit Learning Data", "Recommendation", "Feedback", "chat tutor"])

if selection == "Submit Learning Data":
    st.header("Submit Learning form ")
    with st.form("submit form"):
        id = st.number_input("Enter user_id", min_value=1)
        topic = st.selectbox("Topic", ["Algebra", "Trigonometry", "Probability", "Statistics", "Calculus", "Functions", "Limits", "Geometry", "Derivatives", "Linear Equations"])
        tp = st.slider("Enter time spent", 1, 100)
        qs = st.slider("Enter quiz score", 0, 100)
        pref = st.selectbox("Preference", ["Visual", "Text", "Audio", "Interactive"])
        fb = st.text_area("Feedback")
        rate = st.slider("Ratings", 0, 5)
        sub = st.form_submit_button("Submit")

        if sub:
            data = {
                "user_id": id,
                "topic": topic,
                "time_spent": tp,
                "quiz_score": qs,
                "preference": pref,
                "feedback": fb,
                "rating": rate
            }
            try:
                res = requests.post("http://127.0.0.1:8000/submit", json=data)
                res.raise_for_status()
                st.success(res.json()["message"])
            except requests.exceptions.RequestException as e:
                st.error(f"Error submitting data: {e}")

elif selection == "Feedback":
    st.header("Feedback Sentiment Analysis")
    feedback = st.text_area("Feedback: ")
    if st.button("Submit feedback"):
        try:
            res = requests.post("http://127.0.0.1:8000/feedback", json={"feedback": feedback})
            res.raise_for_status()
            st.write(res.json()["Feedback"])
        except requests.exceptions.RequestException as e:
            st.error(f"Error sending feedback: {e}")

elif selection == "chat tutor":
    st.header("📺 AI Tutor ChatBot")
    prmt = st.text_input("Ask Your Doubts : ")
    chat = model.start_chat(history=[])
    if st.button("Clear the Doubts"):
        if prmt.strip():
            res = chat.send_message(prmt)
            st.write("Tutor Response")
            st.write(res.text)
        else:
            st.warning("Please enter a question!")

elif selection == "Recommendation":
    userid = st.number_input("Enter the User Id", min_value=1, step=1)
    if st.button("Get Recommendations"):
        try:
            res = requests.get(f"http://127.0.0.1:8000/get_recommend/{userid}")
            res.raise_for_status()
            response = res.json()
            st.write("Recommended Topics:")
            st.write(response.get("recommend", []))
        except requests.exceptions.RequestException as e:
            st.error(f"Error fetching recommendations: {e}")