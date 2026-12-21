
import streamlit as st
import uuid
from datetime import datetime

# Page configuration
st.set_page_config(
    page_title="LifeLink AI",
    page_icon="🚑",
    layout="wide"
)

# Application title
st.title("🚑 LifeLink AI")
st.subheader(
    "AI-Assisted Emergency Ambulance "
    "& Hospital Coordination System"
)

st.info(
    "Helping coordinate emergency patients "
    "with medically suitable hospitals."
)

# Sidebar
st.sidebar.title("LifeLink AI")
menu = st.sidebar.selectbox(
    "Navigation",
    [
        "Home",
        "Emergency Registration",
        "About Project"
    ]
)

# Home page
if menu == "Home":

    st.header("Welcome to LifeLink AI")

    st.write(
        "LifeLink AI is a HealthTech prototype "
        "designed to support emergency coordination."
    )

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Project Status", "Prototype")

    with col2:
        st.metric("Modules", "1 / 6")

    st.success("LifeLink AI application is running!")

# Emergency registration
elif menu == "Emergency Registration":

    st.header("Patient Emergency Registration")

    st.warning(
        "Demonstration only. Use fictional patient "
        "information. This is not an emergency service."
    )

    with st.form("emergency_form"):

        name = st.text_input("Patient Name")

        age = st.number_input(
            "Patient Age",
            min_value=0,
            max_value=120,
            value=20
        )

        emergency = st.selectbox(
            "Emergency Type",
            [
                "Accident",
                "Breathing Difficulty",
                "Chest Pain",
                "Unconsciousness",
                "Other"
            ]
        )

        location = st.text_input(
            "Patient Location"
        )

        submitted = st.form_submit_button(
            "Register Emergency"
        )

        if submitted:

            if name.strip() and location.strip():

                emergency_id = (
                    "LL-" + uuid.uuid4().hex[:8].upper()
                )

                st.success(
                    "Demo registration successful!"
                )

                st.subheader("Emergency Record")

                st.write("Emergency ID:", emergency_id)
                st.write("Patient:", name)
                st.write("Age:", age)
                st.write("Emergency:", emergency)
                st.write("Location:", location)

                st.caption(
                    "Created: " +
                    datetime.now().strftime(
                        "%d-%m-%Y %H:%M"
                    )
                )

            else:
                st.error(
                    "Please enter patient name and location."
                )

# About page
elif menu == "About Project":

    st.header("About LifeLink AI")

    st.write("""
    LifeLink AI aims to improve emergency
    ambulance and hospital coordination.

    Main Features:

    1. Emergency Patient Registration
    2. Temporary Emergency ID
    3. AI-Assisted Patient Assessment
    4. Smart Hospital Matching
    5. Ambulance Coordination
    6. Family Notifications
    """)

    st.info(
        "AI is advisory only. Qualified healthcare "
        "professionals retain control over medical decisions."
    )

# Footer
st.divider()

st.caption(
    "LifeLink AI | NextGen Mindz | SIH 2026"
)
