import argparse
import time
import pandas as pd
import mlflow
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestRegressor
from sklearn.pipeline import Pipeline


def main():
    print("Starting training job...")
    start_time = time.time()

    parser = argparse.ArgumentParser()
    parser.add_argument("--n_estimators", type=int, default=15)
    parser.add_argument("--min_samples_split", type=int, default=3)
    args = parser.parse_args()

    # IMPORTANT:
    # - Do NOT call mlflow.start_run()
    # - Do NOT call mlflow.set_experiment()
    # MLflow Projects already manages the run context

    mlflow.sklearn.autolog()

    df = pd.read_csv(
        "https://julie-2-next-resources.s3.eu-west-3.amazonaws.com/"
        "full-stack-full-time/linear-regression-ft/"
        "californian-housing-market-ft/california_housing_market.csv"
    )

    X = df.iloc[:, :-1]
    y = df.iloc[:, -1]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    model = Pipeline(
        steps=[
            ("scaler", StandardScaler()),
            (
                "regressor",
                RandomForestRegressor(
                    n_estimators=args.n_estimators,
                    min_samples_split=args.min_samples_split,
                    random_state=42,
                ),
            ),
        ]
    )

    model.fit(X_train, y_train)

    print("Training completed successfully.")
    print(f"Total time: {time.time() - start_time:.2f}s")


if __name__ == "__main__":
    main()
