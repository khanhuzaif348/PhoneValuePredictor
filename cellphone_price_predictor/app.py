import streamlit as st
import pickle
import numpy as np

# Load Model
import joblib
scaler = joblib.load("scaler.pkl")   
try:
    model = joblib.load("mobile_range_model.pkl")
    st.success("Model loaded successfully!")
except Exception as e:
    st.error(f"Error loading model: {e}")
    st.stop()
# Page Configuration
st.set_page_config(
    page_title="Mobile Price Range Predictor",
    page_icon="📱",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
.main {
    background-color: #f5f7fa;
}
.stButton>button {
    width: 100%;
    background-color: #4CAF50;
    color: white;
    font-size: 18px;
    border-radius: 10px;
    height: 3em;
}
h1 {
    text-align: center;
    color: #1E3A8A;
}
</style>
""", unsafe_allow_html=True)

# Title
st.title("📱 Mobile Price Range Predictor")
st.markdown("### Predict the Price Category of a Mobile Phone")

st.divider()

# Input Columns
col1, col2, col3 = st.columns(3)

with col1:
    battery_power = st.number_input("Battery Power", min_value=500, max_value=3000, value=1500)
    blue = st.selectbox("Bluetooth", [0, 1])
    clock_speed = st.number_input("Clock Speed", min_value=0.5, max_value=3.5, value=2.0)
    dual_sim = st.selectbox("Dual SIM", [0, 1])
    fc = st.number_input("Front Camera MP", min_value=0, max_value=20, value=5)
    four_g = st.selectbox("4G Support", [0, 1])
    int_memory = st.number_input("Internal Memory (GB)", min_value=2, max_value=128, value=32)

with col2:
    m_dep = st.number_input("Mobile Depth", min_value=0.1, max_value=1.0, value=0.5)
    mobile_wt = st.number_input("Weight (grams)", min_value=80, max_value=250, value=150)
    n_cores = st.number_input("Number of Cores", min_value=1, max_value=8, value=4)
    pc = st.number_input("Primary Camera MP", min_value=0, max_value=30, value=12)
    px_height = st.number_input("Pixel Height", min_value=0, max_value=2000, value=800)
    px_width = st.number_input("Pixel Width", min_value=500, max_value=3000, value=1500)
    ram = st.number_input("RAM", min_value=256, max_value=8000, value=4000)

with col3:
    sc_h = st.number_input("Screen Height", min_value=5, max_value=20, value=12)
    sc_w = st.number_input("Screen Width", min_value=1, max_value=20, value=6)
    talk_time = st.number_input("Talk Time (hours)", min_value=2, max_value=30, value=10)
    three_g = st.selectbox("3G Support", [0, 1])
    touch_screen = st.selectbox("Touch Screen", [0, 1])
    wifi = st.selectbox("WiFi", [0, 1])

st.divider()

if st.button("🔍 Predict Price Range"):

    features = np.array([[
        battery_power, blue, clock_speed, dual_sim, fc,
        four_g, int_memory, m_dep, mobile_wt, n_cores,
        pc, px_height, px_width, ram,
        sc_h, sc_w, talk_time, three_g,
        touch_screen, wifi
    ]])
    features  = scaler.transform(features)
    prediction = model.predict(features)[0]

    price_ranges = {
        0: "Low Cost 📉",
        1: "Medium Cost 💰",
        2: "High Cost 💵",
        3: "Very High Cost 💎"
    }

    st.success(f"Predicted Mobile Price Range: **{price_ranges[prediction]}**")

    st.balloons()

# Footer
st.markdown("---")
st.markdown(
    "<center>Developed with ❤️ using Streamlit</center>",
    unsafe_allow_html=True
)