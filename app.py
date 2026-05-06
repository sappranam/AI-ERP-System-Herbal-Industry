import streamlit as st
from modules.sales_analytics import run as sales_run
from modules.recommendation_engine import run as recommendation_run
from modules.invoice_ocr import run as ocr_run
from modules.demand_forecasting import run as forecasting_run
from modules.expiry_prediction import run as expiry_run
from modules.inventory_optimization import run as inventory_run
from modules.profit_optimization import run as profit_run
from modules.intelligent_alerts import run as alerts_run

st.set_page_config(
    page_title="AI ERP System",
    layout="wide"
)

st.title("AI-Based Intelligent ERP System for Herbal Industry")

st.sidebar.title("Navigation")

module = st.sidebar.radio(
    "Select Module",
    [
        "Dashboard",
        "Demand Forecasting",
        "Expiry Risk Prediction",
        "Inventory Optimization",
        "Profit Optimization",
        "OCR Invoice Processing",
        "Recommendation Engine",
        "Sales Analytics",
        "Intelligent Alert System"
    ]
)

if module == "Dashboard":

    st.header("ERP AI Dashboard")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Sales", "₹12.5L")
    col2.metric("Forecast Accuracy", "92%")
    col3.metric("Active Alerts", "18")
    col4.metric("Inventory Health", "Good")

    st.subheader("System Status")

    st.success("Demand Forecasting Active")
    st.success("Inventory Optimization Active")
    st.success("Recommendation Engine Active")
    st.success("OCR Invoice Processing Active")

elif module == "Demand Forecasting":
    forecasting_run()

elif module == "Expiry Risk Prediction":
    expiry_run()

elif module == "Inventory Optimization":
    inventory_run()

elif module == "Profit Optimization":
    profit_run()

elif module == "OCR Invoice Processing":
    ocr_run()

elif module == "Recommendation Engine":
    recommendation_run()

elif module == "Sales Analytics":
    sales_run()

elif module == "Intelligent Alert System":
    alerts_run()