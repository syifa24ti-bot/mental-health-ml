"""
pipeline.py
Seluruh logika data + model (tanpa Streamlit).
Langkah-langkahnya SAMA dengan notebook Progress 1 dan 2:
cleaning -> feature engineering -> encoding -> split 80:20 -> scaling -> training.
"""
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.dummy import DummyClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (accuracy_score, confusion_matrix, f1_score,
                             precision_score, recall_score, roc_auc_score)
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

DATA_PATH = Path(__file__).parent / "survey.csv"

MALE = ["male", "m", "make", "man", "cis male", "cis man", "male (cis)",
        "maile", "mal", "msle", "malr", "mail"]
FEMALE = ["female", "f", "woman", "femake", "cis female", "cis-female/femme",
          "female (cis)", "femail"]
EMP_ORDER = {"1-5": 1, "6-25": 2, "26-100": 3, "100-500": 4,
             "500-1000": 5, "More than 1000": 6}
TOP_COUNTRY = ["United States", "United Kingdom", "Canada", "Germany"]
AGE_BINS = [17, 25, 35, 45, 100]
AGE_LABELS = ["18-25", "26-35", "36-45", "46+"]
BINARY_COLS = ["self_employed", "family_history", "remote_work",
               "tech_company", "obs_consequence"]
NUM_COLS = ["Age", "no_employees"]
TARGET = "treatment"
DROP_COLS = ["Timestamp", "Country", "state"]


def clean_gender(x):
    x = str(x).strip().lower()
    if x in MALE:
        return "Male"
    if x in FEMALE:
        return "Female"
    return "Other"


def clean_data(raw: pd.DataFrame) -> pd.DataFrame:
    """Tahap Data Cleaning (Progress 1)."""
    df = raw.copy().drop(columns=["comments"])
    age = pd.to_numeric(df["Age"], errors="coerce")
    df["Age"] = age.where(age.between(18, 100))          # usia tidak valid -> NaN
    df["Age"] = df["Age"].fillna(df["Age"].median())     # isi dengan median
    df["Gender"] = df["Gender"].apply(clean_gender)
    df["self_employed"] = df["self_employed"].fillna(df["self_employed"].mode()[0])
    df["work_interfere"] = df["work_interfere"].fillna("Unknown")
    return df


def engineer(df: pd.DataFrame) -> pd.DataFrame:
    """Feature engineering + encoding ordinal/biner (Progress 1)."""
    df = df.copy()
    df["Age"] = df["Age"].astype(int)
    df["Age_group"] = pd.cut(df["Age"], bins=AGE_BINS, labels=AGE_LABELS)
    if "Country_group" not in df.columns:
        df["Country_group"] = df["Country"].where(df["Country"].isin(TOP_COUNTRY), "Other")
    df["no_employees"] = df["no_employees"].map(EMP_ORDER)
    for c in BINARY_COLS:
        df[c] = df[c].map({"Yes": 1, "No": 0})
    return df


def _metrics(y_true, y_pred, proba=None):
    out = {
        "Accuracy": accuracy_score(y_true, y_pred),
        "Precision": precision_score(y_true, y_pred, zero_division=0),
        "Recall": recall_score(y_true, y_pred),
        "F1-Score": f1_score(y_true, y_pred),
    }
    out["ROC-AUC"] = roc_auc_score(y_true, proba) if proba is not None else np.nan
    return out


def _new_models():
    return {
        "Baseline (Dummy)": DummyClassifier(strategy="most_frequent"),
        "Logistic Regression": LogisticRegression(max_iter=1000, random_state=42),
        "Random Forest": RandomForestClassifier(n_estimators=100, random_state=42),
    }


def build_bundle():
    """Latih semua model dan kembalikan semua yang dibutuhkan aplikasi."""
    raw = pd.read_csv(DATA_PATH)
    clean = clean_data(raw)
    fe = engineer(clean).drop(columns=DROP_COLS)
    fe[TARGET] = fe[TARGET].map({"Yes": 1, "No": 0})

    cat_cols = [c for c in fe.columns if c not in NUM_COLS + BINARY_COLS + [TARGET]]
    enc = pd.get_dummies(fe, columns=cat_cols, drop_first=True, dtype=int)

    X, y = enc.drop(columns=[TARGET]), enc[TARGET]
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, stratify=y, random_state=42)
    X_train, X_test = X_train.copy(), X_test.copy()

    scaler = StandardScaler()
    X_train[NUM_COLS] = scaler.fit_transform(X_train[NUM_COLS])
    X_test[NUM_COLS] = scaler.transform(X_test[NUM_COLS])

    models = _new_models()
    rows, cms = [], {}
    for name, m in models.items():
        m.fit(X_train, y_train)
        pred = m.predict(X_test)
        proba = m.predict_proba(X_test)[:, 1] if name != "Baseline (Dummy)" else None
        row = {"Model": name, **_metrics(y_test, pred, proba),
               "Akurasi Latih": m.score(X_train, y_train)}
        rows.append(row)
        cms[name] = confusion_matrix(y_test, pred)
    metrics = pd.DataFrame(rows).set_index("Model")

    # Eksperimen tanpa work_interfere
    wi = [c for c in X_train.columns if c.startswith("work_interfere")]
    nw_rows = []
    for name in ["Logistic Regression", "Random Forest"]:
        m = _new_models()[name]
        m.fit(X_train.drop(columns=wi), y_train)
        p = m.predict(X_test.drop(columns=wi))
        nw_rows.append({"Model": name,
                        "Accuracy": accuracy_score(y_test, p),
                        "F1-Score": f1_score(y_test, p)})
    no_wi = pd.DataFrame(nw_rows).set_index("Model")

    lr, rf = models["Logistic Regression"], models["Random Forest"]
    coef = pd.Series(lr.coef_[0], index=X.columns)
    imp = pd.Series(rf.feature_importances_, index=X.columns)

    return {
        "clean": clean, "fe": fe, "models": models, "scaler": scaler,
        "feature_cols": list(X.columns), "cat_cols": cat_cols,
        "metrics": metrics, "cms": cms, "no_wi": no_wi,
        "coef": coef, "imp": imp,
        "shape": {"train": X_train.shape, "test": X_test.shape},
    }


def encode_input(bundle, inputs: dict) -> pd.DataFrame:
    """Ubah 1 baris input mentah menjadi 48 fitur yang siap dipakai model."""
    row = engineer(pd.DataFrame([inputs]))
    row = pd.get_dummies(row, columns=bundle["cat_cols"], drop_first=False, dtype=int)
    row = row.reindex(columns=bundle["feature_cols"], fill_value=0)
    row[NUM_COLS] = bundle["scaler"].transform(row[NUM_COLS])
    return row


def predict_one(bundle, model_name: str, inputs: dict):
    x = encode_input(bundle, inputs)
    model = bundle["models"][model_name]
    proba = float(model.predict_proba(x)[0, 1])
    contrib = None
    if model_name == "Logistic Regression":
        contrib = pd.Series(model.coef_[0] * x.iloc[0].values, index=x.columns)
        contrib = contrib[contrib != 0]
        contrib = contrib.reindex(contrib.abs().sort_values(ascending=False).index)
    return proba, contrib
