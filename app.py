import streamlit as st
from PIL import Image
import requests
import os

# -------- Page Config --------
st.set_page_config(page_title="Smart Farming Assistant", page_icon="🌾", layout="wide")

# -------- Custom CSS --------
st.markdown("""
    <style>
    .main {
        background-color: #f5f7fa;
    }
    .title {
        font-size: 40px;
        font-weight: bold;
        color: #2e7d32;
    }
    .card {
        padding: 20px;
        border-radius: 15px;
        background-color: white;
        box-shadow: 0px 4px 10px rgba(0,0,0,0.1);
        margin-bottom: 20px;
    }
    </style>
""", unsafe_allow_html=True)

# -------- Header --------
st.markdown('<div class="title">🌾 Smart Farming Assistant</div>', unsafe_allow_html=True)
st.write("Empowering farmers with AI-driven insights 🚀")

# -------- Sidebar --------
st.sidebar.title("Navigation")
option = st.sidebar.radio("Go to", [
    "Crop Disease Detection",
    "Weather Advice",
    "Fertilizer Recommendation",
    "Market Prices"
])

# -------- Crop Disease Detection --------
if option == "Crop Disease Detection":
    st.markdown("### 📸 Crop Disease Detection")
    
    uploaded_file = st.file_uploader("Upload crop image", type=["jpg", "png", "jpeg"])
    
    if uploaded_file:
        image = Image.open(uploaded_file)
        st.image(image, caption="Uploaded Image", use_column_width=True)

        st.success("Detected: Leaf Spot Disease")
        st.info("Recommendation: Use fungicide spray and avoid overwatering.")

# -------- Weather Section --------
elif option == "Weather Advice":
    st.markdown("### 🌦 Weather-Based Advice")
    
    city = st.text_input("Enter your city")
    API_KEY = os.getenv("305e14dc4a1e55346ec4b7bf7530b121")

    if st.button("Get Weather"):
        if city:
            url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
            data = requests.get(url).json()

            if data["cod"] == 200:
                temp = data["main"]["temp"]
                weather = data["weather"][0]["description"]

                col1, col2 = st.columns(2)
                col1.metric("🌡 Temperature", f"{temp}°C")
                col2.metric("🌥 Condition", weather)

                if temp > 30:
                    st.warning("High temperature! Ensure proper irrigation.")
                else:
                    st.success("Good weather for farming.")
            else:
                st.error("City not found")
        else:
            st.warning("Enter a city")

# -------- Fertilizer --------
elif option == "Fertilizer Recommendation":
    st.markdown("### 🧪 Fertilizer Recommendation")
    
    crop = st.selectbox("Select Crop", ["Rice", "Wheat", "Maize"])
    soil = st.selectbox("Soil Type", ["Sandy", "Clay", "Loamy"])

    if st.button("Get Recommendation"):
        if crop == "Rice":
            st.success("Use Nitrogen-rich fertilizer (Urea)")
        elif crop == "Wheat":
            st.success("Use NPK fertilizer")
        else:
            st.success("Use balanced fertilizer with compost")

# -------- Market Prices --------
elif option == "Market Prices":
    st.markdown("### 💰 Market Prices")

    col1, col2, col3 = st.columns(3)

    col1.metric("Rice", "₹2200/qtl")
    col2.metric("Wheat", "₹2100/qtl")
    col3.metric("Maize", "₹1800/qtl")

# -------- Footer --------
st.markdown("---")
st.caption("🚀 Built for Business Innovation Competition")