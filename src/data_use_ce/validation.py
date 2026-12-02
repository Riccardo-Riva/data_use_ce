"""Nested repeated cross-validation, decision metrics and the baselines they are compared to."""

import time
from collections.abc import Callable, Mapping, Sequence

import numpy as np
import pandas as pd
from sklearn.base import clone
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import GridSearchCV, RepeatedStratifiedKFold, StratifiedKFold
from sklearn.neural_network import MLPClassifier
from sklearn.utils.class_weight import compute_sample_weight

# A student is called "excellent" when the predicted probability reaches this value.
DECISION_THRESHOLD = 0.5
METRICS = [
    "accuracy",
    "balanced_accuracy",
    "precision",
    "recall",
    "specificity",
    "f1",
    "roc_auc",
    "tp",
    "fp",
    "fn",
    "tn",
]
BASELINES = ["sempre non eccellente", "lotteria"]


class BalancedMLPClassifier(MLPClassifier):
    """MLPClassifier that gives both classes the same total weight during training.

    Trees and forests have `class_weight="balanced"`; the network has no such option, so the
    same effect is obtained with sample weights: each student weighs n / (2 * n_class), and
    the few excellent students count as much as the many others. The constructor is the
    parent's, so the class stays clone()-able and works in GridSearchCV.
    """

    def fit(self, X, y, sample_weight=None):
        """Fits the network with balanced sample weights.

        Args:
            X: Training inputs.
            y: Training labels.
            sample_weight: Optional extra weights, multiplied by the balancing weights.

        Returns:
            The fitted classifier.
        """
        weights = compute_sample_weight("balanced", y)
        if sample_weight is not None:
            weights = weights * np.asarray(sample_weight, dtype=float)
        return super().fit(X, y, sample_weight=weights)


def nested_cv(
    model,
    X: pd.DataFrame,
    y: pd.Series,
    param_grid: Mapping[str, Sequence] | None = None,
    counterfactuals: Mapping[str, Callable[[pd.DataFrame], pd.DataFrame]] | None = None,
    n_splits: int = 5,
    n_repeats: int = 10,
    inner_splits: int = 3,
    seed: int = 0,
    scoring: str = "balanced_accuracy",
    n_jobs: int | None = None,
) -> tuple[pd.DataFrame, list[dict]]:
    """Runs repeated stratified K-fold, tuning the model inside every training fold.

    The outer splits depend only on `y`, `n_splits`, `n_repeats` and `seed`, so calls with
    different models or feature sets see the same students in the same folds and their
    results can be compared repeat by repeat. In each repeat every student is validated once.

    Args:
        model: Unfitted estimator with `predict_proba`, for example a pipeline; it is cloned.
        X: Model inputs, one row per student; the index is used as the student id.
        y: Boolean target, aligned with `X`.
        param_grid: Grid for GridSearchCV, with pipeline-prefixed keys. None or empty means no
            tuning: the model is fitted as it is.
        counterfactuals: Name to a function that returns a modified copy of the validation
            inputs; the model's probabilities on that copy are stored as "cf_<name>".
        n_splits: Number of outer folds.
        n_repeats: Number of outer repetitions with different shuffles.
        inner_splits: Number of inner folds used by the grid search.
        seed: Seed of the outer and inner splits.
        scoring: Metric that the grid search maximises.
        n_jobs: Parallel jobs of the grid search.

    Returns:
        A table with one row per (repeat, student): repeat, fold, student, proba, predicted and
        the cf_<name> columns; and a list with one dict per (repeat, fold): repeat, fold,
        best_params, inner_score (NaN without tuning) and fit_seconds.
    """
    outer = RepeatedStratifiedKFold(n_splits=n_splits, n_repeats=n_repeats, random_state=seed)
    inner = StratifiedKFold(n_splits=inner_splits, shuffle=True, random_state=seed)
    counterfactuals = counterfactuals or {}
    rows, fits = [], []
    for i, (train, val) in enumerate(outer.split(X, y)):
        repeat, fold = divmod(i, n_splits)  # the splitter yields one repeat after the other
        start = time.perf_counter()
        if param_grid:
            search = GridSearchCV(
                clone(model), param_grid, scoring=scoring, cv=inner, n_jobs=n_jobs
            )
            fitted = search.fit(X.iloc[train], y.iloc[train]).best_estimator_
            best_params, inner_score = search.best_params_, float(search.best_score_)
        else:
            fitted = clone(model).fit(X.iloc[train], y.iloc[train])
            best_params, inner_score = {}, float("nan")
        seconds = time.perf_counter() - start

        X_val = X.iloc[val]
        proba = fitted.predict_proba(X_val)[:, 1]  # column 1 is the "excellent" class
        block = pd.DataFrame(
            {
                "repeat": repeat,
                "fold": fold,
                "student": X_val.index,
                "proba": proba,
                "predicted": proba >= DECISION_THRESHOLD,
            }
        )
        for name, transform in counterfactuals.items():
            block[f"cf_{name}"] = fitted.predict_proba(transform(X_val))[:, 1]
        rows.append(block)
        fits.append(
            {
                "repeat": repeat,
                "fold": fold,
                "best_params": best_params,
                "inner_score": inner_score,
                "fit_seconds": seconds,
            }
        )
    oof = pd.concat(rows, ignore_index=True).sort_values(["repeat", "student"])
    return oof.reset_index(drop=True), fits


def _ratio(num: float, den: float) -> float:
    return num / den if den else float("nan")


def metrics_from_counts(tp: float, fp: float, fn: float, tn: float) -> dict[str, float]:
    """Computes the threshold metrics from the four cells of the confusion table.

    Counts may be expected (non-integer) values, as for the lottery baseline. A ratio with a
    zero denominator is NaN (for example precision when nobody is selected).

    Args:
        tp: Excellent students selected.
        fp: Non-excellent students selected.
        fn: Excellent students not selected.
        tn: Non-excellent students not selected.

    Returns:
        accuracy, balanced_accuracy, precision, recall, specificity, f1, tp, fp, fn, tn.
    """
    recall = _ratio(tp, tp + fn)
    specificity = _ratio(tn, tn + fp)
    return {
        "accuracy": _ratio(tp + tn, tp + fp + fn + tn),
        "balanced_accuracy": (recall + specificity) / 2,
        "precision": _ratio(tp, tp + fp),
        "recall": recall,
        "specificity": specificity,
        "f1": _ratio(2 * tp, 2 * tp + fp + fn),
        "tp": tp,
        "fp": fp,
        "fn": fn,
        "tn": tn,
    }


def classification_metrics(
    y_true: Sequence[bool], proba: Sequence[float], threshold: float = DECISION_THRESHOLD
) -> dict[str, float]:
    """Computes the metrics of one set of predictions, for example one repeat.

    Args:
        y_true: Real outcome of each student.
        proba: Predicted probability of being excellent.
        threshold: Smallest probability that counts as an "excellent" decision.

    Returns:
        The METRICS, as a dict; roc_auc is NaN if only one class is present.
    """
    real = np.asarray(y_true, dtype=bool)
    proba = np.asarray(proba, dtype=float)
    selected = proba >= threshold
    out = metrics_from_counts(
        int((real & selected).sum()),
        int((~real & selected).sum()),
        int((real & ~selected).sum()),
        int((~real & ~selected).sum()),
    )
    both_classes = 0 < real.sum() < len(real)
    out["roc_auc"] = float(roc_auc_score(real, proba)) if both_classes else float("nan")
    return {name: out[name] for name in METRICS}


def repeat_metrics(oof: pd.DataFrame, y: pd.Series) -> pd.DataFrame:
    """Computes the metrics of each repeat on the out-of-fold predictions of all students.

    Args:
        oof: Output table of `nested_cv`.
        y: Boolean target indexed by student id.

    Returns:
        One row per repeat, with a "repeat" column and the METRICS.
    """
    rows = []
    for repeat, block in oof.groupby("repeat", sort=True):
        row = classification_metrics(y.loc[block["student"]].to_numpy(), block["proba"])
        rows.append({"repeat": repeat, **row})
    return pd.DataFrame(rows)


def baseline_metrics(y_true: Sequence[bool], excellent_share: float) -> pd.DataFrame:
    """Metrics of two models that use no information about the students.

    "sempre non eccellente" never selects anyone. "lotteria" selects each student at random
    with probability `excellent_share` (the excellent share of the training students); its
    values are the expected ones, computed from the expected confusion counts. Both have a
    roc_auc of 0.5, since their scores do not depend on the student.

    Args:
        y_true: Real outcome of each student.
        excellent_share: Selection probability of the lottery, from 0 to 1.

    Returns:
        One row per baseline (index BASELINES), with the METRICS as columns.
    """
    real = np.asarray(y_true, dtype=bool)
    pos, neg = float(real.sum()), float((~real).sum())
    s = excellent_share
    rows = [
        metrics_from_counts(0.0, 0.0, pos, neg),
        metrics_from_counts(s * pos, s * neg, (1 - s) * pos, (1 - s) * neg),
    ]
    for row in rows:
        row["roc_auc"] = 0.5
    return pd.DataFrame(rows, index=BASELINES)[METRICS]
