
1. Quel est le meilleur des 3 modèles ? Peut-on le prouver ?
-> Git vous aide donc à suivre vos expérimentations, mais il n'évalue pas lui-même la qualité des modèles.

2. Peut-on redonner exactement le modèle de l'Essai 1 ?
->Oui, si vous avez enregistré les modifications dans Git via un commit, vous pouvez utiliser la commande `git checkout COMMIT_ID -- churn_model.ipynb` pour revenir à cette version.

3. Un camarade peut-il reproduire notre travail sur une autre machine ?
->Oui, il est possible d'obtenir une copie du projet en utilisant: git clone https://github.com/username/mlops-churn-tp1.git