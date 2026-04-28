import streamlit as st
import numpy as np
import pickle

# Page config
st.set_page_config(page_title="Student Productivity App", layout="wide")

# Load models
prod_model = pickle.load(open("productivity_model.pkl", "rb"))
add_model = pickle.load(open("addiction_model.pkl", "rb"))

# Sidebar navigation
page = st.sidebar.radio("Go to", ["Dashboard", "Predict"])

# ---------------- DASHBOARD ---------------- #
if page == "Dashboard":

    st.title("📊 Student Productivity Analysis")

    st.subheader("Key Insights")
    st.write("• Study efficiency strongly impacts productivity")
    st.write("• High screen time reduces productivity")
    st.write("• Notifications increase distraction")

    st.subheader("Model Performance")
    st.metric("Productivity Model R²", "0.76")
    st.metric("Addiction Model Accuracy", "92%")

    # Add your saved images here
    # st.image("feature_importance.png")
    # st.image("correlation_plot.png")


# ---------------- PREDICTION ---------------- #
elif page == "Predict":

    st.title("🔮 Predict Your Productivity & Addiction Level")
    st.subheader("Enter Your Daily Habits")

    col1, col2 = st.columns(2)

    with col1:
        age = st.slider("Age", 15, 30, 20)
        study_hours = st.slider("Study Hours", 0, 12, 4)
        sleep_hours = st.slider("Sleep Hours", 0, 12, 7)

    with col2:
        daily_screen_time = st.slider("Screen Time (hrs)", 0, 15, 5)
        social_media_hours = st.slider("Social Media (hrs)", 0, 10, 3)
        notifications_per_day = st.number_input("Notifications per day", 0, 1000, 100)

    coffee_per_day = st.slider("Coffee per day", 0, 6, 1)
    breaks_per_day = st.slider("Breaks per day", 0, 15, 5)
    focus_score = st.slider("Focus Score", 0, 100, 50)
    distraction_score = st.slider("Distraction Score", 0, 10, 5)
    night_usage = st.selectbox("Night Usage", [0, 1])

    # Feature engineering
    study_efficiency = (
    0.08 * focus_score
    - distraction_score
    + sleep_hours
    - 0.06 * notifications_per_day
)
    study_efficiency = max(0, min(10, study_efficiency))
    not_per_std_hr = notifications_per_day / (study_hours + 1)
    productive_time = study_hours + sleep_hours

    if st.button("Predict"):

        input_data_reg = np.array([[age, daily_screen_time, social_media_hours, study_hours,
       sleep_hours, notifications_per_day, focus_score, coffee_per_day,
       breaks_per_day, night_usage, distraction_score, not_per_std_hr,
       study_efficiency, productive_time]])
        
        input_data_c = np.array([[age, daily_screen_time, social_media_hours, study_hours,
       sleep_hours, notifications_per_day, focus_score, coffee_per_day,
       breaks_per_day, night_usage, not_per_std_hr,
       study_efficiency, productive_time]])

        productivity = prod_model.predict(input_data_reg)[0]
        addiction = add_model.predict(input_data_c)[0]

        st.success(f"📈 Productivity Score: {round(productivity, 2)}")

        levels = ["Low", "Medium", "High"]

        if addiction == 0:
            st.info("🟢 Low Addiction")
        elif addiction == 1:
            st.warning("🟠 Medium Addiction")
        else:
            st.error("🔴 High Addiction")

        # Suggestions
        st.subheader("💡 Suggestions to Improve")

        if daily_screen_time > 6:
            st.write("• Reduce screen time")

        if sleep_hours < 6:
            st.write("• Improve sleep schedule")

        if notifications_per_day > 300:
            st.write("• Turn off unnecessary notifications")

        if study_hours < 3:
            st.write("• Increase focused study time")