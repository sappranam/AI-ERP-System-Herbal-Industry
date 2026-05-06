import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

def run():
    import pandas as pd
    import numpy as np
    import plotly.express as px

    from sklearn.linear_model import LinearRegression
    from sklearn.model_selection import train_test_split
    from sklearn.metrics import r2_score

    st.header("Profit Optimization")

    uploaded_file = st.file_uploader(
        "Upload Sales Dataset",
        type=["csv"]
    )

    if uploaded_file is not None:

        df = pd.read_csv(uploaded_file, encoding='ISO-8859-1')

        st.subheader("Dataset Preview")
        st.dataframe(df.head())

        np.random.seed(42)

        if "Sales" in df.columns:
            df["Selling_Price"] = df["Sales"]
        else:
            df["Selling_Price"] = np.random.randint(100, 1000, len(df))

        df["Cost_Price"] = (
            df["Selling_Price"]
            * np.random.uniform(0.5, 0.9, len(df))
        )

        df["Sales_Volume"] = np.random.randint(1, 100, len(df))

        df["Profit"] = (
            df["Selling_Price"]
            - df["Cost_Price"]
        ) * df["Sales_Volume"]

        X = df[
            [
                "Cost_Price",
                "Sales_Volume"
            ]
        ]

        y = df["Profit"]

        X_train, X_test, y_train, y_test = train_test_split(
            X,
            y,
            test_size=0.2,
            random_state=42
        )

        model = LinearRegression()

        model.fit(X_train, y_train)

        predictions = model.predict(X_test)

        score = r2_score(y_test, predictions)

        df["Predicted_Profit"] = model.predict(X)

        df["Recommended_Selling_Price"] = (
            df["Cost_Price"] * 1.3
        )

        st.subheader("Profit Optimization Results")

        st.dataframe(
            df[
                [
                    "Cost_Price",
                    "Selling_Price",
                    "Sales_Volume",
                    "Profit",
                    "Recommended_Selling_Price"
                ]
            ].head(20)
        )

        st.metric(
            "Model R² Score",
            round(score, 2)
        )

        fig1 = px.scatter(
            df,
            x="Cost_Price",
            y="Profit",
            title="Cost vs Profit"
        )

        st.plotly_chart(fig1, use_container_width=True)

        fig2 = px.histogram(
            df,
            x="Predicted_Profit",
            nbins=30,
            title="Predicted Profit Distribution"
        )

        st.plotly_chart(fig2, use_container_width=True)

        st.success("Profit Optimization Completed")