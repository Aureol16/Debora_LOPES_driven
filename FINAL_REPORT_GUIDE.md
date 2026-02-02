# Guide : Générer le rapport final (PPTX) avec graphiques

Ce guide explique comment utiliser `final_report_generator.py` pour produire un rapport PowerPoint contenant les graphiques générés à partir des fichiers CSV du dossier `DATA/`.

Prérequis
- Python 3.8+
- Environnement virtuel activé et dépendances installées (`requirements.txt`).

Installation
```powershell
cd "c:\Users\T-Plug\Desktop\data\data-driven-1"
& .\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Exécution
```powershell
python final_report_generator.py
```

Résultats
- Le script crée le dossier `output/` (s'il n'existe pas) et génère :
  - `output/*.png` : images des graphiques (time_series.png, event_distribution.png, top10_items.png, heatmap.png, funnel.png)
  - `output/final_report.pptx` : PowerPoint final contenant un slide titre, résumé, chaque graphique sur une diapositive, et une diapositive de conclusion.

Remarques
- Si un graphique ne peut pas être généré (colonne manquante, timestamps invalides), le script affiche un avertissement et continue.
- Pour inclure des images Plotly dans le PPTX, installez `kaleido` (`pip install kaleido`) et modifiez le script pour sauvegarder les figures Plotly en PNG.
- Les textes et styles dans la présentation sont basiques ; vous pouvez ouvrir `final_report.pptx` et ajuster le template selon vos préférences.

## Générer un PDF

Si vous préférez un PDF final, exécutez d'abord `final_report_generator.py` (génère les PNG et le PPTX), puis lancez :

```powershell
python final_report_to_pdf.py
```

Cela produira `output/final_report.pdf` en combinant les PNG générés. Assurez-vous d'avoir `Pillow` et `img2pdf` installés (inclus dans `requirements.txt`).

Support
- Si vous souhaitez que je génère le PPTX pour vous et que vous m'autorisiez à exécuter le script ici, dites-le. Sinon, lancez le script sur votre machine et envoyez-moi les fichiers générés si vous souhaitez que j'améliore la mise en page.
