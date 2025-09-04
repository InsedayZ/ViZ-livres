# 📚 Analyse de Livres avec Streamlit

Une application simple pour analyser une collection de livres avec des graphiques et des images de couverture.

---

## 🎯 Ce que fait l'application

- 📖 Affiche les livres avec leurs couvertures
- 📊 Crée des graphiques de la collection
- 🔍 Permet de filtrer par genre et époque
- 📈 Montre des statistiques simples

## 🖼️ Aperçu

![Interface](viz_livres.png)

**🚀 Voir l'application en ligne :** **[Ici!](https://viz-livres.streamlit.app/)**

## 💻 Comment utiliser l'application

### Si vous voulez juste tester :
👆 Cliquez sur le lien ci-dessus, c'est tout !

### Si vous voulez l'utiliser avec vos propres livres :

#### 1. Télécharger les fichiers
- Téléchargez tous les fichiers de ce projet sur votre ordinateur
- Ou utilisez le bouton vert "Code" → "Download ZIP"

 *Assurez-vous d’avoir **Python** installé sur votre ordinateur  
 *Installez les bibliothèques nécessaires :  

```bash
pip install -r requirements.txt (streamlit pandas...)
```

 - Téléchargez les fichiers `livres.csv` et `analyse_livres.py` dans le même dossier
 - Ouvrez un terminal dans ce dossier et exécutez :

#### 2. Lancer l'application

```bash
streamlit run app.py
```
L'application s'ouvre dans votre navigateur à `http://localhost:8501`

## 📁 Fichiers du projet

```
ViZ_livres/
├── app.py                 # L'application principale
├── livres.csv             # Données des livres
├── requirements.txt       # Liste des dépendances
├── README.md              # Ce fichier
├── viz_livres.png         # Capture d'écran d'analyse
└── images/                # Images de couverture
    ├── petit_prince.jpg
    ├── orgueil_prejuges.jpg
    └── ...
```

## Données requises
Votre fichier `livres.csv` doit avoir ces colonnes  :
```
- `Titre` : Nom du livre
- `Auteur` : Auteur du livre  
- `Genre` : Genre littéraire
- `Annee` : Année de publication
- `Epoque` : Classique/Moderne/Contemporaine
- `Fiction` : Fiction/Non-fiction
- `SourceURL` : Lien vers la source (optionnel)
```

## 🎨 Personnaliser l'application

### Ajouter vos livres :
1. Modifiez le fichier `livres.csv`
2. Ajoutez vos images dans le dossier `images/`
3. Relancez l'application

## 🛠️ Technologies utilisées

- **Python** - Le langage de programmation
- **Streamlit** - Pour créer l'interface web
- **Plotly** - Pour les graphiques interactifs
- **Pandas** - Pour gérer les données

## 🎯 Fonctionnalités
- **Affichage des livres** avec images de couverture
- **Filtres** par genre et époque
- **Statistiques** simples de la collection
- **Graphiques** de répartition
- **Tableau** des données
    
## 🤝 Aide et contribution

- 🐛 **Un bug ?** Ouvrez une "Issue"
- 💡 **Une idée ?** Proposez une amélioration
- ⭐ **Ça vous plaît ?** Mettez une étoile !

## 👤 Auteur 

 **Nathan ZOUHOU**  GitHub: [@InsedayZ](https://github.com/InsedayZ)

---
