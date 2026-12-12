# 🐞 Bug Predictor

Application web qui **prédit les fichiers Python à risque de bugs** à partir de métriques de code, pour aider à savoir quoi relire et tester en priorité.

## Fonctionnalités
- Analyse d'un code collé dans l'interface
- Import de fichiers `.py` ou d'une archive `.zip`
- Analyse d'un dépôt Git (URL GitHub ou chemin local)
- Niveau de risque par fichier : faible, moyen ou élevé
- API REST

## Comment ça marche
1. **Extraction** de 16 métriques avec *radon* : taille, complexité cyclomatique, Halstead, maintenabilité.
2. **Étiquetage** : un fichier est considéré « buggé » s'il a été modifié par au moins 2 commits correctifs.
3. **Comparaison** de 4 modèles : régression logistique, Random Forest, Gradient Boosting et réseau de neurones.
4. **Prédiction** avec le modèle retenu, le Random Forest.

Jeu de données : 1 111 fichiers Python issus de 9 dépôts open source.

## Résultats (jeu de test)
| Exactitude | Précision | Rappel | F1 | ROC AUC |
|---|---|---|---|---|
| 0,72 | 0,63 | 0,78 | 0,70 | 0,81 |

![Comparaison des modèles](reports/model_comparison.png)
![Courbes ROC et précision-rappel](reports/roc_pr_curves.png)

## Technologies
Python · Flask · scikit-learn · pandas · radon · pytest · Docker

## Installation
```bash
python -m venv .venv
source .venv/Scripts/activate    # Linux/macOS : source .venv/bin/activate
pip install -r requirements.txt
python run.py
```
Ouvrir ensuite http://127.0.0.1:5000

Réentraîner le modèle : `python train.py --data data/git_dataset.csv`

Lancer les tests : `pytest`

## Structure
    app/        API et interface web
    core/       jeu de données et modèles
    pipeline/   entraînement, évaluation, prédiction
    utils/      métriques, prétraitement, analyse Git
    scripts/    construction du jeu de données
    tests/      tests automatisés

## Limites
L'étiquetage par les messages de commit est une approximation. Une probabilité élevée indique un risque, pas la présence certaine d'un bug.

## Équipe
GARBOUNE Salma · BEN RAZZOUQ Khadija · EL HACHEMY Fadwa
Master IA, FSSM, Université Cadi Ayyad
