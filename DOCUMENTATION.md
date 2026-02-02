# Documentation complète — Projet Data-Driven

Ce document décrit pas à pas l'ensemble du workflow du dépôt « data-driven-1 » : préparation des données, analyses, interface interactive, tests A/B, exports et bonnes pratiques.

## 1. Vue d'ensemble
- Objectif : nettoyer et analyser des données e‑commerce (événements, catégories, propriétés d'items), produire visualisations et piloter des expérimentations A/B.
- Principaux composants :
  - `DATA/` : CSV sources et fichiers nettoyés (`*_clean.csv`).
  - `Notebook/traitement.ipynb` : notebook principal pour exploration & nettoyage.
  - `streamlit_app.py` : application interactive pour visualisations et analyses (séries, Tops, heatmap, A/B).
  - `ab_test_analysis.py` : helpers CLI pour A/B (assignation, conversion, z-test, sample size).
  - `requirements.txt` : dépendances Python.

## 2. Prérequis & installation
1. Installer Python (3.8+ recommandé) et créer un environnement virtuel :

```powershell
cd "c:\Users\T-Plug\Desktop\data\data-driven-1"
python -m venv venv
& .\venv\Scripts\Activate.ps1
pip install --upgrade pip
pip install -r requirements.txt
```

2. Packages principaux : `pandas`, `numpy`, `matplotlib`, `seaborn`, `streamlit`, `plotly`, `scipy`, `python-pptx`.

Remarque : si `plotly` n'est pas disponible, l'application contient des fallbacks pour la plupart des visuels, mais l'expérience interactive est limitée.

## 3. Structure des données
- `DATA/events.csv` / `DATA/events_clean.csv` : événements (colonnes typiques : `visitorid`, `event`, `itemid`, `timestamp`).
- `DATA/category_tree.csv` / `DATA/category_clean.csv` : arborescence des catégories (`categoryid`, `parentid`, `categoryname`).
- `DATA/item_properties_*.csv` / `DATA/item_properties_clean.csv` : propriétés d'items (`itemid`, `property`, `value`).

## 4. Nettoyage et notebook
- Ouvrez `Notebook/traitement.ipynb` pour :
  - charger les CSV bruts,
  - détecter et corriger timestamps, types et doublons,
  - consolider `item_properties` et `category` si nécessaire,
  - exporter les fichiers nettoyés `*_clean.csv` (dernière cellule du notebook).

Conseils de nettoyage :
- Normaliser `itemid`, `visitorid` en strings.
- Convertir timestamps avec `pd.to_datetime(..., errors='coerce')` et filtrer valeurs manquantes.
- Sessionization si vous calculez métriques par session.

## 5. Application interactive Streamlit
Fichier principal : `streamlit_app.py`.

Lancement :
```powershell
& .\venv\Scripts\Activate.ps1
streamlit run streamlit_app.py
```

Fonctionnalités :
- Filtrage par période et types d'événements.
- Visualisations :
  - Évolution temporelle interactive (Plotly) avec moyenne mobile et bande ±1σ,
  - Top items / Top catégories (barplots),
  - Heatmap heure × jour,
  - Distribution des types d'événements, funnel simplifié,
  - Tendances horaires et hebdomadaires,
  - Top 10 produits, distribution par visiteur.
- Section **A/B Testing** :
  - assignation par `visitorid` (hash déterministe) ou utilisation d'une colonne de groupe existante,
  - exécution du test (one/two-sided), option de correction multiple (Bonferroni), affichage du z, p-value, delta,
  - calculateur de taille d'échantillon (baseline `p1` et lift attendu),
  - export des résultats A/B en CSV et génération d'un PowerPoint `.pptx` contenant les figures matplotlib (dans `output/`).

Notes d'usage UI :
- Si `plotly` n'est pas installé, exécutez `pip install plotly` ou installez tout `pip install -r requirements.txt`.
- Les boutons d'export sauvegardent les fichiers dans `output/`.

## 6. A/B testing — CLI & logique
Fichier principal : `ab_test_analysis.py`.

Principales fonctions :
- `assign_groups_by_hash(df, id_col='visitorid', ratio=0.5, seed=0)` : assigne A/B de façon déterministe via MD5.
- `compute_conversion(...)` : calcule `n`, `success`, `rate` par groupe et effectue z-test (retourne p-value one/two-sided, delta, z).
- `sample_size_proportions(p1, p2, alpha=0.05, power=0.8)` : approx normal pour estimer n par groupe.

Exemples :
- Assignation + test :
```bash
python ab_test_analysis.py --csv DATA/events_clean.csv --assign-by visitorid --ratio 0.5 --success purchase
```
- Calcul taille :
```bash
python ab_test_analysis.py --calc-sample-size --p1 0.05 --p2 0.06 --alpha 0.05 --power 0.8
```

Interprétation :
- p-value two-sided < 0.05 → différence significative bilatérale.
- p-value one-sided utilisé quand vous avez une hypothèse directionnelle (B > A).
- Après correction multiple (ex. Bonferroni), comparez p_adj au seuil alpha.

## 7. Export & génération PowerPoint
- Depuis l'UI Streamlit, bouton "Générer PowerPoint (PPTX)" :
  - collecte les figures matplotlib générées pendant la session,
  - sauvegarde les images dans `output/` puis crée un fichier `output/ab_results.pptx` contenant chaque figure sur une diapositive.
- Export CSV : bouton "Exporter résultats A/B en CSV" écrit `output/ab_results.csv`.

Prérequis PPTX : `python-pptx` (inclus dans `requirements.txt`).

Limitation : l'export des figures Plotly comme images statiques nécessite `kaleido` (non inclus par défaut). Si vous souhaitez images Plotly dans le PPTX, installez `pip install kaleido`.

## 8. Tests et validation rapide
- Pour valider l'installation :
```bash
python -c "import pandas, numpy, streamlit, plotly, scipy, pptx; print('OK')"
```
- Exécuter rapidement un A/B en local via CLI sur `events_clean.csv` pour vérifier résumés.

## 9. Dépannage fréquent
- `ModuleNotFoundError: No module named 'plotly'` → `pip install plotly`.
- `FileNotFoundError` sur CSV → vérifier chemins et exécuter le notebook pour regénérer `*_clean.csv`.
- Graphiques vides → vérifier colonnes `timestamp`, `event`, `itemid`, `visitorid` dans `events_clean.csv`.

## 10. Bonnes pratiques & prochaines étapes
- Toujours séparer jeu de test/entraînement si vous passez à la modélisation.
- Monitorer les tests A/B en continu et appliquer corrections pour tests multiples si plusieurs expériences sont menées.
- Envisager : analyses bayésiennes, tests séquentiels (périodes variables), segmentation par cohortes, détection d’effets d’interaction.

## 11. Répertoire de sortie
- `output/` (créé par l'application) : contient `ab_results.csv`, `ab_results.pptx` et images PNG extraites.

---

