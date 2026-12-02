"""Tests for the feature-group config."""

import pytest

from data_use_ce.features import load_experiments, load_feature_groups

# The 33 columns of the UCI files, in file order.
STUDENT_COLUMNS = (
    "school sex age address famsize Pstatus Medu Fedu Mjob Fjob reason guardian traveltime "
    "studytime failures schoolsup famsup paid activities nursery higher internet romantic "
    "famrel freetime goout Dalc Walc health absences G1 G2 G3"
).split()


def test_shipped_groups_use_every_predictor_but_absences_exactly_once():
    groups = load_feature_groups(STUDENT_COLUMNS)
    assert list(groups) == [
        "prior_grades",
        "school",
        "family_socioeconomic",
        "demographic",
        "lifestyle_health",
        "bonus",
    ]
    listed = [column for features in groups.values() for column in features]
    assert sorted(listed) == sorted(c for c in STUDENT_COLUMNS if c not in ("G3", "absences"))


@pytest.mark.parametrize(
    ("yaml_text", "message"),
    [
        ("a: [G1, nope]", "Unknown column 'nope' in group 'a'"),
        ("a: [G1, G2]\nb: [G2]", "Column 'G2' is in both 'a' and 'b'"),
        ("a: []", "Feature group 'a' is empty"),
        ("a: [G1, G3]", "'G3' is the outcome"),
        ("a: [Excellent]", "'Excellent' is the outcome"),
    ],
)
def test_invalid_group_files_are_rejected(tmp_path, yaml_text, message):
    path = tmp_path / "groups.yaml"
    path.write_text(yaml_text, encoding="utf-8")
    with pytest.raises(ValueError, match=message):
        load_feature_groups(STUDENT_COLUMNS + ["Excellent"], path=path)


def test_shipped_experiments_combine_groups_and_never_use_the_earlier_grades():
    groups = load_feature_groups(STUDENT_COLUMNS)
    experiments = load_experiments(groups)
    assert list(experiments) == [
        "basic",
        "basic_family",
        "basic_family_lifestyle",
        "school_only",
        "school_family",
        "school_habits",
        "all",
        "all_bonus",
    ]
    school = groups["school"]
    demo = groups["demographic"]
    family = groups["family_socioeconomic"]
    habits = groups["lifestyle_health"]
    assert experiments["basic"] == school + demo
    assert experiments["basic_family"] == school + demo + family
    assert experiments["basic_family_lifestyle"] == school + demo + family + habits
    assert experiments["school_only"] == school
    assert experiments["school_family"] == school + family
    assert experiments["school_habits"] == school + habits
    assert experiments["all"] == school + family + habits
    assert experiments["all_bonus"] == experiments["all"] + groups["bonus"]
    for name, columns in experiments.items():
        assert not {"G1", "G2", "absences"} & set(columns)
        assert len(set(columns)) == len(columns)
        if name != "all_bonus":
            assert not set(groups["bonus"]) & set(columns)


@pytest.mark.parametrize(
    ("yaml_text", "message"),
    [
        ("e: [a, nope]", "Unknown group 'nope' in experiment 'e'"),
        ("e: [a, a]", "Experiment 'e' lists a group twice"),
        ("e: []", "Experiment 'e' is empty"),
    ],
)
def test_invalid_experiment_files_are_rejected(tmp_path, yaml_text, message):
    path = tmp_path / "experiments.yaml"
    path.write_text(yaml_text, encoding="utf-8")
    with pytest.raises(ValueError, match=message):
        load_experiments({"a": ["G1"], "b": ["G2"]}, path=path)
