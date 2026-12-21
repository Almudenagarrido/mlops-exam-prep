import pandas as pd
from sklearn import datasets
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import joblib
import mlflow
import mlflow.sklearn

# Load the dataset
iris = datasets.load_iris()
X = iris.data
y = iris.target

# Start an MLflow run
with mlflow.start_run():
    # Split data into train and test sets
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.3, random_state=42
    )

    # Initialise and train the model
    model = RandomForestClassifier(n_estimators=200, random_state=42)
    model.fit(X_train, y_train)

    # Predict and compute accuracy
    y_pred = model.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)

    # Save the trained model to a .pkl file
    joblib.dump(model, 'model.pkl')

    # Log the model, parameters and metrics with MLflow
    mlflow.sklearn.log_model(model, "random-forest-model", skops_trusted_types=["sklearn.tree._tree.Tree"])
    mlflow.log_param("n_estimators", 200)
    mlflow.log_metric("accuracy", accuracy)

    print(f"Modelo entrenado y precisión: {accuracy:.4f}")
    print("Experimento registrado con MLflow.")