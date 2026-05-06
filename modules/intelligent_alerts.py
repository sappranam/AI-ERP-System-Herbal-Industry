import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

def run():
        import pandas as pd

        st.header("Intelligent Alert System")

        uploaded_file = st.file_uploader(
            "Upload Inventory Dataset",
            type=["csv"]
        )

        if uploaded_file is not None:

            df = pd.read_csv(uploaded_file, encoding='ISO-8859-1')

            st.subheader("Dataset Preview")
            st.dataframe(df.head())

            st.subheader("Generated AI Alerts")

            alerts = []

            stock_column = None

            possible_stock_cols = [
                "Stock",
                "Inventory",
                "Quantity",
                "UnitsInStock"
            ]

            for col in possible_stock_cols:
                if col in df.columns:
                    stock_column = col
                    break

            if stock_column:

                for i in range(len(df)):

                    stock = df[stock_column].iloc[i]

                    if stock < 5:
                        alerts.append(
                            f"Low Stock Alert: Row {i} stock critically low ({stock})"
                        )

                    elif stock > 200:
                        alerts.append(
                            f"Overstock Alert: Row {i} has excess inventory ({stock})"
                        )

            sales_column = None

            possible_sales_cols = [
                "Sales",
                "Revenue"
            ]

            for col in possible_sales_cols:
                if col in df.columns:
                    sales_column = col
                    break

            if sales_column:

                avg_sales = df[sales_column].mean()

                for i in range(len(df)):

                    sales = df[sales_column].iloc[i]

                    if sales > avg_sales * 2:
                        alerts.append(
                            f"Demand Surge Alert: Row {i} sales unusually high"
                        )

                    elif sales < avg_sales * 0.3:
                        alerts.append(
                            f"Sales Drop Alert: Row {i} sales unusually low"
                        )

            if len(alerts) == 0:
                st.success("No critical alerts detected")

            else:

                for alert in alerts:

                    if "Low Stock" in alert:
                        st.error(alert)

                    elif "Overstock" in alert:
                        st.warning(alert)

                    else:
                        st.info(alert)

            st.success("AI Alert System Completed")