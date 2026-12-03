
# ===== 1. Importer les bibliothèques =====

import mlflow
import mlflow.sklearn


# ===== 2. Se connecter à la base du Registry (celle du TP4) =====

mlflow.set_tracking_uri("sqlite:///mlflow.db")


# ===== 3. Charger le champion depuis le Registry =====

model = mlflow.sklearn.load_model(
    "models:/churn-model@champion"
)


# ===== 4. L'écrire dans un dossier ordinaire : "model" =====

# serialization_format="cloudpickle" :
# même format qu'aux TP3 et TP4

# Ce dossier sera copié dans l'image Docker.
# L'image n'aura plus besoin du Registry.

mlflow.sklearn.save_model(
    model,
    "model",
    serialization_format="cloudpickle"
)


# ===== 5. Afficher le résultat =====

print("Champion exporté dans le dossier model/")
