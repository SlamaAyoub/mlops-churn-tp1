**********************************
TP2
**********************************

1. Quel est le meilleur des 3 modèles ? Peut-on le prouver ?
-> Git vous aide donc à suivre vos expérimentations, mais il n'évalue pas lui-même la qualité des modèles.

2. Peut-on redonner exactement le modèle de l'Essai 1 ?
->Oui, si vous avez enregistré les modifications dans Git via un commit, vous pouvez utiliser la commande `git checkout COMMIT_ID -- churn_model.ipynb` pour revenir à cette version.

3. Un camarade peut-il reproduire notre travail sur une autre machine ?
->Oui, il est possible d'obtenir une copie du projet en utilisant: git clone https://github.com/username/mlops-churn-tp1.git

**********************************
TP3
**********************************

1. Quel est le meilleur des 3 modèles ? Peut-on le prouver ?
->Grâce à MLflow, nous pouvons comparer les résultats des trois expériences (Expérience 1, Expérience 2, Expérience 3) en nous basant sur la valeur du score F1.

2. Peut-on redonner exactement le modèle de l'Essai 1 ?
->Oui, car MLflow enregistre le modèle au sein de l'exécution (« Run »). Il est possible de le récupérer en utilisant : `model = mlflow.sklearn.load_model("runs:/<run_id>/model")`.

3. Un camarade peut-il reproduire notre travail sur une autre machine ?
->Oui, en partie : Git conserve le code, tandis que MLflow sauvegarde les configurations des expériences, les résultats et le modèle. Par ailleurs, les versions des bibliothèques peuvent être enregistrées dans un fichier `requirements.txt`.