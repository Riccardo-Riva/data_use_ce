"""Tests for the shared lesson style and the toy drawing helpers."""

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.tree import DecisionTreeClassifier

from data_use_ce.lesson_style import encoded_name, load_tables, save
from data_use_ce.toy_plots import draw_boundary, scatter_classes


def test_encoded_name_translates_plain_and_one_hot_columns():
    features = ["Medu", "Mjob", "failures"]
    assert encoded_name("Medu", features) == "Istruzione madre"
    assert encoded_name("Mjob_teacher", features) == "Lavoro madre = insegnante"
    assert encoded_name("unknown", features) == "unknown"


def test_load_tables_returns_empty_frames_for_missing_files(tmp_path):
    pd.DataFrame({"a": [1]}).to_csv(tmp_path / "metrics.csv", index=False)
    tables = load_tables(tmp_path)
    assert tables["metrics"]["a"].tolist() == [1]
    assert tables["proxy"].empty


def test_save_writes_a_png_and_toy_helpers_draw(tmp_path):
    X = np.array([[0.0, 0.0], [1.0, 1.0], [0.0, 1.0], [1.0, 0.0]])
    y = np.array([0, 1, 0, 1])
    model = DecisionTreeClassifier(random_state=0).fit(X, y)
    fig, ax = plt.subplots()
    scatter_classes(ax, X, y)
    draw_boundary(ax, model, (0, 1), (0, 1), soft=True)
    path = save(fig, tmp_path, "toy")
    assert path.exists() and path.stat().st_size > 0


def test_iris_petals_selects_species_and_scatter_sets_the_frame():
    from data_use_ce.toy_plots import PETAL_XLIM, iris_petals, scatter_iris

    X, species = iris_petals((1, 2))
    assert X.shape == (100, 2) and set(species) == {1, 2}
    fig, ax = plt.subplots()
    scatter_iris(ax, X, species)
    assert ax.get_xlim() == PETAL_XLIM
    assert len(ax.collections) == 2
    plt.close(fig)


def test_comma_ticks_writes_decimal_comma_and_typographic_minus():
    from data_use_ce.lesson_style import comma_number, comma_ticks

    assert comma_number(1.5) == "1,5"
    assert comma_number(2.0) == "2"
    assert comma_number(-0.25) == "−0,25"
    assert comma_number(-0.0) == "0"
    fig, ax = plt.subplots()
    ax.plot([-1.0, 1.0], [0.0, 2.5])
    ax.set_xticks([-0.5, 0.5])
    ax.set_yticks([1.0, 1.5])
    comma_ticks(ax)
    fig.canvas.draw()
    assert [t.get_text() for t in ax.get_xticklabels()] == ["−0,5", "0,5"]
    assert [t.get_text() for t in ax.get_yticklabels()] == ["1", "1,5"]
    plt.close(fig)
