import joblib
from pyod.models.iforest import IForest
from tensorflow.keras import layers, models
from preprocess import load_logs, extract_features

def train_isolation_forest(data_path):
    df, X = load_logs("data/UNSW-NB15.csv")
    clf = IForest()
    clf.fit(X)
    joblib.dump(clf, "models/isolation_forest.pkl")

def train_autoencoder(data_path):
    df, X = load_logs("data/UNSW-NB15.csv")
    input_dim = X.shape[1]

    model = models.Sequential([
        layers.Input(shape=(input_dim,)),
        layers.Dense(16, activation="relu"),
        layers.Dense(8, activation="relu"),
        layers.Dense(16, activation="relu"),
        layers.Dense(input_dim, activation="sigmoid")
    ])
    model.compile(optimizer="adam", loss="mse")
    model.fit(X, X, epochs=10, batch_size=32, validation_split=0.2)

    model.save("models/autoencoder.h5")

if __name__ == "__main__":
    train_isolation_forest("data/sample_logs.csv")
    train_autoencoder("data/sample_logs.csv")
