import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# --- 1. CHARGEMENT DES DONNÉES ---
@st.cache_data
def load_data():
    # REMPLACEZ 'votre_fichier_de_donnees.csv' par le chemin de votre jeu de données
    # Assurez-vous d'avoir les colonnes : 'step', 'type', 'amount', 'oldbalanceOrg', 'isFraud', etc.
    try:
        # Exemple de chargement :
        df = pd.read_csv('AIML Dataset.csv') 
        return df
    except FileNotFoundError:
        st.error("Erreur : Le fichier de données n'a pas été trouvé. Veuillez vérifier le chemin.")
        st.stop()
    except Exception as e:
        st.error(f"Erreur de chargement des données : {e}")
        st.stop()

df = load_data()

# --- 2. LAYOUT ET CONFIGURATION ---
st.set_page_config(layout="wide")
st.title("💸 Analyse Exploratoire de la Fraude Bancaire (Jeu de Données Brut)")

st.markdown("""
    Ce tableau de bord interactif présente les caractéristiques clés du jeu de données,
    mettant en évidence le déséquilibre de classes et les types de transactions à risque.
""")
st.markdown("---")

# --- 3. SECTION 1 : VUE D'ENSEMBLE ET DÉSÉQUILIBRE ---
st.header("1. Vue d'ensemble du Jeu de Données")

# A. Indicateurs Clés (KPIs)
total_transactions = len(df)
fraudes = df['isFraud'].sum()
non_fraudes = total_transactions - fraudes
taux_fraude = (fraudes / total_transactions) * 100

col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Transactions", f"{total_transactions:,}")
col2.metric("Total Fraudes", f"{fraudes:,}")
col3.metric("Total Non-Fraudes", f"{non_fraudes:,}")
col4.metric("Taux de Fraude", f"{taux_fraude:.4f}%")

# B. Distribution du Déséquilibre (Pie Chart)
df_counts = df['isFraud'].map({0: 'Non-Fraude', 1: 'Fraude'}).value_counts().reset_index()
df_counts.columns = ['Statut', 'Compte']

fig_pie = px.pie(df_counts, 
                 values='Compte', 
                 names='Statut', 
                 title='Distribution des Classes (Déséquilibre)',
                 color='Statut',
                 color_discrete_map={'Fraude':'red', 'Non-Fraude':'lightgreen'})

st.plotly_chart(fig_pie, use_container_width=True)

st.markdown("---")

# --- 4. SECTION 2 : TYPES DE TRANSACTIONS ET RISQUE ---
st.header("2. Analyse par Type de Transaction")

# A. Diagramme à barres (Types et Fraude)
df_type_fraud = df.groupby(['type', 'isFraud']).size().reset_index(name='Compte')
df_type_fraud['isFraud'] = df_type_fraud['isFraud'].map({0: 'Non-Fraude', 1: 'Fraude'})

fig_type_stacked = px.bar(df_type_fraud, 
                         x='type', 
                         y='Compte', 
                         color='isFraud', 
                         title='Répartition des Transactions par Type et Statut de Fraude',
                         color_discrete_map={'Fraude':'red', 'Non-Fraude':'#1f77b4'},
                         hover_data=['Compte'])

st.plotly_chart(fig_type_stacked, use_container_width=True)

st.markdown("---")

# --- 5. SECTION 3 : ANALYSE DES MONTANTS (Logarithmique) ---
st.header("3. Distribution des Montants de Transaction")

# Pour visualiser la distribution malgré l'asymétrie extrême (skewness)
df['amount_log'] = np.log1p(df['amount'])

col_hist, col_stats = st.columns([3, 1])

with col_hist:
    fig_amount = px.histogram(df, 
                              x='amount_log', 
                              color='isFraud', 
                              nbins=50, 
                              title='Distribution des Montants (Échelle log(1+x))',
                              labels={'amount_log': 'Montant (Log(1+x))'},
                              color_discrete_map={0: '#1f77b4', 1: 'red'})
    
    st.plotly_chart(fig_amount, use_container_width=True)

with col_stats:
    st.subheader("Statistiques des Montants")
    st.dataframe(df.groupby('isFraud')['amount'].agg(['mean', 'median', 'max', 'min']).rename(index={0: 'Non-Fraude', 1: 'Fraude'}))

st.markdown("---")

# --- 6. SECTION 4 : Corrélation ---
st.header("4. Corrélation entre les Caractéristiques Numériques")

# Afficher la matrice de corrélation
# L'image que vous avez fournie montre déjà cette étape.
st.image("image_e2e17e.png", caption="Matrice de Corrélation entre les Variables Numériques")
st.markdown("""
* **Corrélation élevée (1.00/0.98) :** `oldbalanceOrg` et `newbalanceOrig` (et `Dest`) sont presque identiques, indiquant une forte redondance (multicollinéarité).
* **Corrélation avec Fraude (0.08 max) :** Les variables numériques brutes ont une très faible corrélation linéaire avec la fraude.
""")

st.markdown("---")
st.success("Analyse exploratoire complète et interactive.")