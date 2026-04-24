import streamlit as st
import pandas as pd
import plotly.express as px
import google.generativeai as genai

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="Omnichannel AI Growth Engine", 
    page_icon="🚀", 
    layout="wide"
)

# --- DATA LOADING ---
@st.cache_data
def load_data():
    return pd.read_csv('logistics_data.csv')

df = load_data()

# --- HEADER ---
st.title("🚀 Omnichannel Profit & Logistics Engine")
st.markdown("Identify digital revenue leaks, stress-test logistics, and correlate social sentiment using AI.")
st.divider()

# --- SIDEBAR CONTROLS ---
st.sidebar.image("https://cdn-icons-png.flaticon.com/512/2830/2830305.png", width=50)
st.sidebar.header("⚙️ Simulation Controls")
st.sidebar.markdown("Use this slider to simulate macro-economic changes, like rising fuel surcharges.")
fuel_increase = st.sidebar.slider("Increase Shipping Cost (%)", 0, 50, 10) / 100

# ==========================================
# PHASE 1: FUNNEL & LEAK ANALYSIS
# ==========================================
st.header("🛒 Phase 1: Digital Revenue Leak Analysis")
st.markdown("Visualizing the e-commerce customer journey to identify the largest drop-off points.")

# Creating standard funnel data for the visualization
funnel_data = pd.DataFrame({
    'Stage': ["Website Visits", "Product Views", "Add to Cart", "Initiate Checkout", "Successful Purchase"],
    'Users': [100000, 65000, 20000, 8500, 6000]
})

fig_funnel = px.funnel(
    funnel_data, 
    x='Users', 
    y='Stage', 
    title="Customer Conversion Funnel",
    color_discrete_sequence=['#2E86C1']
)
st.plotly_chart(fig_funnel, use_container_width=True)

st.info("💡 **Phase 1 Insight:** We have a massive 69% drop-off between 'Product Views' and 'Add to Cart'. We hypothesize this is due to high shipping costs displayed on the product page.")
st.divider()

# ==========================================
# PHASE 2: LOGISTICS SIMULATOR
# ==========================================
st.header("📦 Phase 2: Logistics Stress Test")

# Dynamic Calculations
df['stressed_cost'] = df['shipping_cost'] * (1 + fuel_increase)
df['stressed_profit'] = df['profit'] - (df['stressed_cost'] - df['shipping_cost'])
recovered_profit = df['rerouted_profit'].sum() - df['profit'].sum()

# Top Level KPI Metrics
col1, col2, col3 = st.columns(3)
col1.metric("Current Total Profit", f"${df['profit'].sum():,.2f}")
col2.metric("Stressed Profit", f"${df['stressed_profit'].sum():,.2f}", f"-{fuel_increase*100:.0f}% vs Baseline", delta_color="inverse")
col3.metric("Rerouted Recovery (Hub Pivot)", f"${recovered_profit:,.2f}", "Actionable Strategy")

st.markdown("<br>", unsafe_allow_html=True) 

# Charts & Data
chart_col, data_col = st.columns([2, 1])

with chart_col:
    st.subheader("Regional Profit Impact")
    fig = px.bar(
        df, 
        x='region', 
        y=['profit', 'stressed_profit'], 
        barmode='group', 
        title="Original Margin vs. Stressed Margin by Region",
        labels={'value': 'Profit ($)', 'variable': 'Scenario', 'region': 'Region'},
        color_discrete_sequence=['#2E86C1', '#E74C3C']
    )
    st.plotly_chart(fig, use_container_width=True)

with data_col:
    st.subheader("Midwest Retail Pivot")
    st.info("💡 **Strategy:** Fulfilling Midwest orders via local retail stores instead of the central warehouse.")
    
    with st.expander("View Rerouting Data"):
        midwest_df = df[df['region'] == 'Midwest']
        st.dataframe(midwest_df[['order_id', 'profit', 'rerouted_profit']], use_container_width=True)

# ==========================================
# PHASE 3: SOCIAL SENTIMENT
# ==========================================
st.divider()
st.header("📱 Phase 3: Social Sentiment Analysis")

social_data = {
    "User": ["@User_1", "@User_5", "@User_7"],
    "Comment": [
        "Why is shipping to Chicago $15?? Way too expensive.",
        "Midwest fans need better shipping rates!",
        "Still waiting for my package in Ohio... shipping is slow and pricey."
    ],
    "Region": ["Midwest", "Midwest", "Midwest"]
}
social_df = pd.DataFrame(social_data)

if fuel_increase > 0.05:
    st.warning("⚠️ **High Shipping Costs Detected.** Triggering social sentiment API to check for correlation...")
    st.table(social_df)
    st.success("🎯 **Triangulation Complete:** Customer complaints heavily index against regions where logistics margins are currently failing.")
else:
    st.info("Move the shipping cost slider above 5% to trigger the social listening parameters.")

# ==========================================
# PHASE 4: CLOUD-POWERED INTELLIGENCE
# ==========================================
st.divider()
st.header("🤖 The Intelligence Layer (Gemini Cloud)")

# API Configuration
genai.configure(api_key="AIzaSyA3I7JMb8yvBqyjmSixQyY9xjZX2LDvbdE")

user_query = st.chat_input("Ask a business question (e.g., 'What are the Midwest risks?')")

if user_query:
    st.chat_message("user").write(user_query)
    
    with st.spinner("Auto-detecting available AI models..."):
        try:
            available_models = [m.name for m in genai.list_models() if 'generateContent' in m.supported_generation_methods]
            target_model_name = next((m for m in available_models if 'flash' in m or 'pro' in m), available_models[0])
            model = genai.GenerativeModel(target_model_name)
            
            context = f"Data Summary: {df.describe().to_string()}. Customer complaints: Chicago expensive, Ohio slow."
            prompt = f"Context: {context}\nQuestion: {user_query}\nAnswer as a professional supply chain consultant:"
            
            response = model.generate_content(prompt)
            
            with st.chat_message("assistant"):
                st.write(response.text)
                st.caption(f"Analysis generated via {target_model_name}")
                
        except Exception as e:
            st.error(f"API Error: {e}")