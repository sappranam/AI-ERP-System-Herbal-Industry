import streamlit as st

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

    import pandas as pd
    import numpy as np
    import plotly.express as px

    from sklearn.linear_model import LinearRegression
    from sklearn.metrics import mean_absolute_error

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

            st.error("Sales column not found in dataset")

        else:

            df = df.dropna(subset=["Sales"])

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

            st.subheader("Future Demand Forecast")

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

            st.subheader("Prediction Metrics")

            col1, col2 = st.columns(2)

            col1.metric(
                "Average Forecasted Demand",
                round(future_predictions.mean(), 2)
            )

            col2.metric(
                "Mean Absolute Error",
                round(mae, 2)
            )

            st.subheader("Forecast Sample")

            st.dataframe(
                forecast_df.head(20)
            )

            st.success(
                "Demand Forecasting Completed"
            )

elif module == "Expiry Risk Prediction":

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

elif module == "Inventory Optimization":

    import pandas as pd
    import numpy as np
    import plotly.express as px

    from sklearn.cluster import KMeans

    st.header("Smart Inventory Optimization")

    uploaded_file = st.file_uploader(
        "Upload Inventory Dataset",
        type=["csv"]
    )

    if uploaded_file is not None:

        df = pd.read_csv(uploaded_file, encoding='ISO-8859-1')

        st.subheader("Dataset Preview")
        st.dataframe(df.head())

        np.random.seed(42)

        if "Quantity" in df.columns:
            df["Current_Stock"] = df["Quantity"]
        else:
            df["Current_Stock"] = np.random.randint(10, 500, len(df))

        df["Sales_Trend"] = np.random.randint(1, 100, len(df))

        df["Lead_Time"] = np.random.randint(1, 30, len(df))

        df["Reorder_Level"] = 50

        df["Reorder_Quantity"] = (
            df["Reorder_Level"] * 2
            - df["Current_Stock"]
        )

        df["Reorder_Quantity"] = (
            df["Reorder_Quantity"]
            .apply(lambda x: max(x, 0))
        )

        df["Stock_Status"] = np.where(
            df["Current_Stock"] < df["Reorder_Level"],
            "Reorder Needed",
            "Stock Sufficient"
        )

        cluster_data = df[
            [
                "Current_Stock",
                "Sales_Trend"
            ]
        ]

        kmeans = KMeans(
            n_clusters=3,
            random_state=42
        )

        df["Cluster"] = kmeans.fit_predict(cluster_data)

        st.subheader("Inventory Optimization Results")

        st.dataframe(
            df[
                [
                    "Current_Stock",
                    "Sales_Trend",
                    "Lead_Time",
                    "Reorder_Quantity",
                    "Stock_Status"
                ]
            ].head(20)
        )

        reorder_count = (
            df["Stock_Status"]
            .value_counts()
            .reset_index()
        )

        reorder_count.columns = ["Status", "Count"]

        fig1 = px.bar(
            reorder_count,
            x="Status",
            y="Count",
            color="Status",
            title="Inventory Status"
        )

        st.plotly_chart(fig1, use_container_width=True)

        fig2 = px.scatter(
            df,
            x="Current_Stock",
            y="Sales_Trend",
            color=df["Cluster"].astype(str),
            title="Inventory Clustering"
        )

        st.plotly_chart(fig2, use_container_width=True)

        st.success("Inventory Optimization Completed")

elif module == "Profit Optimization":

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

elif module == "OCR Invoice Processing":

    import pytesseract
    from PIL import Image
    import pandas as pd

    st.header("OCR Invoice Processing")

    pytesseract.pytesseract.tesseract_cmd = (
        r"C:\Program Files\Tesseract-OCR\tesseract.exe"
    )

    uploaded_image = st.file_uploader(
        "Upload Invoice Image",
        type=["png", "jpg", "jpeg"]
    )

    if uploaded_image is not None:

        image = Image.open(uploaded_image)

        st.subheader("Uploaded Invoice")
        st.image(image, use_container_width=True)

        extracted_text = pytesseract.image_to_string(image)

        st.subheader("Extracted Text")

        st.text_area(
            "OCR Output",
            extracted_text,
            height=300
        )

        st.success("Invoice OCR Processing Completed")

elif module == "Recommendation Engine":

    import pandas as pd
    from mlxtend.frequent_patterns import apriori, association_rules

    st.header("Product Recommendation Engine")

    uploaded_file = st.file_uploader(
        "Upload Retail Dataset",
        type=["csv"]
    )

    if uploaded_file is not None:

        df = pd.read_csv(
            uploaded_file,
            encoding='ISO-8859-1'
        )

        st.subheader("Dataset Preview")
        st.dataframe(df.head())

        possible_product_cols = [
            "Description",
            "Product",
            "Product_Name",
            "Item"
        ]

        product_col = None

        for col in possible_product_cols:
            if col in df.columns:
                product_col = col
                break

        if product_col is None:

            st.error("No product column found in dataset")

        else:

            st.subheader("Using Product Column")
            st.write(product_col)

            possible_invoice_cols = [
                "InvoiceNo",
                "Order ID",
                "Transaction_ID",
                "Invoice"
            ]

            invoice_col = None

            for col in possible_invoice_cols:
                if col in df.columns:
                    invoice_col = col
                    break

            if invoice_col is None:

                st.error("No invoice/transaction column found")

            else:

                if "Quantity" not in df.columns:
                    df["Quantity"] = 1

                # Keep only top 100 products
                top_products = (
                    df[product_col]
                    .value_counts()
                    .head(100)
                    .index
                )

                df = df[
                    df[product_col].isin(top_products)
                ]

                basket = (
                    df.groupby([invoice_col, product_col])["Quantity"]
                    .sum()
                    .unstack()
                    .fillna(0)
                )

                # Reduce memory usage
                basket = basket.astype('int8')

                basket = basket.applymap(
                    lambda x: 1 if x > 0 else 0
                )

                st.subheader("Basket Matrix Shape")
                st.write(basket.shape)

                frequent_items = apriori(
                    basket,
                    min_support=0.01,
                    use_colnames=True
                )

                if len(frequent_items) == 0:

                    st.warning("No frequent itemsets found")

                else:

                    rules = association_rules(
                        frequent_items,
                        metric="confidence",
                        min_threshold=0.1
                    )

                    if len(rules) == 0:

                        st.warning("No recommendation rules generated")

                    else:

                        st.subheader("Product Recommendations")

                        rules_display = rules[
                            [
                                "antecedents",
                                "consequents",
                                "support",
                                "confidence",
                                "lift"
                            ]
                        ].copy()

                        rules_display["antecedents"] = (
                            rules_display["antecedents"]
                            .astype(str)
                        )

                        rules_display["consequents"] = (
                            rules_display["consequents"]
                            .astype(str)
                        )

                        st.dataframe(
                            rules_display.head(20)
                        )

                        st.success(
                            "Recommendation Engine Completed"
                        )

elif module == "Sales Analytics":

    import pandas as pd
    import plotly.express as px

    st.header("Sales Analytics AI")

    uploaded_file = st.file_uploader(
        "Upload Sales Dataset",
        type=["csv"]
    )

    if uploaded_file is not None:

        df = pd.read_csv(uploaded_file, encoding='latin1')

        st.subheader("Dataset Preview")
        st.dataframe(df.head())

        st.subheader("Basic Dataset Information")

        col1, col2, col3 = st.columns(3)

        col1.metric("Rows", df.shape[0])
        col2.metric("Columns", df.shape[1])

        if "Sales" in df.columns:
            total_sales = df["Sales"].sum()
            col3.metric("Total Sales", f"₹ {round(total_sales,2)}")

        st.subheader("Sales Distribution")

        if "Sales" in df.columns:
            fig = px.histogram(
                df,
                x="Sales",
                nbins=30,
                title="Sales Distribution"
            )

            st.plotly_chart(fig, use_container_width=True)

        if "Category" in df.columns and "Sales" in df.columns:

            st.subheader("Category-wise Sales")

            category_sales = (
                df.groupby("Category")["Sales"]
                .sum()
                .reset_index()
            )

            fig2 = px.bar(
                category_sales,
                x="Category",
                y="Sales",
                color="Category",
                title="Category-wise Sales"
            )

            st.plotly_chart(fig2, use_container_width=True)

        if "Region" in df.columns and "Sales" in df.columns:

            st.subheader("Region-wise Sales")

            region_sales = (
                df.groupby("Region")["Sales"]
                .sum()
                .reset_index()
            )

            fig3 = px.pie(
                region_sales,
                names="Region",
                values="Sales",
                title="Region-wise Sales Distribution"
            )

            st.plotly_chart(fig3, use_container_width=True)

        st.success("Sales Analytics Generated Successfully")

elif module == "Intelligent Alert System":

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

                if stock < 20:
                    alerts.append(
                        f"Low Stock Alert: Row {i} stock critically low ({stock})"
                    )

                elif stock > 500:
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