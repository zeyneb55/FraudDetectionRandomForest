import streamlit as st
import pandas as pd
import numpy as np


@st.cache_data
def load_data(path: str = "AIML Dataset.csv") -> pd.DataFrame:
    """
    Charge le dataset et nettoie quelques colonnes basiques.
    Ajustez le chemin par défaut si nécessaire.
    """
    try:
        df = pd.read_csv(path)
    except FileNotFoundError:
        st.error(f"Fichier introuvable: {path}")
        st.stop()
    except Exception as e:
        st.error(f"Erreur de chargement: {e}")
        st.stop()

    # Normalisations / conversions simples
    if 'amount' in df.columns:
        df['amount'] = pd.to_numeric(df['amount'], errors='coerce').fillna(0.0)

    if 'isFraud' in df.columns:
        df['isFraud'] = df['isFraud'].astype(int)

    if 'type' not in df.columns:
        df['type'] = 'UNKNOWN'

    # Ajouts utiles
    df['amount_log'] = np.log1p(df['amount'])

    # Convertir step en datetime approximatif si présent (optionnel)
    if 'step' in df.columns and df['step'].dtype != 'datetime64[ns]':
        try:
            df['step'] = pd.to_numeric(df['step'], errors='coerce')
            df['date'] = (
                pd.to_timedelta(df['step'], unit='h') 
                + pd.Timestamp('2020-01-01')
            )
        except Exception:
            pass

    return df


def apply_filters(
    df: pd.DataFrame,
    types=None,
    amount_range=None,
    fraud_filter: str = 'Toutes'
) -> pd.DataFrame:

    df_filtered = df.copy()

    if types:
        df_filtered = df_filtered[df_filtered['type'].isin(types)]

    if amount_range is not None:
        df_filtered = df_filtered[
            df_filtered['amount'].between(amount_range[0], amount_range[1])
        ]

    if fraud_filter == 'Fraudes':
        df_filtered = df_filtered[df_filtered['isFraud'] == 1]
    elif fraud_filter == 'Non-Fraudes':
        df_filtered = df_filtered[df_filtered['isFraud'] == 0]

    return df_filtered
