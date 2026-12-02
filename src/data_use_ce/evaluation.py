"""Turning model scores into accept/reject decisions, and counting the mistakes."""

from collections.abc import Sequence

import numpy as np
import pandas as pd
from sklearn.base import clone

from data_use_ce.modeling import split_students

OUTCOMES = ["Excellent", "Not excellent"]
DECISIONS = ["Accepted", "Rejected"]


def admit_top_fraction(scores: Sequence[float], fraction: float, seed: int = 0) -> np.ndarray:
    """Accepts the students with the highest scores.

    Students with equal scores (common with shallow trees) are ordered at random with a fixed
    seed, so that nobody is favoured by their position in the table.

    Args:
        scores: Model score of each student, higher meaning more likely excellent.
        fraction: Share of students to accept, from 0 to 1.
        seed: Seed of the tie-breaking.

    Returns:
        True for each accepted student.

    Raises:
        ValueError: If the fraction is outside 0..1.
    """
    if not 0 <= fraction <= 1:
        raise ValueError(f"fraction must be between 0 and 1, got {fraction}")
    scores = np.asarray(scores, dtype=float)
    tie_break = np.random.default_rng(seed).random(len(scores))
    best_first = np.lexsort((tie_break, -scores))  # last key is the main one
    admitted = np.zeros(len(scores), dtype=bool)
    admitted[best_first[: round(fraction * len(scores))]] = True
    return admitted


def admit_above_threshold(scores: Sequence[float], threshold: float = 0.5) -> np.ndarray:
    """Accepts the students whose score is at least `threshold`."""
    return np.asarray(scores, dtype=float) >= threshold


def decision_table(is_excellent: Sequence[bool], admitted: Sequence[bool]) -> pd.DataFrame:
    """Counts students by real outcome and by decision.

    Args:
        is_excellent: Real outcome of each student.
        admitted: Decision for each student.

    Returns:
        A 2x2 table of counts: rows are Excellent / Not excellent, columns are
        Accepted / Rejected.
    """
    real = np.asarray(is_excellent, dtype=bool)
    accepted = np.asarray(admitted, dtype=bool)
    counts = [
        [(real & accepted).sum(), (real & ~accepted).sum()],
        [(~real & accepted).sum(), (~real & ~accepted).sum()],
    ]
    return pd.DataFrame(counts, index=OUTCOMES, columns=DECISIONS)


def count_mistakes(is_excellent: Sequence[bool], admitted: Sequence[bool]) -> dict[str, float]:
    """Counts the two kinds of mistake.

    Args:
        is_excellent: Real outcome of each student.
        admitted: Decision for each student.

    Returns:
        good_rejected: excellent students that were rejected.
        bad_accepted: non-excellent students that were accepted.
        n_excellent, n_not_excellent: size of each class.
        good_rejected_rate, bad_accepted_rate: the counts divided by the class size (NaN for
            an empty class).
    """
    table = decision_table(is_excellent, admitted)
    n_excellent = int(table.loc["Excellent"].sum())
    n_other = int(table.loc["Not excellent"].sum())
    good_rejected = int(table.loc["Excellent", "Rejected"])
    bad_accepted = int(table.loc["Not excellent", "Accepted"])
    return {
        "good_rejected": good_rejected,
        "bad_accepted": bad_accepted,
        "n_excellent": n_excellent,
        "n_not_excellent": n_other,
        "good_rejected_rate": good_rejected / n_excellent if n_excellent else float("nan"),
        "bad_accepted_rate": bad_accepted / n_other if n_other else float("nan"),
    }


def random_selection_table(is_excellent: Sequence[bool], n_admitted: int) -> pd.DataFrame:
    """Expected decision table when `n_admitted` students are picked at random.

    A model is only useful to the extent that it beats this lottery.

    Args:
        is_excellent: Real outcome of each student.
        n_admitted: Number of students accepted.

    Returns:
        Same layout as `decision_table`, with expected (non-integer) counts.
    """
    real = np.asarray(is_excellent, dtype=bool)
    n_excellent = int(real.sum())
    n_other = len(real) - n_excellent
    good_accepted = n_admitted * n_excellent / len(real)
    bad_accepted = n_admitted - good_accepted
    counts = [
        [good_accepted, n_excellent - good_accepted],
        [bad_accepted, n_other - bad_accepted],
    ]
    return pd.DataFrame(counts, index=OUTCOMES, columns=DECISIONS)


def repeated_mistakes(
    model,
    df: pd.DataFrame,
    features: Sequence[str],
    n_repeats: int = 50,
    test_size: float = 0.3,
    seed: int = 0,
) -> pd.DataFrame:
    """Repeats split, training and counting over many random splits.

    Each repeat splits the students again, trains a fresh copy of `model` on the training
    students, accepts as many test students as the training excellent share suggests (the
    highest scores), and counts the mistakes. The spread of the results shows how much a
    single split can mislead.

    Args:
        model: Unfitted estimator with `fit` and `predict_proba`, for example a pipeline. It is
            cloned for every repeat and never fitted itself.
        df: Students, with the "Excellent" column.
        features: Columns used as model input.
        n_repeats: Number of random splits.
        test_size: Share of students kept aside to test the model.
        seed: Seed of the first split; repeat `i` uses `seed + i`.

    Returns:
        One row per repeat: the output of `count_mistakes`, plus lottery_good_rejected_rate,
        the share of good students that a random pick of the same size would reject.
    """
    rows = []
    for repeat in range(n_repeats):
        X_train, X_test, y_train, y_test = split_students(df, features, test_size, seed + repeat)
        fitted = clone(model).fit(X_train, y_train)
        scores = fitted.predict_proba(X_test)[:, 1]  # column 1 is the "excellent" class
        admitted = admit_top_fraction(scores, y_train.mean(), seed=seed + repeat)
        row = count_mistakes(y_test, admitted)
        row["lottery_good_rejected_rate"] = 1 - admitted.sum() / len(admitted)
        rows.append(row)
    return pd.DataFrame(rows)


def fixed_places_decisions(oof: pd.DataFrame, y: pd.Series) -> np.ndarray:
    """Decisions of a school with a fixed number of places, from out-of-fold probabilities.

    In each (repeat, fold) the school accepts, among the validation students, the share with the
    highest probabilities that equals the excellent share of that fold's training students (the
    other folds of the same repeat). So it never uses the real outcome of the students it judges.

    Args:
        oof: Out-of-fold table with columns repeat, fold, student and proba, as written by
            `validation.nested_cv`; every repeat must contain every student once.
        y: Boolean target indexed by student id.

    Returns:
        True for each accepted row, aligned with the rows of `oof`.
    """
    accepted = np.zeros(len(oof), dtype=bool)
    real = y.loc[oof["student"]].to_numpy()
    for (repeat, fold), rows in oof.groupby(["repeat", "fold"]).indices.items():
        same_repeat = (oof["repeat"] == repeat).to_numpy()
        training = same_repeat & (oof["fold"] != fold).to_numpy()
        fraction = real[training].mean()
        seed = int(repeat) * 100 + int(fold)
        accepted[rows] = admit_top_fraction(oof["proba"].to_numpy()[rows], fraction, seed=seed)
    return accepted
