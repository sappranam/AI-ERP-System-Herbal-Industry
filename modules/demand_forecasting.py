import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error

def run():

    st.header("Demand Forecasting System")

    uploaded_file = st.file_uploader(
        "Upload Sales Dataset",
        type=["csv"]
    )

    if uploaded_file is not None:

        df = pd.read_csv(
            uploaded_file,
            encoding='ISO-8859-1'
        )

        st.subheader("Dataset Preview")
        st.dataframe(df.head())

        if "Sales" not in df.columns:

            st.error(
                "Sales column not found in dataset"
            )

        else:

            df = df.dropna(
                subset=["Sales"]
            )

            df = df.reset_index()

            df["Day"] = np.arange(len(df))

            X = df[["Day"]]
            y = df["Sales"]

            split_index = int(len(df) * 0.8)

            X_train = X[:split_index]
            X_test = X[split_index:]

            y_train = y[:split_index]
            y_test = y[split_index:]

            model = LinearRegression()

            model.fit(X_train, y_train)

            predictions = model.predict(X_test)

            mae = mean_absolute_error(
                y_test,
                predictions
            )

            future_days = np.arange(
                len(df),
                len(df) + 30
            ).reshape(-1, 1)

            future_predictions = model.predict(
                future_days
            )

            forecast_df = pd.DataFrame({
                "Future_Day": future_days.flatten(),
                "Predicted_Sales": future_predictions
            })

            st.subheader(
                "Future Demand Forecast"
            )

            fig = px.line(
                forecast_df,
                x="Future_Day",
                y="Predicted_Sales",
                title="30-Day Demand Forecast"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

            st.subheader(
                "Prediction Metrics"
            )

            col1, col2 = st.columns(2)

            col1.metric(
                "Average Forecasted Demand",
                round(
                    future_predictions.mean(),
                    2
                )
            )

            col2.metric(
                "Mean Absolute Error",
                round(mae, 2)
            )

            st.subheader(
                "Forecast Sample"
            )

            st.dataframe(
                forecast_df.head(20)
            )

            st.subheader("AI Forecast Insights")

            trend = future_predictions[-1] - future_predictions[0]

            if trend > 0:

                st.success("AI Prediction: Product demand is expected to increase.")
            else:

                st.warning("AI Prediction: Demand may decline in upcoming weeks.")
            st.success("Demand Forecasting Completed")