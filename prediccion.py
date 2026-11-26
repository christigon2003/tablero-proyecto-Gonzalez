import numpy as np
import pandas as pd
from sklearn.dummy import DummyClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.metrics import accuracy_score, brier_score_loss, roc_auc_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler


def evaluar_pronostico(df: pd.DataFrame) -> dict:
    """Evalúa un RandomForestClassifier contra DummyClassifier en datos de prueba no vistos (test)."""
    candidatas = [
        "Age", "Experience", "Income", "Family", "CCAvg",
        "Education", "Mortgage", "Securities Account", "CD Account", "Online", "CreditCard",
    ]
    features = [c for c in candidatas if c in df.columns]
    X = df[features]
    y = df["Personal Loan"].astype(int)

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.25, random_state=42, stratify=y
    )

    preprocesador = Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler()),
    ])

    baseline = Pipeline([
        ("prep", preprocesador),
        ("clf", DummyClassifier(strategy="most_frequent")),
    ])
    modelo = Pipeline([
        ("prep", preprocesador),
        ("clf", RandomForestClassifier(n_estimators=200, max_depth=8, random_state=42)),
    ])

    baseline.fit(X_train, y_train)
    modelo.fit(X_train, y_train)

    prob_base = np.full(len(y_test), float(y_train.mean()))
    prob_mod = modelo.predict_proba(X_test)[:, 1]

    err_base = float(brier_score_loss(y_test, prob_base))
    err_mod = float(brier_score_loss(y_test, prob_mod))
    auc_base = float(roc_auc_score(y_test, prob_base))
    auc_mod = float(roc_auc_score(y_test, prob_mod))
    acc_base = float(accuracy_score(y_test, baseline.predict(X_test)))
    acc_mod = float(accuracy_score(y_test, modelo.predict(X_test)))

    gana = (err_mod < err_base) and (auc_mod > auc_base)
    return {
        "err_base": err_base,
        "err_mod": err_mod,
        "auc_base": auc_base,
        "auc_mod": auc_mod,
        "acc_base": acc_base,
        "acc_mod": acc_mod,
        "gana": gana,
    }


def veredicto(res: dict) -> str:
    if res["gana"]:
        return (
            f"LE GANA a la línea base en test (datos no vistos): "
            f"Error Brier {res['err_mod']:.4f} vs. {res['err_base']:.4f} (baseline) | "
            f"ROC-AUC {res['auc_mod']:.3f} vs. {res['auc_base']:.3f} | "
            f"Accuracy {res['acc_mod']*100:.1f}% vs. {res['acc_base']*100:.1f}%."
        )
    return (
        f"NO le gana a la línea base en test: "
        f"Error Brier {res['err_mod']:.4f} vs. {res['err_base']:.4f} | "
        f"ROC-AUC {res['auc_mod']:.3f} vs. {res['auc_base']:.3f}."
    )
