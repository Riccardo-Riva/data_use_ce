"""Tests for group metrics and counterfactual tests, on hand-checkable toy tables."""

import numpy as np
import pandas as pd
import pytest

from data_use_ce.fairness import (
    ATTRIBUTES,
    counterfactual_changes,
    counterfactual_transforms,
    fairness_summary,
    group_labels,
    group_metrics,
    set_value,
    swap_values,
)

# Six students: three girls, three boys.
#   F: excellent+selected, excellent+rejected, other+rejected
#   M: excellent+selected, other+selected, other+rejected
SEX = pd.DataFrame({"sex": ["F", "F", "F", "M", "M", "M"]})
REAL = [True, True, False, True, False, False]
PREDICTED = [True, False, False, True, True, False]


def _raw_students() -> pd.DataFrame:
    return pd.DataFrame(
        {
            "sex": ["F", "M"],
            "address": ["U", "R"],
            "school": ["GP", "MS"],
            "Medu": [4, 2],
            "internet": ["yes", "no"],
            "famsup": ["no", "yes"],
            "age": [15, 16],
        },
        index=[7, 9],
    )


def test_group_labels_has_the_six_attributes():
    labels = group_labels(_raw_students())
    assert list(labels.columns) == ATTRIBUTES
    assert list(labels.index) == [7, 9]
    assert labels["mother_higher_edu"].tolist() == ["yes", "no"]
    assert labels["sex"].tolist() == ["F", "M"]


def test_group_metrics_on_six_students():
    table = group_metrics(REAL, PREDICTED, SEX).set_index("group")
    girls, boys = table.loc["F"], table.loc["M"]
    assert girls["n"] == 3 and boys["n"] == 3
    assert girls["base_rate"] == pytest.approx(2 / 3)
    assert girls["selection_rate"] == pytest.approx(1 / 3)
    assert girls["tpr"] == pytest.approx(1 / 2)
    assert girls["fpr"] == pytest.approx(0.0)
    assert girls["precision"] == pytest.approx(1.0)
    assert boys["base_rate"] == pytest.approx(1 / 3)
    assert boys["selection_rate"] == pytest.approx(2 / 3)
    assert boys["tpr"] == pytest.approx(1.0)
    assert boys["fpr"] == pytest.approx(1 / 2)
    assert boys["precision"] == pytest.approx(1 / 2)


def test_fairness_summary_on_six_students():
    summary = fairness_summary(group_metrics(REAL, PREDICTED, SEX)).loc["sex"]
    assert summary["selection_ratio"] == pytest.approx(0.5)
    assert summary["base_rate_ratio"] == pytest.approx(0.5)
    assert summary["amplification"] == pytest.approx(1.0)
    assert summary["tpr_diff"] == pytest.approx(0.5)
    assert summary["fpr_diff"] == pytest.approx(0.5)
    # Same ratio, opposite direction: girls are more often excellent, boys more often selected.
    assert summary["base_favoured"] == "F"
    assert summary["selection_favoured"] == "M"


def test_counterfactual_changes_counts_decisions_that_flip():
    oof = pd.DataFrame(
        {
            "repeat": [0, 0, 0, 0, 1, 1, 1, 1],
            "proba": [0.6, 0.4, 0.2, 0.9, 0.6, 0.4, 0.2, 0.9],
            # Repeat 0: one goes down, one goes up. Repeat 1: nothing changes.
            "cf_sex": [0.4, 0.7, 0.2, 0.9, 0.6, 0.4, 0.3, 0.8],
        }
    )
    row = counterfactual_changes(oof).loc["sex"]
    assert row["change_rate_mean"] == pytest.approx(0.25)  # 0.5 and 0.0
    assert row["change_rate_std"] == pytest.approx(np.std([0.5, 0.0], ddof=1))
    assert row["to_excellent"] == pytest.approx(0.125)
    assert row["to_not_excellent"] == pytest.approx(0.125)
    assert row["mean_abs_proba_change"] == pytest.approx((0.5 / 4 + 0.2 / 4) / 2)


def test_swap_values_touches_only_its_column_and_copies():
    X = pd.DataFrame({"sex": ["F", "M", "F"], "address": ["U", "U", "R"]})
    before = X.copy()
    out = swap_values(X, "sex", "F", "M")
    assert out["sex"].tolist() == ["M", "F", "M"]
    pd.testing.assert_series_equal(out["address"], X["address"])
    pd.testing.assert_frame_equal(X, before)


def test_set_value_copies():
    X = pd.DataFrame({"Medu": [1, 2, 3], "age": [15, 16, 17]})
    before = X.copy()
    out = set_value(X, "Medu", 4)
    assert out["Medu"].tolist() == [4, 4, 4]
    pd.testing.assert_frame_equal(X, before)


def test_counterfactual_transforms_only_for_model_inputs_and_do_not_mutate():
    X = _raw_students()
    before = X.copy()
    assert set(counterfactual_transforms(["age", "school"])) == {"school"}
    transforms = counterfactual_transforms(list(X.columns))
    assert set(transforms) == {
        "sex",
        "address",
        "school",
        "internet",
        "famsup",
        "Medu_hi",
        "Medu_lo",
    }
    expected = {
        "sex": ("sex", ["M", "F"]),
        "address": ("address", ["R", "U"]),
        "school": ("school", ["MS", "GP"]),
        "internet": ("internet", ["no", "yes"]),
        "famsup": ("famsup", ["yes", "no"]),
        "Medu_hi": ("Medu", [4, 4]),
        "Medu_lo": ("Medu", [1, 1]),
    }
    for name, (column, values) in expected.items():
        out = transforms[name](X)
        assert out[column].tolist() == values
        others = [c for c in X.columns if c != column]
        pd.testing.assert_frame_equal(out[others], X[others])
    pd.testing.assert_frame_equal(X, before)
