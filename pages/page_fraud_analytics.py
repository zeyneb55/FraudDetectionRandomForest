import streamlit as st
import plotly.express as px
from pages.utils import apply_filters
import pandas as pd

def app(df: pd.DataFrame):
    st.title('Fraud Analytics')

    # Sidebar pour filtrage
    with st.sidebar.expander('Filtres (Fraud analytics)', expanded=False):
        types = st.multiselect(
            'Types',
            sorted(df['type'].unique()),
            default=list(df['type'].unique())
        )
        max_amount = float(df['amount'].max())
        amount_range = st.slider(
            'Montant',
            0.0,
            max_amount,
            (0.0, max_amount)
        )

    # Filtrage des données
    df_filtered = apply_filters(df, types=types, amount_range=amount_range)

    # Taux de fraude par type
    st.subheader('Taux de fraude par type')
    fraud_rate = df_filtered.groupby('type')['isFraud'].mean().sort_values(ascending=False)
    fraud_rate = (fraud_rate * 100).reset_index()
    fig = px.bar(fraud_rate, x='type', y='isFraud', title='Taux de fraude (%) par type')
    st.plotly_chart(fig, width="stretch")

    # Montants moyens
    st.subheader('Montants moyens: Fraude vs Non-Fraude')
    stats = df_filtered.groupby('isFraud')['amount'].agg(['mean', 'median', 'max', 'min'])
    st.dataframe(stats)

    # Table des types à risque
    st.subheader('Types à risque (détail)')
    merged = df_filtered.groupby(['type', 'isFraud']).size().reset_index(name='count')
    pivot = merged.pivot(index='type', columns='isFraud', values='count').fillna(0)
    pivot['fraud_rate_%'] = pivot.get(1, 0) / (pivot.get(0, 0) + pivot.get(1, 0)) * 100
    st.dataframe(pivot.sort_values('fraud_rate_%', ascending=False))
