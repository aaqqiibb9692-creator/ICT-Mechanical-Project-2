import streamlit as st
import pandas as pd

# ---------------------------
# PAGE CONFIGURATION
# ---------------------------
st.set_page_config(
    page_title="Mechanical Engineering Toolkit",
    page_icon="⚙️",
    layout="wide"
)

# ---------------------------
# CUSTOM CSS
# ---------------------------
st.markdown("""
<style>
.main {
    background-color: #0f172a;
}

.title-style {
    font-size: 42px;
    font-weight: bold;
    color: #38bdf8;
    text-align: center;
}

.subtitle-style {
    font-size: 20px;
    color: #cbd5e1;
    text-align: center;
}

.info-box {
    background-color: #1e293b;
    padding: 15px;
    border-radius: 15px;
    color: white;
    border: 2px solid #38bdf8;
}

.metric-card {
    background-color: #111827;
    padding: 20px;
    border-radius: 20px;
    text-align: center;
    border: 1px solid #38bdf8;
    box-shadow: 0px 0px 10px rgba(56,189,248,0.5);
}

.footer {
    text-align: center;
    color: gray;
    margin-top: 40px;
}
</style>
""", unsafe_allow_html=True)

# ---------------------------
# HEADER
# ---------------------------
st.markdown('<p class="title-style">⚙️ Mechanical Engineering Toolkit</p>', unsafe_allow_html=True)

st.markdown(
    '<p class="subtitle-style">Advanced Unit Converter & Material Density Checker</p>',
    unsafe_allow_html=True
)

st.markdown("---")

# ---------------------------
# STUDENT INFO
# ---------------------------
col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div class="info-box">
    <h3>👨‍🎓 Student Name</h3>
    <h2>Muhammad aqib</h2>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="info-box">
    <h3>🆔 Roll Number</h3>
    <h2>25-ME-103</h2>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# ---------------------------
# SIDEBAR
# ---------------------------
st.sidebar.title("🔧 Navigation")

section = st.sidebar.radio(
    "Select Tool",
    [
        "Length Converter",
        "Force Converter",
        "Pressure Converter",
        "Temperature Converter",
        "Material Density Checker"
    ]
)

# ---------------------------
# LENGTH CONVERTER
# ---------------------------
if section == "Length Converter":

    st.header("📏 Length Converter")

    value = st.number_input("Enter Length in Meters", min_value=0.0, value=1.0)

    cm = value * 100
    mm = value * 1000
    inch = value * 39.3701
    feet = value * 3.28084

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Centimeters", f"{cm:.2f} cm")
    c2.metric("Millimeters", f"{mm:.2f} mm")
    c3.metric("Inches", f"{inch:.2f} in")
    c4.metric("Feet", f"{feet:.2f} ft")

# ---------------------------
# FORCE CONVERTER
# ---------------------------
elif section == "Force Converter":

    st.header("💪 Force Converter")

    value = st.number_input("Enter Force in Newton", min_value=0.0, value=1.0)

    kn = value / 1000
    lbf = value * 0.224809
    dyne = value * 100000

    c1, c2, c3 = st.columns(3)

    c1.metric("Kilonewton", f"{kn:.4f} kN")
    c2.metric("Pound Force", f"{lbf:.4f} lbf")
    c3.metric("Dyne", f"{dyne:.2f} dyne")

# ---------------------------
# PRESSURE CONVERTER
# ---------------------------
elif section == "Pressure Converter":

    st.header("🧪 Pressure Converter")

    value = st.number_input("Enter Pressure in Pascal", min_value=0.0, value=1.0)

    kpa = value / 1000
    bar = value / 100000
    atm = value / 101325

    c1, c2, c3 = st.columns(3)

    c1.metric("kPa", f"{kpa:.4f}")
    c2.metric("Bar", f"{bar:.6f}")
    c3.metric("Atmosphere", f"{atm:.6f}")

# ---------------------------
# TEMPERATURE CONVERTER
# ---------------------------
elif section == "Temperature Converter":

    st.header("🌡️ Temperature Converter")

    celsius = st.number_input("Enter Temperature in Celsius", value=25.0)

    fahrenheit = (celsius * 9/5) + 32
    kelvin = celsius + 273.15

    c1, c2 = st.columns(2)

    c1.metric("Fahrenheit", f"{fahrenheit:.2f} °F")
    c2.metric("Kelvin", f"{kelvin:.2f} K")

# ---------------------------
# MATERIAL DENSITY CHECKER
# ---------------------------
elif section == "Material Density Checker":

    st.header("🧱 Material Density Checker")

    materials = {
        "Steel": 7850,
        "Aluminum": 2700,
        "Copper": 8960,
        "Titanium": 4500,
        "Brass": 8500,
        "Concrete": 2400,
        "Wood": 700
    }

    material = st.selectbox("Select Material", list(materials.keys()))

    density = materials[material]

    st.success(f"Density of {material} = {density} kg/m³")

    volume = st.slider("Select Volume (m³)", 0.1, 10.0, 1.0)

    mass = density * volume

    st.metric("Calculated Mass", f"{mass:.2f} kg")

    # Table
    st.subheader("📊 Material Density Table")

    df = pd.DataFrame({
        "Material": list(materials.keys()),
        "Density (kg/m³)": list(materials.values())
    })

    st.dataframe(df, use_container_width=True)

# ---------------------------
# FOOTER
# ---------------------------
st.markdown("""
<div class="footer">
⚡ Developed with Streamlit Cloud & GitHub <br>
Mechanical Engineering Mini Project
</div>
""", unsafe_allow_html=True)
