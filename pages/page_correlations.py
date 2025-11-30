import streamlit as st
import plotly.figure_factory as ff
import pandas as pd


def app(df: pd.DataFrame):
    st.title('Correlations')

    # Sélectionner les colonnes numériques
    numeric_cols = df.select_dtypes(include=['number']).columns.tolist()
    st.write('Colonnes numériques utilisées :', numeric_cols)

    # Calculer la matrice de corrélation
    corr = df[numeric_cols].corr()
    
    # 🛑 NOUVEAU: Arrondir la matrice à 3 décimales pour une meilleure lisibilité
    corr_rounded = corr.round(3)

    # Heatmap annotée
    # Utiliser la matrice arrondie pour les valeurs affichées (z)
    z = corr_rounded.values 
    x = corr.columns.tolist()
    y = corr.index.tolist()

    # Utiliser le format '%.3f' pour garantir que l'annotation est cohérente
    # (bien que les valeurs z soient déjà arrondies, c'est une sécurité pour Plotly)
    fig = ff.create_annotated_heatmap(
        z, 
        x=x, 
        y=y, 
        colorscale='Viridis',
        annotation_text=z.astype(str) # On s'assure que z est traité comme chaîne pour l'annotation
    )
    
    # Améliorer l'ajustement du texte (optional, but good practice)
    for i in range(len(fig.layout.annotations)):
        fig.layout.annotations[i].font.size = 10 

    fig.update_layout(title='Matrice de corrélation (annotée)', width=900, height=800)
    st.plotly_chart(fig, use_container_width=True) # Utilisation de use_container_width=True

    st.markdown('---')
    st.subheader('Variables corrélées avec isFraud (top)')

    if 'isFraud' in corr.columns:
        # 🛑 Arrondir aussi les valeurs dans le tableau de top corrélations
        top = corr['isFraud'].abs().sort_values(ascending=False).reset_index()
        top.columns = ['feature', 'corr_abs']
        # Arrondir la colonne 'corr_abs' pour la présentation
        top['corr_abs'] = top['corr_abs'].round(3) 
        st.dataframe(top)
    else:
        st.info('La colonne isFraud n\'est pas disponible dans les colonnes numériques.')