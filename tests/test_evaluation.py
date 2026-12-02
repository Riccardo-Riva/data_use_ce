"""Tests for decisions and mistake counts, on hand-computed examples."""

import numpy as np
import pandas as pd
import pytest
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.neural_network import MLPClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier

from data_use_ce.data import TARGET
from data_use_ce.evaluation import (
    admit_above_threshold,
    admit_top_fraction,
    count_mistakes,
    decision_table,
    fixed_places_decisions,
    random_selection_table,
    repeated_mistakes,
)
from data_use_ce.modeling import make_preprocessor

# Three excellent students, then four others. Of the excellent ones, the first and third are
# accepted; of the others, the first is accepted.
REAL = [True, True, True, False, False, False, False]
ADMITTED = [True, False, True, True, False, False, False]


def test_decision_table_counts_each_cell():
    table = decision_table(REAL, ADMITTED)
    assert table.to_numpy().tolist() == [[2, 1], [1, 3]]
    assert list(table.index) == ["Excellent", "Not excellent"]
    assert list(table.columns) == ["Accepted", "Rejected"]


def test_count_mistakes_gives_counts_and_rates():
    mistakes = count_mistakes(REAL, ADMITTED)
    assert mistakes["good_rejected"] == 1
    assert mistakes["bad_accepted"] == 1
    assert mistakes["n_excellent"] == 3
    assert mistakes["n_not_excellent"] == 4
    assert mistakes["good_rejected_rate"] == pytest.approx(1 / 3)
    assert mistakes["bad_accepted_rate"] == pytest.approx(1 / 4)


def test_count_mistakes_rate_is_nan_when_a_class_is_empty():
    mistakes = count_mistakes([False, False], [True, False])
    assert np.isnan(mistakes["good_rejected_rate"])
    assert mistakes["bad_accepted_rate"] == pytest.approx(0.5)


def test_admit_top_fraction_takes_the_highest_scores():
    admitted = admit_top_fraction([0.9, 0.1, 0.5, 0.7], 0.5)
    assert admitted.tolist() == [True, False, False, True]


@pytest.mark.parametrize(("fraction", "expected"), [(0.0, 0), (1.0, 4)])
def test_admit_top_fraction_extremes(fraction, expected):
    assert admit_top_fraction([0.9, 0.1, 0.5, 0.7], fraction).sum() == expected


def test_admit_top_fraction_breaks_ties_at_random_but_reproducibly():
    scores = [0.9, 0.5, 0.5, 0.1]  # one of the two tied students gets the last place
    picks = {tuple(admit_top_fraction(scores, 0.5, seed=s)) for s in range(20)}
    assert picks == {(True, True, False, False), (True, False, True, False)}
    again = admit_top_fraction(scores, 0.5, seed=3)
    assert np.array_equal(again, admit_top_fraction(scores, 0.5, seed=3))


def test_admit_top_fraction_with_all_scores_equal_still_admits_the_right_number():
    assert admit_top_fraction([0.3] * 10, 0.4).sum() == 4


@pytest.mark.parametrize("fraction", [-0.1, 1.1])
def test_admit_top_fraction_rejects_bad_fractions(fraction):
    with pytest.raises(ValueError, match="between 0 and 1"):
        admit_top_fraction([0.5, 0.6], fraction)


def test_admit_above_threshold_includes_the_threshold():
    assert admit_above_threshold([0.4, 0.5, 0.6]).tolist() == [False, True, True]
    assert admit_above_threshold([0.4, 0.5, 0.6], 0.55).tolist() == [False, False, True]


def test_random_selection_table_gives_expected_counts():
    real = [True] * 4 + [False] * 6
    table = random_selection_table(real, n_admitted=5)
    # 5 picks out of 10 students: half of the 4 excellent and half of the 6 others.
    assert table.to_numpy().tolist() == [[2.0, 2.0], [3.0, 3.0]]


def _toy_students(x):
    """40 students, 10 excellent (the last ten rows), with the given feature values."""
    return pd.DataFrame({"x": x, TARGET: [False] * 30 + [True] * 10})


def _tree_model(df):
    return make_pipeline(
        make_preprocessor(df, ["x"]), DecisionTreeClassifier(max_depth=1, random_state=0)
    )


def test_repeated_mistakes_is_perfect_when_a_feature_separates_the_classes():
    # Not excellent: x is 0 or 1. Excellent: x is 10 or 11. One question is enough.
    df = _toy_students([i % 2 for i in range(30)] + [10 + i % 2 for i in range(10)])
    results = repeated_mistakes(_tree_model(df), df, ["x"], n_repeats=5, test_size=0.5)
    assert len(results) == 5
    assert (results["good_rejected"] == 0).all()
    assert (results["bad_accepted"] == 0).all()
    # 5 of the 20 test students are accepted: a lottery rejects 3 out of 4 good students.
    assert results["lottery_good_rejected_rate"].tolist() == pytest.approx([0.75] * 5)


def test_repeated_mistakes_are_equal_when_as_many_are_accepted_as_are_excellent():
    df = _toy_students([1] * 40)  # no information: every score is tied
    results = repeated_mistakes(_tree_model(df), df, ["x"], n_repeats=8, test_size=0.5)
    assert (results["good_rejected"] == results["bad_accepted"]).all()


def _network_model(df):
    # A network needs scaled inputs; the scaler sits in the pipeline, so it learns from the
    # training students only.
    return make_pipeline(
        make_preprocessor(df, ["x"]),
        StandardScaler(),
        MLPClassifier(hidden_layer_sizes=(8,), max_iter=2000, random_state=0),
    )


def _boosting_model(df):
    return make_pipeline(
        make_preprocessor(df, ["x"]),
        GradientBoostingClassifier(n_estimators=10, max_depth=1, random_state=0),
    )


@pytest.mark.parametrize("make_model", [_network_model, _boosting_model])
def test_repeated_mistakes_works_with_other_estimators(make_model):
    # Same separable students as above: any reasonable model makes no mistake.
    df = _toy_students([i % 2 for i in range(30)] + [10 + i % 2 for i in range(10)])
    model = make_model(df)
    first = repeated_mistakes(model, df, ["x"], n_repeats=3, test_size=0.5)
    again = repeated_mistakes(model, df, ["x"], n_repeats=3, test_size=0.5)
    assert (first["good_rejected"] == 0).all()
    pd.testing.assert_frame_equal(first, again)
    assert not hasattr(model[-1], "n_features_in_")  # the model passed in stays unfitted


def test_repeated_mistakes_is_reproducible_and_leaves_the_model_unfitted():
    df = _toy_students(list(range(40)))
    model = _tree_model(df)
    first = repeated_mistakes(model, df, ["x"], n_repeats=4, seed=2)
    again = repeated_mistakes(model, df, ["x"], n_repeats=4, seed=2)
    pd.testing.assert_frame_equal(first, again)
    assert not hasattr(model[-1], "tree_")


def test_fixed_places_accepts_the_training_share_of_each_fold():
    # One repeat, two folds of 4 students. Fold 0 is judged with the excellent share of fold 1
    # (1 of 4 = 25%, so 1 place), and fold 1 with that of fold 0 (2 of 4 = 50%, so 2 places).
    oof = pd.DataFrame(
        {
            "repeat": [0] * 8,
            "fold": [0, 0, 0, 0, 1, 1, 1, 1],
            "student": [0, 1, 2, 3, 4, 5, 6, 7],
            "proba": [0.9, 0.2, 0.6, 0.1, 0.3, 0.8, 0.7, 0.1],
        }
    )
    y = pd.Series([True, True, False, False, True, False, False, False])
    accepted = fixed_places_decisions(oof, y)
    assert accepted.tolist() == [True, False, False, False, False, True, True, False]
