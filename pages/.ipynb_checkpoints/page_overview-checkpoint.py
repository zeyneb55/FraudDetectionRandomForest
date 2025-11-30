import streamlit as st
import plotly.express as px
from pages.utils import apply_filters


def app(df):

    st.title("Vue d'ensemble")

    # Filtres simplifiés
    with st.sidebar.expander('Filtres (Overview)', expanded=False):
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

        fraud_filter = st.selectbox(
            'Filtrer par statut',
            ['Toutes', 'Fraudes', 'Non-Fraudes']
        )

    df_filtered = apply_filters(
        df,
        types=types,
        amount_range=amount_range,
        fraud_filter=fraud_filter
    )

    # KPIs
    total = len(df_filtered)
    frauds = int(df_filtered['isFraud'].sum())
    rate = frauds / total * 100 if total else 0

    c1, c2, c3 = st.columns(3)
    c1.metric('Total', f"{total:,}")
    c2.metric('Fraudes', f"{frauds:,}")
    c3.metric('Taux de fraude', f"{rate:.3f}%")

    st.markdown('---')

    # Pie chart
    df_counts = (
        df_filtered['isFraud']
        .map({0: 'Non-Fraude', 1: 'Fraude'})
        .value_counts()
        .reset_index()
    )
    df_counts.columns = ['Statut', 'Compte']

    fig = px.pie(
        df_counts,
        names='Statut',
        values='Compte',
        title='Distribution des classes'
    )
    st.plotly_chart(fig, use_container_width=True)

    # Top types
    st.subheader('Top types de transactions')
    top_types = (
        df_filtered['type']
        .value_counts()
        .rename_axis('type')
        .reset_index(name='count')
    )

    fig2 = px.bar(
        top_types.head(15),
        x='type',
        y='count',
        title='Top types de transactions'
    )
    st.plotly_chart(fig2, use_container_width=True)
