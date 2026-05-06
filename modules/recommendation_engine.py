import streamlit as st
import pandas as pd

from mlxtend.frequent_patterns import (
    apriori,
    association_rules
)

def run():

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

            st.error(
                "No product column found in dataset"
            )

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

                st.error(
                    "No invoice/transaction column found"
                )

            else:

                if "Quantity" not in df.columns:
                    df["Quantity"] = 1

                top_products = (
                    df[product_col]
                    .value_counts()
                    .head(30)
                    .index
                )

                df = df[
                    df[product_col]
                    .isin(top_products)
                ]

                basket = (
                    df.groupby(
                        [invoice_col, product_col]
                    )["Quantity"]
                    .sum()
                    .unstack()
                    .fillna(0)
                )

                basket = basket.astype("int8")

                basket = basket.applymap(
                    lambda x: 1 if x > 0 else 0
                )
                basket = basket.loc[:, basket.sum() > 10]

                st.subheader("Basket Matrix Shape")
                st.write(basket.shape)

                frequent_items = apriori(
                    basket,
                    min_support=0.03,
                    use_colnames=True
                )

                if len(frequent_items) == 0:

                    st.warning(
                        "No frequent itemsets found"
                    )

                else:

                    rules = association_rules(
                        frequent_items,
                        metric="confidence",
                        min_threshold=0.1
                    )

                    if len(rules) == 0:

                        st.warning(
                            "No recommendation rules generated"
                        )

                    else:

                        st.subheader(
                            "Product Recommendations"
                        )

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
                        st.subheader("AI Recommendation Insights")

                        st.info("AI detected strong product association patterns for cross-selling opportunities.")

                        st.success(
                            "Recommendation Engine Completed"
                        )