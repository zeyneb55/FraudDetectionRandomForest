import streamlit as st
from importlib import import_module
from pages.utils import load_data

st.set_page_config(page_title='Fraud Dashboard', layout='wide')

# Chargement global (cache)
DF = load_data()

pages = {
    'Overview': 'pages.page_overview',
    'Fraud analytics': 'pages.page_fraud_analytics',
    'Amount analytics': 'pages.page_amount_analytics',
    'Correlations': 'pages.page_correlations',
    'Raw dataset': 'pages.page_raw_dataset',
}

selection = st.sidebar.radio('Aller à', list(pages.keys()))

# Import module dynamically
page_module = import_module(pages[selection])

# Call the page function
page_module.app(DF)
