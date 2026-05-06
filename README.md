# AI-Based Intelligent ERP System for Herbal Industry

## Overview

This project is an AI-powered ERP (Enterprise Resource Planning) system designed for the herbal industry. The system integrates machine learning, predictive analytics, OCR, recommendation systems, and intelligent inventory management into a single modular dashboard.

The project was developed using Python and Streamlit with a fully modular architecture.

---

# Features

- AI-based Demand Forecasting
- Expiry Risk Prediction
- Smart Inventory Optimization
- Profit Optimization
- OCR Invoice Processing
- Product Recommendation Engine
- Sales Analytics Dashboard
- Intelligent Alert System

---

# Modules

## 1. Demand Forecasting
Predicts future sales demand using machine learning regression models.

## 2. Expiry Risk Prediction
Classifies products into low, medium, and high expiry risk categories.

## 3. Inventory Optimization
Analyzes stock levels and generates reorder recommendations.

## 4. Profit Optimization
Predicts profits and suggests optimized pricing strategies.

## 5. OCR Invoice Processing
Extracts invoice text from uploaded images using Tesseract OCR.

## 6. Recommendation Engine
Generates product recommendations using Apriori association rule mining.

## 7. Sales Analytics
Provides visual analytics and insights for sales data.

## 8. Intelligent Alert System
Generates smart alerts for low stock, overstock, and abnormal sales trends.

---

# Technologies Used

- Python
- Streamlit
- Pandas
- NumPy
- Plotly
- Scikit-Learn
- Mlxtend
- Tesseract OCR

---

# Machine Learning Techniques

- Linear Regression
- Random Forest Classification
- Association Rule Mining (Apriori)
- Predictive Analytics
- Clustering-Based Optimization

---

# Project Structure

```bash
ERP-Project/
│
├── app.py
├── requirements.txt
├── README.md
│
├── modules/
│   ├── demand_forecasting.py
│   ├── expiry_prediction.py
│   ├── inventory_optimization.py
│   ├── profit_optimization.py
│   ├── invoice_ocr.py
│   ├── recommendation_engine.py
│   ├── sales_analytics.py
│   └── intelligent_alerts.py
│
├── datasets/
├── screenshots/
└── outputs/
```

---

# Installation

## Clone Repository

```bash
git clone https://github.com/sappranam/AI-ERP-System-Herbal-Industry.git
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

## Run Application

```bash
streamlit run app.py
```

---

# Datasets Used

- Walmart Sales Dataset
- Rossmann Store Sales Dataset
- Online Retail Dataset
- BigMart Sales Dataset
- Retail Inventory Dataset

---

# Future Improvements

- Deep Learning Forecasting Models
- Real-Time ERP Database Integration
- Advanced NLP Invoice Parsing
- Cloud Deployment
- Role-Based Authentication

---

# Author

Pranam Sapaliga

---

# License

This project is developed for academic and educational purposes.