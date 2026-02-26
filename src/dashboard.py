import streamlit as st
import pandas as pd
from src.agent import WaterIntakeAgent
from src.database import log_intake, get_intake_history


if "tracker_started" not in st.session_state:
    st.session_state.tracker_started = False

if "user_id" not in st.session_state:
    st.session_state.user_id = ""

if "last_analysis" not in st.session_state:
    st.session_state.last_analysis = ""


agent = WaterIntakeAgent()



if not st.session_state.tracker_started:
    st.title("💧 Water Tracker")

    st.markdown("""
    Track your daily hydration with the help of an AI assistant.  
    Log your intake, get smart feedback, and stay healthy 
    """)

    st.session_state.user_id = st.text_input("Enter your User ID")

    if st.button("Start Tracking"):
        if st.session_state.user_id.strip() == "":
            st.warning("Please enter a User ID")
        else:
            st.session_state.tracker_started = True
            st.rerun()



else:
    st.title("💦 Daily Water Intake Tracker")

    st.write(f"👤 User: **{st.session_state.user_id}**")

    st.divider()

 
    st.subheader("Log Water Intake")

    intake_ml = st.number_input(
        "Enter water intake (ml)",
        min_value=0,
        max_value=5000,
        step=100
    )

    if st.button("Log Intake"):
        log_intake(st.session_state.user_id, intake_ml)

      
        st.session_state.last_analysis = agent.analyze_intake(intake_ml)

        st.success("Water intake logged successfully!")

   
    if st.session_state.last_analysis:
        st.subheader("Hydration Feedback")
        st.info(st.session_state.last_analysis)

    st.divider()

   
    st.subheader("Intake History")

    history = get_intake_history(st.session_state.user_id)

    if history:
        df = pd.DataFrame(history, columns=["Intake (ml)", "Date"])
        df["Date"] = pd.to_datetime(df["Date"])

        st.dataframe(df, use_container_width=True)
        st.line_chart(df.set_index("Date")["Intake (ml)"])
    else:
        st.warning("No intake history found.")

    st.divider()


    if st.button("Reset Tracker"):
        st.session_state.tracker_started = False
        st.session_state.user_id = ""
        st.session_state.last_analysis = ""
        st.rerun()