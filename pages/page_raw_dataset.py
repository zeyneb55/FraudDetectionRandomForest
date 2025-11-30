import streamlit as st
import pandas as pd
from pages.utils import apply_filters


def app(df: pd.DataFrame):
    st.title('Raw Dataset')

    # Sidebar filters
    with st.sidebar.expander('Filtres (Raw)', expanded=False):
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

    # Apply filters
    df_filtered = apply_filters(
        df,
        types=types,
        amount_range=amount_range,
        fraud_filter=fraud_filter
    )

    # Preview
    st.subheader('Aperçu')
    st.dataframe(df_filtered.head(500))

    # Download button
    st.download_button(
        'Télécharger (CSV)',
        df_filtered.to_csv(index=False).encode('utf-8'),
        file_name='filtered_dataset.csv'
    )
