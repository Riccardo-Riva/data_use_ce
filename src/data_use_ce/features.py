"""Feature groups, defined in configs/feature_groups.yaml."""

from collections.abc import Iterable
from pathlib import Path

import yaml

from data_use_ce.data import FINAL_GRADE, REPO_ROOT, TARGET

DEFAULT_GROUPS_FILE = REPO_ROOT / "configs" / "feature_groups.yaml"
DEFAULT_EXPERIMENTS_FILE = REPO_ROOT / "configs" / "experiments.yaml"


def load_feature_groups(columns: Iterable[str], path: Path | None = None) -> dict[str, list[str]]:
    """Reads the feature groups and checks them against the data columns.

    Args:
        columns: Column names of the students table; every feature must be one of them.
        path: YAML file mapping each group name to a list of columns. Defaults to
            configs/feature_groups.yaml in the repository.

    Returns:
        Group name to list of column names, in file order.

    Raises:
        ValueError: If a group is empty, a column is unknown or appears in two groups,
            or a group contains the final grade or the excellence target.
    """
    known = set(columns)
    with open(path or DEFAULT_GROUPS_FILE, encoding="utf-8") as f:
        groups = yaml.safe_load(f)

    owner: dict[str, str] = {}
    for name, features in groups.items():
        if not features:
            raise ValueError(f"Feature group '{name}' is empty")
        for column in features:
            if column in (FINAL_GRADE, TARGET):
                raise ValueError(f"'{column}' is the outcome, not a feature (group '{name}')")
            if column not in known:
                raise ValueError(f"Unknown column '{column}' in group '{name}'")
            if column in owner:
                raise ValueError(f"Column '{column}' is in both '{owner[column]}' and '{name}'")
            owner[column] = name
    return groups


def load_experiments(
    groups: dict[str, list[str]], path: Path | None = None
) -> dict[str, list[str]]:
    """Reads the named experiments, each one a combination of feature groups.

    Args:
        groups: Feature groups, as returned by `load_feature_groups`.
        path: YAML file mapping each experiment name to a list of group names. Defaults to
            configs/experiments.yaml in the repository.

    Returns:
        Experiment name to the columns of its groups, in the order the groups are listed.

    Raises:
        ValueError: If an experiment is empty, or names an unknown group or the same group
            twice.
    """
    with open(path or DEFAULT_EXPERIMENTS_FILE, encoding="utf-8") as f:
        experiments = yaml.safe_load(f)

    columns: dict[str, list[str]] = {}
    for name, group_names in experiments.items():
        if not group_names:
            raise ValueError(f"Experiment '{name}' is empty")
        if len(set(group_names)) != len(group_names):
            raise ValueError(f"Experiment '{name}' lists a group twice")
        for group in group_names:
            if group not in groups:
                raise ValueError(f"Unknown group '{group}' in experiment '{name}'")
        columns[name] = [column for group in group_names for column in groups[group]]
    return columns
