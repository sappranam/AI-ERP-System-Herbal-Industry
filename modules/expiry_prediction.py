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

        from sklearn.ensemble import RandomForestClassifier
        from sklearn.model_selection import train_test_split
        from sklearn.metrics import accuracy_score

        st.header("Expiry Risk Prediction")

        uploaded_file = st.file_uploader(
            "Upload Inventory Dataset",
            type=["csv"]
        )

        if uploaded_file is not None:

            df = pd.read_csv(uploaded_file, encoding='ISO-8859-1')

            st.subheader("Dataset Preview")
            st.dataframe(df.head())

            np.random.seed(42)

            df["Days_Remaining"] = np.random.randint(1, 365, len(df))
            df["Sales_Velocity"] = np.random.randint(1, 50, len(df))

            if "Quantity" in df.columns:
                df["Current_Stock"] = df["Quantity"]
            else:
                df["Current_Stock"] = np.random.randint(1, 500, len(df))

            conditions = [
                (df["Days_Remaining"] < 30) &
                (df["Current_Stock"] > 100),

                (df["Days_Remaining"] < 90)
            ]

            choices = [2, 1]

            df["Risk_Level"] = np.select(
                conditions,
                choices,
                default=0
            )

            X = df[
                [
                    "Days_Remaining",
                    "Sales_Velocity",
                    "Current_Stock"
                ]
            ]

            y = df["Risk_Level"]

            X_train, X_test, y_train, y_test = train_test_split(
                X,
                y,
                test_size=0.2,
                random_state=42
            )

            model = RandomForestClassifier()

            model.fit(X_train, y_train)

            predictions = model.predict(X_test)

            accuracy = accuracy_score(y_test, predictions)

            risk_labels = {
                0: "Low Risk",
                1: "Medium Risk",
                2: "High Risk"
            }

            df["Predicted_Risk"] = model.predict(X)

            df["Predicted_Risk"] = (
                df["Predicted_Risk"]
                .map(risk_labels)
            )

            st.subheader("Prediction Results")

            st.dataframe(
                df[
                    [
                        "Days_Remaining",
                        "Sales_Velocity",
                        "Current_Stock",
                        "Predicted_Risk"
                    ]
                ].head(20)
            )

            st.metric(
                "Model Accuracy",
                f"{round(accuracy*100,2)}%"
            )

            risk_counts = (
                df["Predicted_Risk"]
                .value_counts()
                .reset_index()
            )

            risk_counts.columns = ["Risk", "Count"]

            fig = px.pie(
                risk_counts,
                names="Risk",
                values="Count",
                title="Expiry Risk Distribution"
            )

            st.plotly_chart(fig, use_container_width=True)

            st.success("Expiry Risk Prediction Completed")
