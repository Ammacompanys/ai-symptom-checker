import streamlit as st
import matplotlib.pyplot as plt

st.set_page_config(page_title="AI Symptom Checker")

# ---------------------------
# Initialize page state
# ---------------------------
if "page" not in st.session_state:
    st.session_state.page = 1

if "scores" not in st.session_state:
    st.session_state.scores = {
        "Viral Fever": 0,
        "Dengue": 0,
        "Pneumonia": 0,
        "Heart Issue": 0
    }

if "emergency" not in st.session_state:
    st.session_state.emergency = False

# ---------------------------
# PAGE 1: BASIC INFO
# ---------------------------
if st.session_state.page == 1:
    st.title("🩺 AI Symptom Checker")
    st.subheader("Basic Information")

    st.session_state.age = st.selectbox(
        "Select age group", ["Child", "Adult", "Elderly"]
    )
    st.session_state.duration = st.selectbox(
        "How long have symptoms lasted?",
        ["1–3 days", "4–7 days", "More than 2 weeks"]
    )

    if st.button("Next ➡️"):
        st.session_state.page = 2
        st.rerun()

# ---------------------------
# PAGE 2: MAIN SYMPTOM
# ---------------------------
elif st.session_state.page == 2:
    st.title("Main Symptom")

    st.session_state.main_symptom = st.radio(
        "What is your main symptom?",
        ["Fever", "Pain", "Cough / Breathing", "Fatigue"]
    )

    if st.button("Next ➡️"):
        st.session_state.page = 3
        st.rerun()

# ---------------------------
# PAGE 3: FOLLOW-UP QUESTIONS
# ---------------------------
elif st.session_state.page == 3:
    st.title("Symptom Details")

    s = st.session_state.scores
    symptom = st.session_state.main_symptom

    if symptom == "Fever":
        temp = st.radio("Temperature level?", ["Mild", "Moderate", "High"])
        body_pain = st.radio("Body pain?", ["Yes", "No"])

        s["Viral Fever"] += 30
        if temp == "High":
            s["Dengue"] += 40
        if body_pain == "Yes":
            s["Dengue"] += 30

    elif symptom == "Pain":
        location = st.radio("Pain location?", ["Head", "Chest", "Stomach"])
        pain_type = st.radio("Pain type?", ["Sharp", "Dull"])

        if location == "Chest":
            s["Heart Issue"] += 60
            st.session_state.emergency = True

    elif symptom == "Cough / Breathing":
        cough_type = st.radio("Cough type?", ["Dry", "With mucus"])
        breath = st.radio("Shortness of breath?", ["Yes", "No"])

        s["Pneumonia"] += 40
        if breath == "Yes":
            s["Pneumonia"] += 40
            st.session_state.emergency = True

    elif symptom == "Fatigue":
        weight_loss = st.radio("Weight loss?", ["Yes", "No"])
        s["Viral Fever"] += 30
        if weight_loss == "Yes":
            s["Dengue"] += 20

    if st.button("See Result ➡️"):
        st.session_state.page = 4
        st.rerun()

# ---------------------------
# PAGE 4: RESULT PAGE
# ---------------------------
elif st.session_state.page == 4:
    st.title("📊 Result")

    scores = {k: v for k, v in st.session_state.scores.items() if v > 0}

    if not scores:
        st.warning("Not enough information to analyze.")
    else:
        total = sum(scores.values())
        percentages = {k: round((v / total) * 100, 2) for k, v in scores.items()}

        # Chart
        fig, ax = plt.subplots()
        ax.bar(percentages.keys(), percentages.values())
        ax.set_ylabel("Probability (%)")
        ax.set_title("Possible Diseases")
        st.pyplot(fig)

        # Urgency
        st.subheader("🚦 Urgency Level")
        if st.session_state.emergency:
            st.error("🔴 Emergency – Seek immediate medical care")
        elif max(percentages.values()) > 50:
            st.warning("🟡 Consult Doctor")
        else:
            st.success("🟢 Home Care")

        st.markdown("⚠️ **This is not a medical diagnosis.**")

    if st.button("🔄 Start Again"):
        for key in st.session_state.keys():
            del st.session_state[key]
        st.rerun()
