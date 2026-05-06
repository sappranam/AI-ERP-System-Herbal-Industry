import streamlit as st
import pandas as pd
import plotly.express as px

def run():

    st.header("Sales Analytics AI")

    uploaded_file = st.file_uploader(
        "Upload Sales Dataset",
        type=["csv"]
    )

    if uploaded_file is not None:

        df = pd.read_csv(
            uploaded_file,
            encoding='latin1'
        )

        st.subheader("Dataset Preview")
        st.dataframe(df.head())

        st.subheader("Basic Dataset Information")

        col1, col2, col3 = st.columns(3)

        col1.metric("Rows", df.shape[0])
        col2.metric("Columns", df.shape[1])

        if "Sales" in df.columns:

            total_sales = df["Sales"].sum()

            col3.metric(
                "Total Sales",
                f"₹ {round(total_sales,2)}"
            )

            fig = px.histogram(
                df,
                x="Sales",
                nbins=30,
                title="Sales Distribution"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )
        st.subheader("AI Insights")
        if "Sales" in df.columns:
            avg_sales = df["Sales"].mean()
            if avg_sales > 500:

                st.success("AI Insight: Strong overall sales trend detected.")

            else:

                st.warning("AI Insight: Sales performance requires optimization.")
        st.success(
            "Sales Analytics Generated Successfully"
        )
        