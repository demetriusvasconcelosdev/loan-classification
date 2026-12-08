import numpy as np
import pandas as pd

from .domain import targets, split_observations


def demo():
    rng = np.random.default_rng(42)
    df = pd.DataFrame(
        rng.normal(size=(600, 5)),
        columns="person_age person_income loan_amnt loan_int_rate credit_score".split(),
    )
    score = df.eval("0.7*person_income + credit_score - loan_amnt") + rng.normal(
        0, 0.45, len(df)
    )
    df["loan_status"] = (score > 0).astype(int)
    return df


def load(path=None):
    df = pd.read_csv(path) if path else demo()
    return split_observations(df)
