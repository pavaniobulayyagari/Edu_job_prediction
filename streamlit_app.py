import streamlit as st
import pandas as pd
import auth
import profile_manager
import predict
import os

# Page Config
st.set_page_config(page_title="EduJob Predictor", layout="wide")

# 🎨 CUSTOM UI COLORS
st.markdown("""
<style>

/* Main background */
.stApp {
    background-color: #f4f6fb;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #1f4e79;
}

/* Buttons */
.stButton>button {
    background-color: #4CAF50;
    color: white;
    border-radius: 8px;
}

/* Button hover */
.stButton>button:hover {
    background-color: #45a049;
}

/* Headers */
h1, h2, h3 {
    color: #1f4e79;
}

</style>
""", unsafe_allow_html=True)

st.title("Edu Job Prediction System")


# Page Config
st.set_page_config(page_title="EduJob Predictor", layout="wide")

# ADD THIS LINE HERE
st.title("Edu Job Predictor System Loaded")

# Initialize Session State
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "username" not in st.session_state:
    st.session_state.username = ""


# Initialize Session State
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "username" not in st.session_state:
    st.session_state.username = ""

# --- SIDEBAR NAVIGATION ---
def logout():
    st.session_state.logged_in = False
    st.session_state.username = ""
    st.rerun()

if st.session_state.logged_in:
    st.sidebar.title(f"Welcome, {st.session_state.username}")
    page = st.sidebar.radio("Navigate", ["Dashboard", "Profile", "Job Prediction", "Logout"])
    if page == "Logout":
        logout()
else:
    page = st.sidebar.radio("Account", ["Login", "Register"])

# --- PAGES ---

if page == "Register":
    st.header("Create Account")
    reg_user = st.text_input("Username")
    reg_pass = st.text_input("Password", type="password")
    if st.button("Register"):
        if reg_user and reg_pass:
            success, msg = auth.register_user(reg_user, reg_pass)
            if success: st.success(msg)
            else: st.error(msg)
        else:
            st.warning("Please fill all fields")

elif page == "Login":
    st.header("Login")
    login_user = st.text_input("Username")
    login_pass = st.text_input("Password", type="password")
    if st.button("Login"):
        if auth.login_user(login_user, login_pass):
            st.session_state.logged_in = True
            st.session_state.username = login_user
            st.rerun()
        else:
            st.error("Invalid credentials")
            
elif page == "Dashboard" and st.session_state.logged_in:
    st.title("Student Dashboard")
    st.write(f"Hello **{st.session_state.username}**! Welcome to the Edu Job Prediction System.")

    st.subheader("Market Trends: Job Distribution")

    if os.path.exists("job_dataset.csv"):
        try:
            df = pd.read_csv("job_dataset.csv")
            job_counts = df['JobRole'].value_counts()
            st.bar_chart(job_counts)
        except:
            st.error("Dataset is empty or corrupted. Please add data to job_dataset.csv")
    else:
        st.error("job_dataset.csv file not found in the project folder.")

elif page == "Profile" and st.session_state.logged_in:
    st.header("User Profile")
    prof = profile_manager.get_profile(st.session_state.username)
    
    with st.form("profile_form"):
        name = st.text_input("Full Name", value=prof.get("name", ""))
        deg = st.selectbox("Degree", ["B.Tech", "B.Sc", "MBA"], index=0)
        spec = st.text_input("Specialization", value=prof.get("specialization", ""))
        cgpa = st.number_input("CGPA", min_value=0.0, max_value=10.0, value=float(prof.get("cgpa", 0.0)))
        
        if st.form_submit_button("Update Profile"):
            if name and spec:
                profile_manager.update_profile(st.session_state.username, name, deg, spec, cgpa)
                st.success("Profile Updated!")
            else:
                st.error("Fields cannot be empty")

elif page == "Job Prediction" and st.session_state.logged_in:
    st.header("AI Job Role Prediction")
    
    # Load unique values for dropdowns from dataset
    df = pd.read_csv("job_dataset.csv")
    degrees = df['Degree'].unique()
    specs = df['Specialization'].unique()
    
    col1, col2 = st.columns(2)
    with col1:
        u_deg = st.selectbox("Select Degree", degrees)
        u_spec = st.selectbox("Select Specialization", specs)
    with col2:
        u_cgpa = st.number_input("Enter CGPA", 0.0, 10.0, 7.5)
    
    if st.button("Predict Job"):
        result = predict.predict_job(u_deg, u_spec, u_cgpa)
        st.success(f"The predicted job role for you is: **{result}**")