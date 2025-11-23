import streamlit as st

# -------------------------------
# PAGE CONFIG
# -------------------------------
st.set_page_config(
    page_title="AI-Based Lead Scoring & CLV Predictor",
    page_icon="💼",
    layout="wide"
)

# -------------------------------
# HEADER
# -------------------------------
st.markdown("""
    <h1 style='text-align: center; color: #2E86C1;'>AI-Driven Lead Scoring & Customer Lifetime Value Predictor</h1>
    <p style='text-align: center; font-size:18px;'>
        A smart B2B marketing tool using AI logic to estimate Lead Quality and Customer Lifetime Value (CLV)
    </p>
""", unsafe_allow_html=True)

st.write("---")

# -------------------------------
# SIDEBAR INPUTS
# -------------------------------
st.sidebar.header("🔧 Input Parameters")

engagement = st.sidebar.slider("Engagement Score (0–100)", 0, 100, 50)
visits = st.sidebar.number_input("Website Visits per Month", 0, 200, 10)
purchase_value = st.sidebar.number_input("Average Purchase Value (₹)", 1000, 500000, 20000, step=500)
purchase_freq = st.sidebar.slider("Purchase Frequency (times per year)", 1, 12, 3)
retention_rate = st.sidebar.slider("Retention Rate (0.0 – 1.0)", 0.0, 1.0, 0.65)
past_purchase = st.sidebar.number_input("Past Purchase Amount (₹)", 0, 500000, 40000, step=1000)

discount_rate = 0.10  # Standard CLV discount factor

# -------------------------------
# LEAD SCORE LOGIC
# -------------------------------
if engagement > 70 and visits > 20:
    lead_score = "High"
elif engagement > 40 or visits > 10:
    lead_score = "Medium"
else:
    lead_score = "Low"

# -------------------------------
# CLV CALCULATION (REAL FORMULA)
# -------------------------------
try:
    clv = (purchase_value * purchase_freq * retention_rate) / (1 - retention_rate)
except ZeroDivisionError:
    clv = 0

clv = round(clv, 2)

# -------------------------------
# CARD COLORS FOR LEAD SCORE
# -------------------------------
lead_colors = {
    "High": "#2ECC71",
    "Medium": "#F4D03F",
    "Low": "#E74C3C"
}

# -------------------------------
# RESULT DASHBOARD
# -------------------------------
st.subheader("📊 Prediction Results")

col1, col2 = st.columns(2)

with col1:
    st.markdown(
        f"""
        <div style="padding:20px; border-radius:12px; background-color:{lead_colors[lead_score]}; color:white;">
            <h3 style="text-align:center;">Lead Score</h3>
            <h1 style="text-align:center;">{lead_score}</h1>
        </div>
        """,
        unsafe_allow_html=True
    )

with col2:
    st.markdown(
        f"""
        <div style="padding:20px; border-radius:12px; background-color:#3498DB; color:white;">
            <h3 style="text-align:center;">Customer Lifetime Value (CLV)</h3>
            <h1 style="text-align:center;">₹ {clv:,.2f}</h1>
        </div>
        """,
        unsafe_allow_html=True
    )

# -------------------------------
# RECOMMENDATION ENGINE
# -------------------------------
st.write(" ")

if lead_score == "High":
    reco = "Prioritize this client with personalized outreach and premium offers."
elif lead_score == "Medium":
    reco = "Nurture using targeted email campaigns and product demos."
else:
    reco = "Add to long-term nurturing pipeline with automated follow-ups."

st.markdown(
    f"""
    <div style="padding:20px; border-left:6px solid #5DADE2; background:#EBF5FB; border-radius:8px;">
        <h4>📌 Recommended Marketing Action</h4>
        <p style="font-size:17px;">{reco}</p>
    </div>
    """,
    unsafe_allow_html=True
)

st.write("---")

# -------------------------------
# FOOTER
# -------------------------------
st.markdown(
    "<p style='text-align:center; color:gray;'>Built for B2B Marketing Analytics • Streamlit App</p>",
    unsafe_allow_html=True
)
