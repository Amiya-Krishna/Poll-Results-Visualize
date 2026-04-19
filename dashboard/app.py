import streamlit as st
import sys
import os
import time

from src.data_loader import load_data
from src.transformer import clean_data
from src.analytics import get_kpis
from src.visualization import tool_chart, rating_chart

from fpdf import FPDF
from streamlit_autorefresh import st_autorefresh

# ---------------- CONFIG ----------------
st.set_page_config(
    page_title="Poll Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)

# ---------------- CUSTOM CSS (DARK THEME) ----------------
st.markdown("""
<style>
    .main {
        background-color: #0e1117;
        color: #ffffff;
    }

    .stMetric {
        background-color: #1c1f26;
        padding: 15px;
        border-radius: 12px;
    }

    h1, h2, h3 {
        color: #00ffcc;
    }

    .stDataFrame {
        border-radius: 10px;
    }
</style>
""", unsafe_allow_html=True)

# ---------------- LOGIN SYSTEM ----------------
def login():
    st.sidebar.title("🔐 Login")

    user = st.sidebar.text_input("Username")
    pwd = st.sidebar.text_input("Password", type="password")

    if user == "admin" and pwd == "admin123":
        return True
    return False

if not login():
    st.warning("Please login to access dashboard")
    st.stop()

# ---------------- AUTO REFRESH ----------------
st_autorefresh(interval=10000, key="refresh")

# ---------------- PATH FIX ----------------
ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(ROOT_DIR)

# ---------------- LOAD DATA ----------------
df = load_data()
df = clean_data(df)

if df is None:
    st.error("❌ Data loading failed")
    st.stop()

# ---------------- KPI CALCULATION ----------------
kpis = get_kpis(df)

# ---------------- ANIMATED KPI ----------------
def animated_metric(label, value):
    placeholder = st.empty()
    value = int(value) if value == value else 0

    for i in range(0, value + 1, max(1, value // 20)):
        placeholder.metric(label, i)
        time.sleep(0.02)

# ---------------- HEADER ----------------
st.markdown("# 📊 Poll Results Analytics Dashboard")
st.markdown("### Real-time insights from survey data")
st.divider()

# ---------------- SIDEBAR FILTER ----------------
st.sidebar.title("🎛 Filters")

if "Preferred Tool" in df.columns:
    tools = st.sidebar.multiselect(
        "Select Tools",
        df["Preferred Tool"].unique(),
        default=df["Preferred Tool"].unique()
    )
    df = df[df["Preferred Tool"].isin(tools)]

# ---------------- KPI SECTION ----------------
col1, col2, col3 = st.columns(3)

with col1:
    animated_metric("Total Responses", kpis["total"])

with col2:
    st.metric("Average Rating", round(kpis["avg_rating"], 2))

with col3:
    st.metric("Top Tool", kpis["top_tool"])

st.divider()

# ---------------- VISUALIZATION ----------------
st.markdown("## 📈 Visual Insights")

col1, col2 = st.columns(2)

with col1:
    st.markdown("### Tool Distribution")
    fig1 = tool_chart(df)
    st.plotly_chart(fig1, use_container_width=True)

with col2:
    st.markdown("### Satisfaction Distribution")
    fig2 = rating_chart(df)
    st.plotly_chart(fig2, use_container_width=True)

st.divider()

# ---------------- PDF REPORT ----------------
def generate_pdf(df):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)

    pdf.cell(200, 10, txt="Poll Results Report", ln=True, align='C')
    pdf.ln(10)

    for col in df.columns:
        pdf.cell(200, 10, txt=str(col), ln=True)

    file_path = "outputs/report.pdf"
    pdf.output(file_path)
    return file_path

st.markdown("## 📄 Export Report")

if st.button("📥 Download PDF Report"):
    path = generate_pdf(df)
    with open(path, "rb") as f:
        st.download_button(
            "Download Ready PDF",
            f,
            file_name="poll_report.pdf"
        )

st.divider()

# ---------------- RAW DATA ----------------
with st.expander("📂 View Raw Data"):
    st.dataframe(df, use_container_width=True)

# ---------------- FOOTER ----------------
st.markdown("""
---
💡 Built with Python + Streamlit | Industry-Level Analytics Project
""")