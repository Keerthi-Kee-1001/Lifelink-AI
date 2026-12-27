
import streamlit as st
import pandas as pd
import uuid
from datetime import datetime

st.set_page_config(
    page_title="LifeLink AI",
    page_icon="🚑",
    layout="wide"
)

# ---------------- SESSION STORAGE ----------------

if "patients" not in st.session_state:
    st.session_state.patients = []

if "ambulance_requests" not in st.session_state:
    st.session_state.ambulance_requests = []

# ---------------- DEMO HOSPITAL DATA ----------------

hospitals = [
    {
        "name": "City General Hospital (Demo)",
        "city": "Chennai",
        "services": "Emergency, General Care"
    },
    {
        "name": "Community Medical Centre (Demo)",
        "city": "Chennai",
        "services": "Emergency, Trauma Care"
    },
    {
        "name": "District Health Centre (Demo)",
        "city": "Avadi",
        "services": "General Care, Emergency"
    },
    {
        "name": "Regional Care Hospital (Demo)",
        "city": "Tiruvallur",
        "services": "Emergency, General Care"
    }
]

# ---------------- HEADER ----------------

st.title("🚑 LifeLink AI")
st.subheader("AI-Assisted Emergency Ambulance & Hospital Coordination")

st.info(
    "Educational prototype only. Hospital records are fictional demo data. "
    "This application does not provide medical diagnosis, live hospital "
    "availability or real ambulance dispatch."
)

# ---------------- NAVIGATION ----------------

menu = st.sidebar.radio(
    "Navigation",
    [
        "Home",
        "Patient Registration",
        "Emergency Assessment",
        "Hospital Finder",
        "Ambulance Request",
        "Dashboard",
        "About"
    ]
)

# ---------------- HOME ----------------

if menu == "Home":

    st.header("Welcome to LifeLink AI")

    st.write(
        "LifeLink AI demonstrates how digital tools could help "
        "organise patient information and emergency coordination requests."
    )

    col1, col2, col3 = st.columns(3)

    col1.metric("Registered Patients", len(st.session_state.patients))
    col2.metric("Ambulance Requests", len(st.session_state.ambulance_requests))
    col3.metric("Demo Hospitals", len(hospitals))

    st.markdown("### Main Features")

    st.write("👤 Patient registration")
    st.write("📋 Emergency information collection")
    st.write("🏥 Demo hospital directory")
    st.write("🚑 Ambulance coordination request records")
    st.write("📊 Dashboard and record management")

    st.warning(
        "For a real emergency in India, call 112 immediately. "
        "Do not wait for this prototype."
    )

# ---------------- PATIENT REGISTRATION ----------------

elif menu == "Patient Registration":

    st.header("👤 Patient Registration")

    with st.form("patient_form"):

        name = st.text_input("Patient name")
        age = st.number_input("Age", min_value=0, max_value=120, value=18)
        phone = st.text_input("Contact number")
        city = st.text_input("City or area")
        emergency_contact = st.text_input("Emergency contact number")

        submitted = st.form_submit_button("Register Patient")

        if submitted:

            if not name.strip() or not phone.strip() or not city.strip():
                st.error("Please enter the name, contact number and city.")

            else:
                patient_id = "LL-" + uuid.uuid4().hex[:8].upper()

                patient = {
                    "Patient ID": patient_id,
                    "Name": name,
                    "Age": age,
                    "Phone": phone,
                    "City": city,
                    "Emergency Contact": emergency_contact,
                    "Registered At": datetime.now().strftime("%d-%m-%Y %H:%M")
                }

                st.session_state.patients.append(patient)

                st.success("Patient registered successfully!")
                st.code(patient_id)

# ---------------- EMERGENCY ASSESSMENT ----------------

elif menu == "Emergency Assessment":

    st.header("📋 Emergency Information Collection")

    st.warning(
        "This form does not diagnose or determine medical severity. "
        "If someone may need urgent medical attention, call 112."
    )

    with st.form("assessment_form"):

        patient_id = st.text_input("Patient ID (if registered)")
        location = st.text_input("Current location")
        concern = st.text_area("Describe the reported emergency")

        urgency = st.selectbox(
            "Reported urgency",
            [
                "Not specified",
                "Urgent - needs prompt professional attention",
                "Emergency - immediate help requested"
            ]
        )

        submitted = st.form_submit_button("Save Information")

        if submitted:

            if not location.strip() or not concern.strip():
                st.error("Please enter the location and emergency information.")

            else:
                st.session_state.patients.append({
                    "Patient ID": patient_id or "Not provided",
                    "Name": "Assessment record",
                    "Age": "",
                    "Phone": "",
                    "City": location,
                    "Emergency Contact": "",
                    "Reported Concern": concern,
                    "Reported Urgency": urgency,
                    "Registered At": datetime.now().strftime("%d-%m-%Y %H:%M")
                })

                st.success("Information saved in this session.")

# ---------------- HOSPITAL FINDER ----------------

elif menu == "Hospital Finder":

    st.header("🏥 Demo Hospital Finder")

    city_search = st.text_input("Enter city or area")

    if st.button("Find Demo Hospitals"):

        if city_search.strip():

            matches = [
                hospital for hospital in hospitals
                if city_search.lower() in hospital["city"].lower()
            ]

            if matches:
                for hospital in matches:
                    st.subheader(hospital["name"])
                    st.write("Location:", hospital["city"])
                    st.write("Listed services:", hospital["services"])
                    st.divider()
            else:
                st.info("No matching demo records found.")

        else:
            st.error("Enter a city or area.")

    st.caption(
        "These are fictional demonstration records, not verified hospitals. "
        "Always confirm actual facilities and availability independently."
    )

# ---------------- AMBULANCE REQUEST ----------------

elif menu == "Ambulance Request":

    st.header("🚑 Ambulance Coordination Request")

    st.warning(
        "Submitting this form does not contact or dispatch an ambulance. "
        "For real emergencies in India, call 112."
    )

    with st.form("ambulance_form"):

        patient_id = st.text_input("Patient ID")
        contact = st.text_input("Contact number")
        pickup = st.text_input("Pickup location")
        destination = st.text_input("Preferred hospital or destination")

        submitted = st.form_submit_button("Record Request")

        if submitted:

            if not pickup.strip() or not contact.strip():
                st.error("Enter a contact number and pickup location.")

            else:
                request_id = "AMB-" + uuid.uuid4().hex[:8].upper()

                request = {
                    "Request ID": request_id,
                    "Patient ID": patient_id,
                    "Contact": contact,
                    "Pickup": pickup,
                    "Destination": destination,
                    "Status": "Demo request recorded",
                    "Time": datetime.now().strftime("%d-%m-%Y %H:%M")
                }

                st.session_state.ambulance_requests.append(request)

                st.success("Demo request recorded.")
                st.code(request_id)

# ---------------- DASHBOARD ----------------

elif menu == "Dashboard":

    st.header("📊 LifeLink AI Dashboard")

    col1, col2, col3 = st.columns(3)

    col1.metric("Patient Records", len(st.session_state.patients))
    col2.metric("Ambulance Requests", len(st.session_state.ambulance_requests))
    col3.metric("Demo Hospitals", len(hospitals))

    st.subheader("Patient Records")

    if st.session_state.patients:
        st.dataframe(
            pd.DataFrame(st.session_state.patients),
            use_container_width=True
        )
    else:
        st.info("No patient records in this session.")

    st.subheader("Ambulance Request Records")

    if st.session_state.ambulance_requests:
        st.dataframe(
            pd.DataFrame(st.session_state.ambulance_requests),
            use_container_width=True
        )
    else:
        st.info("No ambulance requests in this session.")

    st.caption(
        "Demo records are stored temporarily in the current app session. "
        "They are not a secure permanent medical record system."
    )

# ---------------- ABOUT ----------------

elif menu == "About":

    st.header("About LifeLink AI")

    st.write("""
    LifeLink AI is an educational prototype demonstrating a possible
    digital workflow for emergency information collection and coordination.

    Project: LifeLink AI

    Team: NextGen Mindz

    Concept:
    AI-assisted emergency ambulance and hospital coordination.
    """)

    st.subheader("Future Development")

    st.write("• Secure database integration")
    st.write("• Verified hospital directory")
    st.write("• Real-time location integration")
    st.write("• Authorised emergency service integration")
    st.write("• Privacy and security improvements")

    st.info(
        "The current version uses demonstration data and does not connect "
        "to real emergency services."
    )

# ---------------- FOOTER ----------------

st.divider()
st.caption("LifeLink AI | NextGen Mindz | Educational Prototype")
