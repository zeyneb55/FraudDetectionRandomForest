import streamlit as st
import plotly.express as px
import pandas as pd
from pages.utils import apply_filters


def app(df: pd.DataFrame):

    st.title('Amount Analytics')

    # Sidebar filters
    with st.sidebar.expander('Filtres (Amount)', expanded=False):

        types = st.multiselect(
            'Types',
            sorted(df['type'].unique()),
            default=list(df['type'].unique())
        )

        max_amount = float(df['amount'].quantile(0.995))

        amount_range = st.slider(
            'Montant (limité au 99.5% percentile)',
            0.0,
            float(df['amount'].max()),
            (0.0, max_amount)
        )

    df_filtered = apply_filters(
        df,
        types=types,
        amount_range=amount_range
    )

    st.subheader('Histogramme des montants (log)')
    fig_hist = px.histogram(
        df_filtered,
        x='amount_log',
        nbins=80,
        color='isFraud',
        title='Distribution (log(1+x))'
    )
    st.plotly_chart(fig_hist, width='stretch')

    st.subheader('Boxplot: montant par statut')
    fig_box = px.box(
        df_filtered,
        x='isFraud',
        y='amount',
        title='Boxplot montant vs isFraud'
    )
    st.plotly_chart(fig_box, width='stretch')

    st.subheader('Déciles et montants')
    deciles = (
        df_filtered
        .groupby('isFraud')['amount']
        .quantile([0.1, 0.25, 0.5, 0.75, 0.9])
        .unstack(level=0)
    )
    st.dataframe(deciles)
