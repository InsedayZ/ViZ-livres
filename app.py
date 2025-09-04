# Application d'Analyse de Livres avec Streamlit - Version Complète
# Code simple pour débutants avec toutes les données

import streamlit as st
import pandas as pd
import plotly.express as px
import os
from PIL import Image

# ===============================================
# CONFIGURATION
# ===============================================
st.set_page_config(
    page_title="Analyse de Livres",
    page_icon="📚",
    layout="wide"
)

# Fonction pour charger les données
@st.cache_data
def charger_donnees():
    """Charge le fichier CSV complet des livres"""
    return pd.read_csv('livres.csv')

# ===============================================
# FONCTION IMAGE SIMPLIFIÉE
# ===============================================
def charger_image(titre):
    """Fonction simplifiée pour charger vos images locales"""
    chemins = {
        "Le Seigneur des Anneaux": "images/le_seigneur_des_anneaux.jpg",
        "1984": "images/1984.jpg",
        "Dune": "images/dune.jpg",
        "Le Petit Prince": "images/petit_prince.jpg",
        "Orgueil et Préjugés": "images/orgueil_prejuges.jpg",
        "Une si longue lettre": "images/une_si_longue_lettre.jpg",
        "Allah n'est pas obligé": "images/allah_nest_pas_oblige.jpg",
        "Kiffe kiffe demain": "images/kiffe_kiffe_demain.jpg",
        "Cette douleur n'est pas la mienne": "images/cette_douleur_nest_pas_la_mienne.jpg",
        "Les Coups de la vie — Tome 1": "images/les_coups_de_la_vie_tome1.jpg",
        "Les Coups de la vie — Tome 7": "images/les_coups_de_la_vie_tome7.jpg",
        "Les Coups de la vie — Tome 8": "images/les_coups_de_la_vie_tome8.jpg"
    }

    # Fonction pour obtenir le chemin de l'image
    if titre in chemins:
        chemin = chemins[titre]
        if os.path.exists(chemin):
            return chemin
    return None

# ===============================================
# INTERFACE PRINCIPALE
# ===============================================

# Titre principal
st.title("📚 Analyse de Livres - Collection Complète")
st.write("Une application simple pour explorer une collection de livres")

# Charger les données
try:
    df = charger_donnees()
    st.success(f"✅ {len(df)} livres chargés avec succès!")
except Exception as e:
    st.error(f"❌ Erreur lors du chargement des données: {e}")
    st.stop()

# ===============================================
# FILTRES SIDEBAR
# ===============================================

# Sidebar pour les filtres
st.sidebar.header("🔍 Filtres")

genre_selectionne = st.sidebar.selectbox(
    "🎭 Genre:",
    ["Tous"] + sorted(df['Genre'].unique())
)

epoque_selectionnee = st.sidebar.selectbox(
    "⏰ Époque:",
    ["Toutes"] + sorted(df['Epoque'].unique())
)

fiction_selectionnee = st.sidebar.selectbox(
    "📚 Type:",
    ["Tous"] + sorted(df['Fiction'].unique())
)

# Appliquer filtres
df_filtre = df.copy()
if genre_selectionne != "Tous":
    df_filtre = df_filtre[df_filtre['Genre'] == genre_selectionne]
if epoque_selectionnee != "Toutes":
    df_filtre = df_filtre[df_filtre['Epoque'] == epoque_selectionnee]
if fiction_selectionnee != "Tous":
    df_filtre = df_filtre[df_filtre['Fiction'] == fiction_selectionnee]


# ===============================================
# AFFICHAGE PRINCIPAL - STATISTIQUES
# ===============================================

st.markdown("## 📈 Statistiques")
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("📚 Total", len(df_filtre))
with col2:
    st.metric("🎭 Genres", df_filtre['Genre'].nunique())
with col3:
    st.metric("✍️ Auteurs", df_filtre['Auteur'].nunique())
with col4:
    st.metric("📖 Fiction", len(df_filtre[df_filtre['Fiction'] == 'Fiction']))

st.markdown("---")

# ===============================================
# GALERIE D'IMAGES
# ===============================================
st.markdown("## 📖 Ma Galerie")

# Créer des colonnes pour afficher les livres

for i in range(0, len(df_filtre), 4):
    cols = st.columns(4)
    
    for j in range(4):
        if i + j < len(df_filtre):
            livre = df_filtre.iloc[i + j]
            
            with cols[j]:
                # Charger et afficher l'image
                image = charger_image(livre['Titre'])
                if image:
                    st.image(image, use_container_width=True)
                    st.success("")
                else:
                    # Fallback simple
                    st.info(f"📚 {livre['Titre'][:20]}...")

                # Infos du livre
                st.write(f"**{livre['Titre']}**")
                st.write(f"*{livre['Auteur']}*")
                st.write(f"{livre['Genre']} • {livre['Annee']}")
                st.write(f"{livre['Epoque']}")  
                # Afficher l'URL source si disponible
                if pd.notna(livre['SourceURL']) and livre['SourceURL'] != '':
                   st.write(f"**Source:** [Voir le livre]({livre['SourceURL']})")

st.markdown("---")

# ===============================================
# GRAPHIQUES PLOTLY (VOS ORIGINAUX SIMPLIFIÉS)
# ===============================================
st.markdown("## 📊 Graphiques Interactifs")

# Graphiques côte à côte
col1, col2 = st.columns(2)

# 1. CAMEMBERT
with col1:
    st.markdown("### 🥧 Genres")
    genre_counts = df_filtre['Genre'].value_counts()
    
    fig_camembert = px.pie(
    values=genre_counts.values,
    names=genre_counts.index,
    title="Répartition par genres"
    )

    fig_camembert.update_traces(
        textposition='inside',
        textinfo='percent+label',
        hovertemplate="<b>%{label}</b><br>%{value} livre(s)<extra></extra>"
    )

    fig_camembert.update_layout(
        showlegend=False,
        height=400
    )

    st.plotly_chart(fig_camembert, use_container_width=True)

# 2. BARRES
with col2:
    st.markdown("### 📊 Époques")
    epoque_counts = df_filtre['Epoque'].value_counts()
    
    fig_bar = px.bar(
        title="Nombre de livres par époque",
        x=epoque_counts.index,
        y=epoque_counts.values,
        color=epoque_counts.values,
        color_continuous_scale="Viridis"
    )
    
    fig_bar.update_traces(
        hovertemplate="<b>%{x}</b><br>%{y} livre(s)<extra></extra>"
    )
    
    fig_bar.update_layout(
        xaxis_title="Époque",
        yaxis_title="Nombre de livres",
        showlegend=False,
        height=400,
        coloraxis_showscale=False
    )
    
    st.plotly_chart(fig_bar, use_container_width=True)

# 3. Liste simple des livres
# Tableau simple
st.subheader("📋 Tableau")
st.dataframe(df_filtre[['Titre', 'Auteur', 'Genre', 'Annee']], use_container_width=True)


# ===============================================
# FOOTER
# ===============================================
st.markdown("---")


