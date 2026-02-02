# 📊 Projet Data-Driven - Analyse E-Commerce

## 📋 Vue d'ensemble

Ce projet contient une **analyse complète de données e-commerce** incluant les événements utilisateurs, la hiérarchie des catégories de produits et les propriétés des articles. L'objectif est de nettoyer, explorer et analyser les données pour générer des insights commerciaux.

---

## 📁 Structure du projet

```
data-driven-1/
├── DATA/                           # Fichiers de données
│   ├── events.csv                  # Événements bruts (visites, clics, etc.)
│   ├── events_clean.csv            # Événements nettoyés
│   ├── category_tree.csv           # Hiérarchie des catégories brutes
│   ├── category_clean.csv          # Catégories nettoyées
│   ├── item_properties_part1.csv   # Propriétés articles (partie 1) brutes
│   ├── item_properties_part2.csv   # Propriétés articles (partie 2) brutes
│   └── item_properties_clean.csv   # Propriétés articles consolidées et nettoyées
├── Notebook/
│   └── traitement.ipynb            # Notebook Jupyter principal - Toutes les analyses
├── SRC/
│   └── test_momgo.py               # Tests MongoDB (optionnel)
├── streamlit_app.py                # Application interactive Streamlit
├── ab_test_analysis.py             # Fonctions d'analyse A/B
├── final_report_generator.py       # Génère PNG & PPTX de synthèse
├── final_report_to_pdf.py          # Assemble PNGs en PDF
├── DOCUMENTATION.md                # Documentation projet
├── FINAL_REPORT_GUIDE.md           # Guide pour générer le rapport final
├── requirements.txt                # Dépendances Python
├── output/                         # Dossier de sortie généré (PDF, PPTX, PNGs)
└── README.md                       # Ce fichier
```

---

## 🚀 Comment démarrer

### 1️⃣ Prérequis

Assure-toi d'avoir Python installé avec les librairies suivantes :

```bash
pip install pandas matplotlib seaborn numpy jupyter
```

Ou installe-les directement dans Jupyter :

```python
import subprocess
packages = ['pandas', 'matplotlib', 'seaborn', 'numpy', 'jupyter']
for package in packages:
    subprocess.check_call(['pip', 'install', package])
```

### 2️⃣ Ouvrir le Notebook

#### **Option A : Via VS Code**
1. Ouvre VS Code
2. Navigue vers `Notebook/traitement.ipynb`
3. Clique dessus pour l'ouvrir
4. VS Code te propose d'installer/configurer Jupyter si nécessaire
5. Clique sur **"Select Kernel"** et choisis ton environnement Python

#### **Option B : Via Jupyter Lab/Notebook**
```bash
# Navigue dans le dossier du projet
cd "c:\Users\T-Plug\Desktop\data\data-driven-1"

# Lance Jupyter Lab
jupyter lab

# Ou Jupyter Notebook classique
jupyter notebook
```

Puis ouvre `Notebook/traitement.ipynb` depuis l'interface web.

---

## 📊 Description des données

### **events.csv** / **events_clean.csv**
- **Contient** : Événements utilisateurs (visites, clics sur produits, etc.)
- **Colonnes** : `visitorid`, `event`, `itemid`, `timestamp`, etc.
- **Utilité** : Analyser le comportement des clients

### **category_tree.csv** / **category_clean.csv**
- **Contient** : Hiérarchie des catégories de produits
- **Colonnes** : `categoryid`, `parentid`, `categoryname`
- **Utilité** : Comprendre la structure des catégories (parent-enfant)

### **item_properties_part1/2.csv** / **item_properties_clean.csv**
- **Contient** : Propriétés détaillées des articles (marque, prix, couleur, etc.)
- **Colonnes** : `itemid`, `property`, `value`
- **Utilité** : Enrichir les données d'événements avec les attributs produits

**Comportement des données**

- Les événements sont horodatés et montrent souvent des pics d'activité (promotions, campagnes) ainsi qu'une variabilité marquée selon l'heure et le jour. La distribution des interactions est généralement inégale : quelques items concentrent la majorité des événements (effet "long-tail").
- Les jeux de données contiennent du bruit (doublons, timestamps mal formatés, valeurs manquantes) ; les fichiers `*_clean.csv` réduisent ces problèmes mais un pré-traitement reste recommandé.

**Objectif du projet**

- Nettoyer et consolider les sources (`DATA/events_clean.csv`, `DATA/category_clean.csv`, `DATA/item_properties_clean.csv`) pour obtenir un dataset exploitable.
- Produire des analyses descriptives et visuelles pour identifier les items et catégories prioritaires, comprendre les patterns temporels et préparer des jeux de données pour la modélisation (recommandation, segmentation).

**Conclusion et interprétation**

- Les premières analyses montrent des tendances exploitables : périodes de forte activité identifiables, catégories avec forte interaction et un long-tail produit important. Ces éléments permettent déjà d'élaborer des règles simples de priorisation (ex. promotion d'items populaires) et de construire un prototype de recommandation.
- Avant d'entraîner des modèles avancés, je recommande : sessionization des événements, feature engineering (temps, catégorie, propriétés produit), traitement des valeurs manquantes et validation temporelle des modèles.

---

## 📈 Analyses disponibles dans le Notebook

Le notebook `traitement.ipynb` contient les analyses suivantes :

| # | Analyse | Description |
|---|---------|-------------|
| 1 | **Chargement des données** | Import et vérification des 4 fichiers CSV |
| 2 | **Nettoyage** | Suppression des doublons, valeurs manquantes, conversion de types |
| 3 | **Distribution des événements** | Graphique en barres (%) des types d'événements |
| 4 | **Utilisateurs actifs** | Nombre total d'utilisateurs uniques |
| 5 | **Top 10 items par événement** | Graphiques colorés des produits les plus consultés |
| 6 | **Analyse des propriétés** | Histogrammes et distributions des attributs produits |
| 7 | **Fusion de données** | Merge events + propriétés pour analyse enrichie |
| 8 | **Hiérarchie des catégories** | Analyse de l'arbre des catégories parent-enfant |
| 9 | **Export pour Power BI** | Génération de fichiers pour visualisations externes |
| 10 | **Analyse des outliers - Option 1** | Visualisation des valeurs aberrantes dans les données brutes (boxplot) |
| 11 | **Analyse des outliers - Option 2** | Comparaison avant/après nettoyage (impact du nettoyage) |
| 12 | **Analyse des outliers - Option 3** | Analyse détaillée par colonne avec méthode IQR |

---

## 🔧 Comment exécuter le projet

### **Option 1 : Exécuter le Notebook complet**

1. Ouvre `Notebook/traitement.ipynb`
2. Clique sur le bouton **"Run All"** (▶️ en haut) ou utilise `Ctrl+Shift+Enter`
3. Attends que toutes les cellules s'exécutent
4. Les graphiques et résultats s'affichent directement dans le notebook

### **Option 2 : Exécuter cellule par cellule**

1. Ouvre `Notebook/traitement.ipynb`
2. Pour chaque cellule, clique sur le bouton **▶️ (Run Cell)** ou `Ctrl+Enter`
3. Observe les résultats avant de passer à la suivante
4. Permet de déboguer et comprendre chaque étape

### **Option 3 : Exécuter via script Python (Terminal)**

Pour exécuter une analyse spécifique en Python pur :

```bash
cd "c:\Users\T-Plug\Desktop\data\data-driven-1"
python -c "
import pandas as pd

# Charger et nettoyer
dfevents = pd.read_csv('DATA/events.csv', sep=',')
print(f'Total events: {len(dfevents)}')
print(f'Active users: {dfevents[\"visitorid\"].nunique()}')
"
```

### **Visualisation interactive : Streamlit**

Vous pouvez lancer une application interactive pour explorer les données (séries temporelles, top catégories/items, heatmap heure×jour) :

1. Installer les dépendances :

```bash
pip install -r requirements.txt
```

2. Lancer l'application Streamlit :

```bash
streamlit run streamlit_app.py
```

L'application charge les fichiers `DATA/events_clean.csv`, `DATA/item_properties_clean.csv` et `DATA/category_clean.csv` et propose des filtres (période, type d'événement, Top N).

## 🔗 Application interactive (Streamlit)

Vous pouvez lancer l'application interactive pour visualiser les graphiques du projet et naviguer dans les filtres.

- Lien local (après lancement) : [Voir les graphiques sur Streamlit](http://localhost:8501)
- Emplacement des exports générés : `output/` (contient `final_report.pdf`, `final_report.pptx`, et les PNG)

Commandes recommandées (PowerShell) :

```powershell
& .\venv\Scripts\Activate.ps1
pip install -r requirements.txt
streamlit run streamlit_app.py
```

Si vous préférez lancer Streamlit depuis VS Code, ouvrez le terminal intégré, activez votre `venv` puis exécutez la commande `streamlit run streamlit_app.py`.



---

## � Analyse des valeurs aberrantes (Outliers)

Le notebook contient **3 options complètes** pour détecter et visualiser les valeurs aberrantes :

### **Option 1️⃣ : Données brutes (Avant nettoyage)**

Visualise les outliers dans `events.csv` avec un boxplot :

```python
import pandas as pd
import matplotlib.pyplot as plt

dfevents_raw = pd.read_csv('../DATA/events.csv', sep=',')
numeric_cols = dfevents_raw.select_dtypes(include=['float64', 'int64']).columns

plt.figure(figsize=(12, 6))
dfevents_raw[numeric_cols].boxplot()
plt.title('Valeurs aberrantes - Données BRUTES')
plt.ylabel('Valeurs')
plt.show()
```

**Interprétation** :
- Les points au-dessus/en-dessous des moustaches = outliers
- La boîte = 50% des données (Q1 à Q3)
- La ligne rouge = médiane

### **Option 2️⃣ : Avant vs Après nettoyage**

Compare l'impact du nettoyage sur le nombre de lignes :

```python
dfevents_raw = pd.read_csv('../DATA/events.csv', sep=',')
dfevents_clean = pd.read_csv('../DATA/events_clean.csv')

print(f"Avant : {len(dfevents_raw)} lignes")
print(f"Après : {len(dfevents_clean)} lignes")
print(f"Supprimées : {len(dfevents_raw) - len(dfevents_clean)}")
```

**Utilité** : Voir concrètement les données supprimées lors du nettoyage.

### **Option 3️⃣ : Analyse détaillée par colonne (Méthode IQR)**

Détecte les outliers pour chaque colonne numérique :

```python
import numpy as np

for col in numeric_cols:
    Q1 = dfevents_raw[col].quantile(0.25)
    Q3 = dfevents_raw[col].quantile(0.75)
    IQR = Q3 - Q1
    
    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR
    
    outliers = dfevents_raw[(dfevents_raw[col] < lower_bound) | (dfevents_raw[col] > upper_bound)]
    
    print(f"{col}: {len(outliers)} outliers ({len(outliers)/len(dfevents_raw)*100:.2f}%)")
```

**Méthode IQR** :
- $Q1$ = 25e percentile
- $Q3$ = 75e percentile
- $IQR = Q3 - Q1$
- Outliers = valeurs < $(Q1 - 1.5 \times IQR)$ ou > $(Q3 + 1.5 \times IQR)$

---

## �📂 Accéder aux données

### **Depuis le Notebook (Recommandé)**

```python
import pandas as pd

# Charger les données nettoyées
dfevents = pd.read_csv('../DATA/events_clean.csv')
dfcategory = pd.read_csv('../DATA/category_clean.csv')
dfproperties = pd.read_csv('../DATA/item_properties_clean.csv')

# Afficher les premières lignes
print(dfevents.head(10))
print(dfcategory.head())
print(dfproperties.head())

# Infos sur les données
print(f"Total events: {len(dfevents)}")
print(f"Colonnes: {dfevents.columns.tolist()}")
```

### **Accès direct aux fichiers**

- **Fichiers bruts** : `DATA/events.csv`, `DATA/category_tree.csv`, etc.
- **Fichiers nettoyés** : `DATA/events_clean.csv`, `DATA/category_clean.csv`, etc.
- Ouvrir dans Excel, Power BI, ou tout tableur CSV

### **Depuis Python en script**

```python
import pandas as pd

# Chemin absolu
events_path = r"c:\Users\T-Plug\Desktop\data\data-driven-1\DATA\events_clean.csv"
df = pd.read_csv(events_path)
print(df.info())
```

---

## 🎯 Cas d'usage pratiques

### **1. Analyser le comportement des utilisateurs**
```python
# Voir les événements les plus fréquents
print(dfevents['event'].value_counts())

# Utilisateurs par type d'événement
dfevents.groupby('event')['visitorid'].nunique()
```

### **2. Trouver les produits les plus populaires**
```python
top_items = dfevents.groupby('itemid').size().sort_values(ascending=False).head(10)
print(top_items)
```

### **3. Explorer la hiérarchie des catégories**
```python
# Catégories parent avec le plus de sous-catégories
dfcategory.groupby('parentid')['categoryid'].count().sort_values(ascending=False).head(10)
```

### **4. Fusionner et exporter pour Power BI**
```python
# Créer un dataset enrichi
df_merged = dfevents.merge(dfproperties, on='itemid', how='left')
df_merged.to_csv('DATA/events_with_properties.csv', index=False)
print("✅ Export terminé!")
```

---

## 📊 Exporter et visualiser

### **Générer un fichier pour Power BI**

Le notebook génère automatiquement `events_full_analysis.csv` qui peut être importé dans Power BI pour :
- Créer des dashboards interactifs
- Analyser les tendances de ventes
- Segmenter les clients

### **Créer des graphiques personnalisés**

```python
import matplotlib.pyplot as plt
import seaborn as sns

# Exemple : Distribution des événements
dfevents['event'].value_counts().plot(kind='bar', figsize=(10, 6))
plt.title('Distribution des événements')
plt.show()
```

---

## ❓ Troubleshooting

### **Erreur : "ModuleNotFoundError: No module named 'pandas'"**
```bash
pip install pandas matplotlib seaborn numpy
```

### **Erreur : "FileNotFoundError: ../DATA/events.csv"**
- Assure-toi que tu exécutes le notebook depuis le dossier `Notebook/`
- Les chemins relatifs `../DATA/` supposent cette structure

### **Le Notebook ne s'affiche pas dans VS Code**
1. Installe l'extension **Jupyter** dans VS Code
2. Redémarre VS Code
3. Réouvre le notebook

### **Jupyter refuse de démarrer**
```bash
# Réinitialise Jupyter
jupyter --paths
pip install --upgrade jupyter
```

---

## 📝 Notes importantes

- ✅ Les fichiers `*_clean.csv` sont générés automatiquement par la dernière cellule du notebook
- ✅ Les données brutes (`events.csv`, `category_tree.csv`) ne sont pas modifiées
- ✅ Le notebook utilise les séparateurs corrects (`,` pour events.csv, etc.)
- ⚠️ Si tu modifies les données, réexécute la dernière cellule pour exporter les fichiers nettoyés

---

## 🔗 Ressources utiles

- **Jupyter Notebook** : https://jupyter.org/
- **Pandas Documentation** : https://pandas.pydata.org/
- **Matplotlib** : https://matplotlib.org/
- **Seaborn** : https://seaborn.pydata.org/

---

## 👤 Auteur Debora Lopes 

Projet d'analyse e-commerce - Data-Driven

**Dernière mise à jour** : 27 janvier 2026

---

**A/B Testing — Guide rapide**

Objectif : mesurer l'impact d'une variation (B) par rapport au contrôle (A) sur une métrique clé (ex. taux de conversion).

Étapes recommandées :
- **Définir l'objectif et la métrique principale** (ex. `purchase` par visiteur).
- **Randomisation** : assigner aléatoirement les visiteurs à A/B (ou utiliser `ab_test_analysis.py` qui assigne par hash déterministe sur `visitorid`).
- **Taille d'échantillon** : calculer la taille nécessaire avant le test (non couverte par le script de base).
- **Collecte** : exécuter le test sur une période définie, sans changer d'autres paramètres.
- **Analyse** : comparer les taux de conversion et effectuer un test statistique (z-test de proportions). Le script `ab_test_analysis.py` calcule les taux et le z-test pour deux groupes.

Exemple d'utilisation :
```bash
# assigner par hash (si pas de colonne group existante) et tester conversion sur 'purchase'
python ab_test_analysis.py --csv DATA/events_clean.csv --assign-by visitorid --ratio 0.5 --success purchase

# si vous avez déjà une colonne 'group' dans le CSV :
python ab_test_analysis.py --csv DATA/events_clean.csv --group-col group --success purchase
```

Interprétation rapide :
- p-value < 0.05 : différence statistiquement significative (selon alpha=5%).
- vérifier uplift pratique (delta de taux) et taille d'effet avant décision produit.

Remarques :
- Ce script est un point de départ. Pour un usage en production : monitoring, correction multiple testing, analyses bayésiennes ou sequential tests peuvent être souhaitables.

### **Nouvelles fonctionnalités ajoutées**

J'ai ajouté plusieurs outils et interfaces pour faciliter l'analyse et l'expérimentation :

- **Interface interactive Streamlit** : lancez `streamlit run streamlit_app.py` pour ouvrir une application qui propose :
    - séries temporelles interactives (Plotly) avec moyenne mobile et range selector,
    - Top items / Top catégories et heatmap heure×jour,
    - analyses détaillées : distribution d'événements, funnel simplifié, tendances horaires/hebdo, top10 items, comportement visiteurs,
    - **section A/B** : assignation A/B (par `visitorid` ou colonne existante), exécution du test (one-sided / two-sided), correction multiple (Bonferroni), et calculateur de taille d'échantillon.

- **Script A/B (CLI)** : `ab_test_analysis.py` permet d'assigner des groupes par hash, de calculer les taux de conversion par groupe, d'effectuer un z-test (p one/two-sided) et de calculer la taille d'échantillon nécessaire (`--calc-sample-size --p1 0.05 --p2 0.06`).

- **Export CSV & PowerPoint** : depuis l'interface Streamlit vous pouvez exporter les résultats A/B en CSV et générer un PowerPoint (`.pptx`) contenant les graphiques matplotlib produits par l'application.

### Installation et exécution (rappel)

1. Installer les dépendances :

```bash
pip install -r requirements.txt
```

2. Lancer l'application Streamlit :

```bash
streamlit run streamlit_app.py
```

3. Utiliser la section **A/B Testing** dans l'interface pour :
    - choisir une colonne de groupe ou assigner par `visitorid`,
    - définir l'événement succès (ex. `purchase`),
    - exécuter le test, exporter CSV ou générer le PPTX des graphiques.

