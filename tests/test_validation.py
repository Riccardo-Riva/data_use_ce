"""Tests for nested cross-validation, metrics and baselines, on tiny synthetic tables."""

import numpy as np
import pandas as pd
import pytest
from sklearn.base import clone
from sklearn.model_selection import GridSearchCV
from sklearn.neural_network import MLPClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier

from data_use_ce.modeling import make_preprocessor
from data_use_ce.validation import (
    BASELINES,
    METRICS,
    BalancedMLPClassifier,
    baseline_metrics,
    classification_metrics,
    nested_cv,
    repeat_metrics,
)


def _toy(n: int = 40, seed: int = 0) -> tuple[pd.DataFrame, pd.Series]:
    """n students, a quarter excellent; x is informative, sex is noise. Index starts at 100."""
    rng = np.random.default_rng(seed)
    y = pd.Series([True] * (n // 4) + [False] * (n - n // 4), name="Excellent")
    X = pd.DataFrame(
        {"x": y * 2.0 + rng.normal(0, 1, n), "sex": rng.choice(["F", "M"], n)},
    )
    X.index = y.index = range(100, 100 + n)
    return X, y


def _tree(X):
    return make_pipeline(
        make_preprocessor(X, list(X.columns)),
        DecisionTreeClassifier(class_weight="balanced", random_state=0),
    )


GRID = {"decisiontreeclassifier__max_depth": [1, 2]}


def test_nested_cv_output_shape_and_columns():
    X, y = _toy()
    oof, fits = nested_cv(_tree(X), X, y, GRID, n_splits=4, n_repeats=3)
    assert list(oof.columns) == ["repeat", "fold", "student", "proba", "predicted"]
    assert len(oof) == 3 * len(X)
    assert len(fits) == 3 * 4
    assert {f["best_params"]["decisiontreeclassifier__max_depth"] for f in fits} <= {1, 2}
    assert all(f["fit_seconds"] >= 0 for f in fits)
    assert ((oof["proba"] >= 0.5) == oof["predicted"]).all()


def test_nested_cv_validates_each_student_once_per_repeat():
    X, y = _toy()
    oof, _ = nested_cv(_tree(X), X, y, GRID, n_splits=4, n_repeats=3)
    for _, block in oof.groupby("repeat"):
        assert sorted(block["student"]) == list(X.index)
    assert set(oof["fold"]) == {0, 1, 2, 3}


def test_nested_cv_is_reproducible_and_splits_do_not_depend_on_features():
    X, y = _toy()
    first, _ = nested_cv(_tree(X), X, y, GRID, n_splits=4, n_repeats=2)
    again, _ = nested_cv(_tree(X), X, y, GRID, n_splits=4, n_repeats=2)
    pd.testing.assert_frame_equal(first, again)
    # Same seed, fewer columns: the same students land in the same folds (paired comparison).
    fewer, _ = nested_cv(_tree(X[["x"]]), X[["x"]], y, GRID, n_splits=4, n_repeats=2)
    assert (fewer["fold"].to_numpy() == first["fold"].to_numpy()).all()


def test_nested_cv_without_grid_fits_the_model_as_it_is():
    X, y = _toy()
    _, fits = nested_cv(_tree(X), X, y, None, n_splits=4, n_repeats=1)
    assert all(f["best_params"] == {} and np.isnan(f["inner_score"]) for f in fits)


def test_nested_cv_stores_counterfactual_probabilities():
    X, y = _toy()
    unchanged = {"same": lambda d: d.copy()}
    oof, _ = nested_cv(_tree(X), X, y, GRID, unchanged, n_splits=4, n_repeats=1)
    assert np.allclose(oof["cf_same"], oof["proba"])


def test_balanced_mlp_is_cloneable_and_works_in_grid_search():
    X, y = _toy()
    model = BalancedMLPClassifier(hidden_layer_sizes=(4,), max_iter=2000, random_state=0)
    copy = clone(model)
    assert isinstance(copy, BalancedMLPClassifier)
    assert copy.get_params() == model.get_params()
    pipe = make_pipeline(StandardScaler(), model)
    search = GridSearchCV(pipe, {"balancedmlpclassifier__alpha": [1e-2, 1.0]}, cv=3)
    search.fit(X[["x"]], y)
    assert search.predict_proba(X[["x"]]).shape == (len(X), 2)


def test_balanced_mlp_gives_both_classes_the_same_total_weight(monkeypatch):
    seen = {}

    def fake_fit(self, X, y, sample_weight=None):
        seen["w"] = sample_weight
        return self

    monkeypatch.setattr(MLPClassifier, "fit", fake_fit)
    y = np.array([True] * 2 + [False] * 6)
    BalancedMLPClassifier().fit(np.zeros((8, 1)), y)
    w = seen["w"]
    # n / (2 * n_class): 8 / 4 = 2 for the excellent, 8 / 12 for the others.
    assert w[y].sum() == pytest.approx(w[~y].sum()) == pytest.approx(4.0)
    assert w[0] == pytest.approx(2.0)


# Five excellent students, then five others; threshold 0.5.
REAL = [True] * 5 + [False] * 5
PROBA = [0.9, 0.8, 0.6, 0.4, 0.3, 0.7, 0.2, 0.1, 0.1, 0.05]


def test_classification_metrics_on_a_hand_computed_example():
    m = classification_metrics(REAL, PROBA)
    assert list(m) == METRICS
    assert (m["tp"], m["fp"], m["fn"], m["tn"]) == (3, 1, 2, 4)
    assert m["accuracy"] == pytest.approx(0.7)
    assert m["recall"] == pytest.approx(0.6)
    assert m["specificity"] == pytest.approx(0.8)
    assert m["balanced_accuracy"] == pytest.approx(0.7)
    assert m["precision"] == pytest.approx(0.75)
    assert m["f1"] == pytest.approx(6 / 9)
    # 25 (excellent, other) pairs; ranked wrongly: 0.6, 0.4 and 0.3 below 0.7 -> 22 / 25.
    assert m["roc_auc"] == pytest.approx(22 / 25)


def test_classification_metrics_nan_when_undefined():
    m = classification_metrics([False, False], [0.1, 0.2])
    assert np.isnan(m["precision"]) and np.isnan(m["recall"]) and np.isnan(m["roc_auc"])


def test_repeat_metrics_uses_the_student_index():
    y = pd.Series(REAL, index=range(10, 20))
    oof = pd.DataFrame(
        {"repeat": [0] * 10 + [1] * 10, "student": list(range(10, 20)) * 2, "proba": PROBA * 2}
    )
    table = repeat_metrics(oof, y)
    assert table["repeat"].tolist() == [0, 1]
    assert table["balanced_accuracy"].tolist() == pytest.approx([0.7, 0.7])


def test_baseline_metrics_expected_values():
    real = [True] * 2 + [False] * 8  # base rate 0.2
    table = baseline_metrics(real, 0.2)
    assert list(table.index) == BASELINES
    never = table.loc["sempre non eccellente"]
    assert never["accuracy"] == pytest.approx(0.8)
    assert never["recall"] == 0 and never["specificity"] == 1 and np.isnan(never["precision"])
    lottery = table.loc["lotteria"]
    # Expected counts: tp 0.4, fp 1.6, fn 1.6, tn 6.4.
    assert lottery["accuracy"] == pytest.approx(0.68)
    assert lottery["recall"] == pytest.approx(0.2)
    assert lottery["precision"] == pytest.approx(0.2)
    assert lottery["balanced_accuracy"] == pytest.approx(0.5)
    assert (table["roc_auc"] == 0.5).all()
