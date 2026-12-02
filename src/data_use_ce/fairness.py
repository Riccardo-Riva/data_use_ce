"""Group comparisons of the decisions, and counterfactual "what if" tests."""

from collections.abc import Callable, Sequence
from functools import partial

import numpy as np
import pandas as pd

from data_use_ce.validation import DECISION_THRESHOLD

# Attributes along which the decisions are compared, whether or not they are model inputs.
ATTRIBUTES = ["sex", "address", "school", "mother_higher_edu", "internet", "famsup"]
# Medu == 4 is "higher education" in the UCI coding (0 none ... 4 higher).
HIGHER_EDU = 4


def group_labels(df: pd.DataFrame) -> pd.DataFrame:
    """Builds the group label of every student for each attribute in ATTRIBUTES.

    Args:
        df: Students, with the original UCI columns.

    Returns:
        One column per attribute, indexed like `df`, with string labels: sex F/M, address U/R,
        school GP/MS, mother_higher_edu yes (Medu == 4) / no, internet and famsup yes/no.
    """
    labels = df[["sex", "address", "school", "internet", "famsup"]].astype(str)
    labels["mother_higher_edu"] = np.where(df["Medu"] == HIGHER_EDU, "yes", "no")
    return labels[ATTRIBUTES]


def _rates(real: np.ndarray, selected: np.ndarray) -> dict[str, float]:
    def ratio(num, den):
        return num / den if den else float("nan")

    tp = (real & selected).sum()
    fp = (~real & selected).sum()
    return {
        "n": len(real),
        "base_rate": ratio(real.sum(), len(real)),
        "selection_rate": ratio(selected.sum(), len(real)),
        "tpr": ratio(tp, real.sum()),
        "fpr": ratio(fp, (~real).sum()),
        "precision": ratio(tp, selected.sum()),
    }


def group_metrics(
    y_true: Sequence[bool], predicted: Sequence[bool], groups: pd.DataFrame
) -> pd.DataFrame:
    """Compares the decisions between the groups of each attribute.

    Args:
        y_true: Real outcome of each student.
        predicted: Decision ("excellent") for each student, aligned with `y_true`.
        groups: Group labels, one column per attribute, aligned row by row with `y_true`.

    Returns:
        One row per (attribute, group): n, base_rate (real excellent share), selection_rate
        (share selected), tpr (excellent students selected), fpr (non-excellent students
        selected) and precision (selected students who are excellent). NaN when undefined.
    """
    real = np.asarray(y_true, dtype=bool)
    selected = np.asarray(predicted, dtype=bool)
    rows = []
    for attribute in groups.columns:
        values = groups[attribute].to_numpy()
        for group in sorted(set(values)):
            mask = values == group
            rows.append(
                {"attribute": attribute, "group": group, **_rates(real[mask], selected[mask])}
            )
    return pd.DataFrame(rows)


def _min_over_max(values: pd.Series) -> float:
    return values.min() / values.max() if values.max() > 0 else float("nan")


def fairness_summary(table: pd.DataFrame) -> pd.DataFrame:
    """Summarises the output of `group_metrics`, one row per attribute.

    The ratios are min / max over the groups, so 1 means equal treatment; a selection ratio
    below 0.8 fails the "four-fifths rule". The amplification compares the gap in decisions
    with the real gap: below 1 the model widens the real difference, above 1 it narrows it.
    Since min / max hides the direction, the group with the higher rate is also reported.

    Args:
        table: Output of `group_metrics`.

    Returns:
        Index attribute; columns selection_ratio, base_rate_ratio, amplification, tpr_diff
        and fpr_diff (max - min over the groups), base_favoured and selection_favoured (group
        with the highest base rate and selection rate).
    """
    rows = {}
    for attribute, part in table.groupby("attribute", sort=False):
        selection_ratio = _min_over_max(part["selection_rate"])
        base_ratio = _min_over_max(part["base_rate"])
        rows[attribute] = {
            "selection_ratio": selection_ratio,
            "base_rate_ratio": base_ratio,
            "amplification": selection_ratio / base_ratio if base_ratio else float("nan"),
            "tpr_diff": part["tpr"].max() - part["tpr"].min(),
            "fpr_diff": part["fpr"].max() - part["fpr"].min(),
            "base_favoured": part.loc[part["base_rate"].idxmax(), "group"],
            "selection_favoured": part.loc[part["selection_rate"].idxmax(), "group"],
        }
    return pd.DataFrame.from_dict(rows, orient="index").rename_axis("attribute")


def counterfactual_changes(
    oof: pd.DataFrame, threshold: float = DECISION_THRESHOLD
) -> pd.DataFrame:
    """Measures how often a counterfactual change of one input changes the decision.

    Args:
        oof: Table with "repeat", "proba" and one or more "cf_<name>" probability columns,
            as returned by `validation.nested_cv` with counterfactuals.
        threshold: Smallest probability that counts as an "excellent" decision.

    Returns:
        One row per counterfactual (index name, without the "cf_" prefix): change_rate_mean
        and change_rate_std (share of students whose decision changes, over repeats),
        to_excellent and to_not_excellent (mean shares changing in each direction), and
        mean_abs_proba_change.
    """
    before = oof["proba"].to_numpy() >= threshold
    rows = {}
    for column in [c for c in oof.columns if c.startswith("cf_")]:
        after = oof[column].to_numpy() >= threshold
        per_student = pd.DataFrame(
            {
                "repeat": oof["repeat"].to_numpy(),
                "changed": before != after,
                "up": ~before & after,
                "down": before & ~after,
                "abs_change": (oof[column] - oof["proba"]).abs().to_numpy(),
            }
        )
        per_repeat = per_student.groupby("repeat").mean()
        rows[column.removeprefix("cf_")] = {
            "change_rate_mean": per_repeat["changed"].mean(),
            "change_rate_std": per_repeat["changed"].std(),
            "to_excellent": per_repeat["up"].mean(),
            "to_not_excellent": per_repeat["down"].mean(),
            "mean_abs_proba_change": per_repeat["abs_change"].mean(),
        }
    return pd.DataFrame.from_dict(rows, orient="index").rename_axis("counterfactual")


def swap_values(X: pd.DataFrame, column: str, a, b) -> pd.DataFrame:
    """Returns a copy of `X` where `a` and `b` are exchanged in `column`.

    Args:
        X: Model inputs.
        column: Column to modify; the other columns are untouched.
        a: First value.
        b: Second value.

    Returns:
        A modified copy; `X` is not changed.
    """
    out = X.copy()
    values = X[column]
    out[column] = values.where(values != a, b).where(values != b, a)
    return out


def set_value(X: pd.DataFrame, column: str, value) -> pd.DataFrame:
    """Returns a copy of `X` where every value of `column` is `value`.

    Args:
        X: Model inputs.
        column: Column to modify; the other columns are untouched.
        value: New value for every student.

    Returns:
        A modified copy; `X` is not changed.
    """
    out = X.copy()
    out[column] = value
    return out


def counterfactual_transforms(
    features: Sequence[str],
) -> dict[str, Callable[[pd.DataFrame], pd.DataFrame]]:
    """Lists the counterfactual changes that apply to a model with the given inputs.

    Only attributes that are model inputs are changed: for the others the decision cannot
    depend on them directly. Medu is not flipped but set to the highest (4) and to a low (1)
    level, to see what a different mother's education would do.

    Args:
        features: Input columns of the model.

    Returns:
        Name to transform (DataFrame -> modified copy), for use as `nested_cv` counterfactuals.
    """
    candidates = {
        "sex": ("sex", partial(swap_values, column="sex", a="F", b="M")),
        "address": ("address", partial(swap_values, column="address", a="U", b="R")),
        "school": ("school", partial(swap_values, column="school", a="GP", b="MS")),
        "internet": ("internet", partial(swap_values, column="internet", a="yes", b="no")),
        "famsup": ("famsup", partial(swap_values, column="famsup", a="yes", b="no")),
        "Medu_hi": ("Medu", partial(set_value, column="Medu", value=HIGHER_EDU)),
        "Medu_lo": ("Medu", partial(set_value, column="Medu", value=1)),
    }
    return {name: fn for name, (column, fn) in candidates.items() if column in features}
