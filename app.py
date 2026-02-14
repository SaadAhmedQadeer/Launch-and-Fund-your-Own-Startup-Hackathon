import streamlit as st
import pandas as pd
import google.generativeai as genai
from simulator import generate_robot_data
import time

# --- CONFIGURATION ---
# GET A FREE KEY HERE: https://aistudio.google.com/
GOOGLE_API_KEY = "YOUR_GEMINI_API_KEY" 
genai.configure(api_key=GOOGLE_API_KEY)

# --- AI ANALYSIS FUNCTION ---
def analyze_fleet_health(df):
    """Sends fleet data to Gemini for a strategic summary."""
    model = genai.GenerativeModel('gemini-pro')
    
    # Convert dataframe to a string prompt
    data_str = df.to_string(index=False)
    
    prompt = f"""
    You are an AI Supervisor for an autonomous robotics fleet. 
    Analyze the following telemetry data immediately:
    {data_str}
    
    1. Identify any robots in CRITICAL status.
    2. Recommend immediate actions (e.g., "Recall Robot-Beta immediately due to temp").
    3. Keep it brief and tactical.
    """
    
    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"AI Connection Error: {e}"

# --- UI LAYOUT ---
st.set_page_config(page_title="SimuGuard AI", layout="wide")

st.title("🤖 SimuGuard: Autonomous Fleet Overseer")
st.markdown("**Status:** Connected to Simulation Environment | **Host:** Vultr")

# Session state to hold data
if 'history' not in st.session_state:
    st.session_state.history = pd.DataFrame()

# Button to refresh simulation
if st.button('🔄 Sync Telemetry'):
    new_data = generate_robot_data()
    st.session_state.history = pd.concat([new_data, st.session_state.history]).head(20) # Keep last 20
    st.success("Telemetry Synced")

# Main Dashboard
col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("Live Telemetry Feed")
    if not st.session_state.history.empty:
        st.dataframe(st.session_state.history, use_container_width=True)
        
        # Visuals
        st.bar_chart(st.session_state.history.set_index('robot_id')['cpu_temp'])
    else:
        st.info("Click 'Sync Telemetry' to start the simulation.")

with col2:
    st.subheader("🧠 Gemini Commander Analysis")
    if not st.session_state.history.empty:
        # Get latest snapshot for AI
        latest_snapshot = st.session_state.history.head(3)
        if st.button("Generate AI Report"):
            with st.spinner("Gemini is analyzing fleet integrity..."):
                analysis = analyze_fleet_health(latest_snapshot)
                st.markdown(analysis)
    else:
        st.write("Waiting for data...")

st.markdown("---")
st.caption("Built for Launch & Fund Your Own Startup – Edition 1 | Powered by Gemini & Streamlit")