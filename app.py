import streamlit as st
import pandas as pd
import time
from datetime import datetime
from simulate import generate_simulated_data
from model_predict import predict

# Set page configuration
st.set_page_config(
    page_title="MedMonitor AI",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for enhanced dark theme
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
    @import url('https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.2/css/all.min.css');

    .stApp {
        background-color: #0d1117;
        color: #ffffff;
        font-family: 'Inter', sans-serif;
    }
    
    .main {
        background-color: #161b22;
        border-radius: 12px;
        padding: 25px;
        margin: 15px;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.5);
        border: 1px solid #21262d;
    }
    
    .stButton>button {
        background: linear-gradient(135deg, #238636 0%, #2ea043 100%);
        color: white;
        border: none;
        border-radius: 8px;
        font-weight: 600;
        padding: 12px 24px;
        transition: all 0.3s ease;
        box-shadow: 0 2px 8px rgba(35, 134, 54, 0.3);
    }
    
    .stButton>button:hover {
        background: linear-gradient(135deg, #2ea043 0%, #238636 100%);
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(35, 134, 54, 0.4);
    }
    
    .warning-box {
        background: linear-gradient(135deg, #da3633 0%, #f85149 100%);
        padding: 20px;
        border-radius: 10px;
        color: white;
        font-size: 18px;
        font-weight: 600;
        margin-bottom: 20px;
        text-align: center;
        border: 1px solid #f85149;
        box-shadow: 0 4px 12px rgba(248, 81, 73, 0.3);
        animation: pulse 2s infinite;
    }
    
    .stable-box {
        background: linear-gradient(135deg, #238636 0%, #2ea043 100%);
        padding: 20px;
        border-radius: 10px;
        color: white;
        font-size: 18px;
        font-weight: 600;
        margin-bottom: 20px;
        text-align: center;
        border: 1px solid #2ea043;
        box-shadow: 0 4px 12px rgba(46, 160, 67, 0.3);
    }
    
    .welcome-box {
        background: linear-gradient(135deg, #1f2937 0%, #374151 100%);
        padding: 25px;
        border-radius: 12px;
        color: white;
        font-size: 24px;
        font-weight: 700;
        margin-bottom: 25px;
        text-align: center;
        border: 1px solid #4b5563;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.3);
        animation: fadeIn 0.5s ease-in;
    }
    
    h1, h2, h3 {
        color: #f0f6fc;
        font-weight: 600;
        margin-bottom: 15px;
    }
    
    .stDataFrame {
        background-color: #0d1117;
        border-radius: 10px;
        overflow: hidden;
        border: 1px solid #21262d;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.3);
    }
    
    .stDataFrame > div {
        background-color: #0d1117 !important;
    }
    
    .metrics-row {
        background-color: #161b22;
        padding: 20px;
        border-radius: 12px;
        margin: 15px 0;
        border: 1px solid #21262d;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.3);
    }
    
    .metric-card {
        background: linear-gradient(135deg, #21262d 0%, #30363d 100%);
        border-radius: 8px;
        padding: 15px;
        text-align: center;
        transition: all 0.2s ease;
        margin: 5px;
        border: 1px solid #30363d;
        box-shadow: 0 2px 6px rgba(0, 0, 0, 0.2);
        min-height: 80px;
        display: flex;
        flex-direction: column;
        justify-content: center;
    }
    
    .metric-card:hover {
        background: linear-gradient(135deg, #30363d 0%, #373e47 100%);
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3);
    }
    
    .metric-value {
        font-size: 1.6rem;
        font-weight: 600;
        color: #ffffff;
        margin-bottom: 4px;
    }
    
    .metric-label {
        font-size: 0.8rem;
        color: #8b949e;
        font-weight: 500;
        text-transform: uppercase;
        letter-spacing: 0.3px;
    }
    
    .stTextInput>div>div>input {
        background-color: #21262d;
        border: 1px solid #30363d;
        border-radius: 8px;
        color: white;
        padding: 12px;
        transition: all 0.3s ease;
    }
    
    .stTextInput>div>div>input:focus {
        border-color: #58a6ff;
        box-shadow: 0 0 0 3px rgba(88, 166, 255, 0.2);
    }
    
    .stTextInput>div>div>input::placeholder {
        color: #6e7681;
    }
    
    .login-container {
        max-width: 420px;
        margin: 50px auto;
        background: linear-gradient(135deg, #161b22 0%, #21262d 100%);
        border-radius: 12px;
        padding: 35px;
        border: 1px solid #30363d;
        box-shadow: 0 8px 25px rgba(0, 0, 0, 0.4);
        animation: slideUp 0.5s ease-in;
    }
    
    .status-online {
        color: #2ea043;
        font-weight: 600;
        font-size: 14px;
        display: flex;
        align-items: center;
        gap: 5px;
    }
    
    .status-alert {
        color: #f85149;
        font-weight: 600;
    }
    
    .block-container {
        padding-top: 1rem;
        padding-bottom: 1rem;
    }
    
    .element-container {
        margin-bottom: 0.5rem;
    }
    
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    .stDeployButton {visibility: hidden;}
    
    ::-webkit-scrollbar {
        width: 8px;
    }
    
    ::-webkit-scrollbar-track {
        background: #161b22;
    }
    
    ::-webkit-scrollbar-thumb {
        background: #30363d;
        border-radius: 4px;
    }
    
    ::-webkit-scrollbar-thumb:hover {
        background: #484f58;
    }
    
    @keyframes pulse {
        0% { box-shadow: 0 0 0 0 rgba(248, 81, 73, 0.4); }
        70% { box-shadow: 0 0 0 10px rgba(248, 81, 73, 0); }
        100% { box-shadow: 0 0 0 0 rgba(248, 81, 73, 0); }
    }
    
    @keyframes fadeIn {
        from { opacity: 0; }
        to { opacity: 1; }
    }
    
    @keyframes slideUp {
        from { transform: translateY(20px); opacity: 0; }
        to { transform: translateY(0); opacity: 1; }
    }
    </style>
    """,
    unsafe_allow_html=True
)

# Initialize session state
if "authenticated" not in st.session_state:
    st.session_state["authenticated"] = False
if "auto_refresh" not in st.session_state:
    st.session_state["auto_refresh"] = True
if "metrics_mode" not in st.session_state:
    st.session_state["metrics_mode"] = "All Patients"

# Authentication function
def check_credentials(username, password):
    return username == "admin" and password == "admin1234"

# Sidebar
with st.sidebar:
    st.markdown(
        '<div style="text-align: center; margin-bottom: 20px;"><i class="fas fa-heartbeat fa-2x"></i><h3>MedMonitor AI</h3></div>',
        unsafe_allow_html=True
    )
    if st.session_state["authenticated"]:
        st.markdown("### Settings")
        st.session_state["auto_refresh"] = st.checkbox("Auto-Refresh (15 min)", value=st.session_state["auto_refresh"])
        st.session_state["metrics_mode"] = st.selectbox(
            "Metrics Scope",
            ["All Patients", "Top 10 Patients (by Systolic BP)"],
            index=0 if st.session_state["metrics_mode"] == "All Patients" else 1
        )
        if st.button("Logout", key="logout_button"):
            st.session_state["authenticated"] = False
            st.session_state.pop("df", None)
            st.session_state.pop("last_update", None)
            st.rerun()

# Authentication UI
if not st.session_state["authenticated"]:
    st.markdown(
        '<div class="welcome-box"><i class="fas fa-heartbeat"></i> MedMonitor AI</div>',
        unsafe_allow_html=True
    )
    
    st.markdown('<div class="login-container">', unsafe_allow_html=True)
    st.markdown("### <i class='fas fa-lock'></i> Secure Login", unsafe_allow_html=True)
    
    username = st.text_input("Username", placeholder="Enter username")
    password = st.text_input("Password", type="password", placeholder="Enter password")
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("Login", use_container_width=True, key="login_button"):
            if check_credentials(username, password):
                st.session_state["authenticated"] = True
                st.success("Login successful!")
                time.sleep(1)
                st.rerun()
            else:
                st.error("Invalid credentials")
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown(
        """
        <div style="text-align: center; margin-top: 30px; color: #adb5bd;">
            <small>Demo: admin / admin1234</small>
        </div>
        """,
        unsafe_allow_html=True
    )
else:
    # Main app content
    st.markdown(
        '<div class="welcome-box"><i class="fas fa-heartbeat"></i> MedMonitor AI - Patient Monitoring System</div>',
        unsafe_allow_html=True
    )

    # Header
    col1, col2, col3 = st.columns([3, 1, 1])
    with col1:
        st.markdown("<h1><i class='fas fa-user-md'></i> Patient Dashboard</h1>", unsafe_allow_html=True)
    with col2:
        st.markdown('<div class="status-online"><i class="fas fa-circle"></i> System Online</div>', unsafe_allow_html=True)
    with col3:
        if st.button("Refresh Data", key="refresh_button"):
            st.session_state["df"] = generate_simulated_data()
            st.session_state["last_update"] = time.time()
            st.success("Data refreshed!")
            st.rerun()

    # Load or generate data
    if "df" not in st.session_state:
        st.session_state["df"] = generate_simulated_data()
        st.session_state["last_update"] = time.time()

    df = st.session_state["df"]
    df["Alert_Flag"] = predict(df)

    # Filter display columns
    base_columns = ['Patient_ID', 'Age']
    data_columns = ['Systolic_BP', 'Diastolic_BP', 'Heart_Rate', 'Respiratory_Rate', 'SpO2', 'Body_Temperature', 'Systolic_BP_7d_avg', 'Medication_7d_rate', 'Alert_Flag']
    
    available_columns = base_columns.copy()
    for col in data_columns:
        if col in df.columns and not df[col].isna().all():
            available_columns.append(col)
    
    df_display = df[available_columns]
    alert_df = df[df["Alert_Flag"] == 1][available_columns] if 'Alert_Flag' in available_columns else pd.DataFrame()

    # Alert system
    if alert_df.empty:
        st.markdown(
            '<div class="stable-box"><i class="fas fa-check-circle"></i> All patients are stable</div>',
            unsafe_allow_html=True
        )
    else:
        st.markdown(
            f'<div class="warning-box"><i class="fas fa-exclamation-triangle"></i> ALERT: {len(alert_df)} Patient{"s" if len(alert_df) > 1 else ""} Need Attention</div>',
            unsafe_allow_html=True
        )
        
        st.markdown("<h2><i class='fas fa-bell'></i> Patients Needing Attention</h2>", unsafe_allow_html=True)
        st.dataframe(
            alert_df,
            use_container_width=True,
            height=200
        )

    # Simple stats
    total_patients = len(df)
    critical_patients = len(df[df["Alert_Flag"] == 1]) if 'Alert_Flag' in df.columns else 0
    last_update_time = datetime.fromtimestamp(st.session_state["last_update"]).strftime("%I:%M:%S %p %Z")
    
    st.markdown('<div class="metrics-row">', unsafe_allow_html=True)
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown(
            f'''
            <div class="metric-card">
                <div class="metric-value">{total_patients}</div>
                <div class="metric-label">Total Patients</div>
            </div>
            ''', unsafe_allow_html=True
        )
    
    with col2:
        st.markdown(
            f'''
            <div class="metric-card">
                <div class="metric-value">{critical_patients}</div>
                <div class="metric-label">Critical</div>
            </div>
            ''', unsafe_allow_html=True
        )
    
    with col3:
        st.markdown(
            f'''
            <div class="metric-card">
                <div class="metric-value">{last_update_time}</div>
                <div class="metric-label">Last Update</div>
            </div>
            ''', unsafe_allow_html=True
        )
    
    st.markdown('</div>', unsafe_allow_html=True)

    # Main patient table
    st.markdown("<h2><i class='fas fa-table'></i> All Patients</h2>", unsafe_allow_html=True)
    st.dataframe(df_display, use_container_width=True, height=400)

    # Health metrics
    st.markdown("<h2><i class='fas fa-chart-line'></i> Health Metrics (Averages)</h2>", unsafe_allow_html=True)
    
    metrics_columns = ['Systolic_BP', 'Diastolic_BP', 'Heart_Rate', 'SpO2', 'Body_Temperature']
    
    # Select data based on metrics mode
    metrics_df = df if st.session_state["metrics_mode"] == "All Patients" else df.nlargest(10, 'Systolic_BP')
    
    available_metrics = []
    for col in metrics_columns:
        if col in df.columns and not df[col].isna().all():
            available_metrics.append((col, metrics_df[col].mean().round(2)))
    
    if available_metrics:
        st.markdown('<div class="metrics-row">', unsafe_allow_html=True)
        cols = st.columns(len(available_metrics))
        
        metric_labels = {
            'Systolic_BP': 'Systolic BP (mmHg)',
            'Diastolic_BP': 'Diastolic BP (mmHg)',
            'Heart_Rate': 'Heart Rate (bpm)',
            'SpO2': 'SpO2 Level (%)',
            'Body_Temperature': 'Temperature (°C)'
        }
        
        for i, (metric, value) in enumerate(available_metrics):
            with cols[i]:
                label = metric_labels.get(metric, metric)
                st.markdown(
                    f'''
                    <div class="metric-card">
                        <div class="metric-value">{value}</div>
                        <div class="metric-label">{label}</div>
                    </div>
                    ''', unsafe_allow_html=True
                )
        
        st.markdown('</div>', unsafe_allow_html=True)
    else:
        st.info("No health metrics available")

    # Auto-refresh
    if st.session_state["auto_refresh"] and time.time() - st.session_state["last_update"] > 900:
        st.session_state["df"] = generate_simulated_data()
        st.session_state["last_update"] = time.time()
        st.rerun()