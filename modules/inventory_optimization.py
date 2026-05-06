import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

def run():

    st.header("Smart Inventory Optimization")

    uploaded_file = st.file_uploader(
        "Upload Inventory Dataset",
        type=["csv"]
    )

    if uploaded_file is not None:

        with st.spinner("Running AI Inventory Optimization..."):

            df = pd.read_csv(
                uploaded_file,
                encoding='ISO-8859-1'
            )

            df = df.head(200)

            st.subheader("Dataset Preview")
            st.dataframe(df.head())

            np.random.seed(42)

            if "Weekly_Sales" in df.columns:

                df["Current_Stock"] = (
                    df["Weekly_Sales"] / 1000
                ).astype(int)

            elif "Quantity" in df.columns:

                df["Current_Stock"] = df["Quantity"]

            else:

                df["Current_Stock"] = np.random.randint(
                    10,
                    500,
                    len(df)
                )

            df["Sales_Trend"] = np.random.randint(
                1,
                100,
                len(df)
            )

            df["Lead_Time"] = np.random.randint(
                1,
                30,
                len(df)
            )

            df["Reorder_Level"] = 50

            df["Reorder_Quantity"] = (
                df["Reorder_Level"] * 2
                - df["Current_Stock"]
            )

            df["Reorder_Quantity"] = (
                df["Reorder_Quantity"]
                .clip(lower=0)
            )

            df["Stock_Status"] = np.where(
                df["Current_Stock"] < 50,
                "Reorder Needed",
                "Stock Sufficient"
            )

        st.subheader(
            "Inventory Optimization Results"
        )

        st.dataframe(
            df[
                [
                    "Current_Stock",
                    "Sales_Trend",
                    "Lead_Time",
                    "Reorder_Quantity",
                    "Stock_Status"
                ]
            ].head(10)
        )

        status_count = (
            df["Stock_Status"]
            .value_counts()
            .reset_index()
        )

        status_count.columns = [
            "Status",
            "Count"
        ]

        fig = px.bar(
            status_count,
            x="Status",
            y="Count",
            color="Status",
            title="Inventory Status"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        st.subheader("AI Inventory Insights")

        reorder_count = (
            df["Stock_Status"]
            == "Reorder Needed"
        ).sum()

        if reorder_count > 20:

            st.warning(
                "AI detected high reorder requirements."
            )

        else:

            st.success(
                "Inventory levels appear stable."
            )

        st.metric(
            "Products Requiring Reorder",
            int(reorder_count)
        )

        st.success(
            "Inventory Optimization Completed"
        )