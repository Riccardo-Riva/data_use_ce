"""Drawing helpers for the toy models of section 1 (points, decision regions)."""

import numpy as np
from matplotlib.axes import Axes

from data_use_ce.lesson_style import EXCELLENT_COLOR, LABELS, OTHER_COLOR, PROBA_CMAP


def scatter_classes(
    ax: Axes,
    X: np.ndarray,
    y: np.ndarray,
    hollow: bool = False,
    size: float = 70,
    labels: dict[int, str] = LABELS,
) -> None:
    """Draws the points of the two classes with the lesson colours.

    Args:
        ax: Axes to draw on.
        X: Points, shape (n, 2).
        y: Labels, 1 = excellent, 0 = not excellent.
        hollow: Draw empty circles (used for validation points).
        size: Marker area.
        labels: Legend text of each class.
    """
    for label, color in ((0, OTHER_COLOR), (1, EXCELLENT_COLOR)):
        pts = X[y == label]
        if hollow:
            ax.scatter(
                pts[:, 0], pts[:, 1], s=size, facecolors="none", edgecolors=color, linewidths=2
            )
        else:
            ax.scatter(
                pts[:, 0],
                pts[:, 1],
                s=size,
                c=color,
                edgecolors="white",
                linewidths=0.8,
                label=labels[label],
            )


def grid_points(xlim: tuple[float, float], ylim: tuple[float, float], n: int = 300) -> tuple:
    """Builds a regular grid over the plane.

    Args:
        xlim: Range of the first coordinate.
        ylim: Range of the second coordinate.
        n: Points per side.

    Returns:
        (xx, yy, flat) where flat has shape (n * n, 2).
    """
    xx, yy = np.meshgrid(np.linspace(*xlim, n), np.linspace(*ylim, n))
    return xx, yy, np.c_[xx.ravel(), yy.ravel()]


def draw_boundary(
    ax: Axes,
    model,
    xlim: tuple[float, float],
    ylim: tuple[float, float],
    soft: bool = False,
    line: bool = True,
) -> None:
    """Colours the plane by the model's decision and draws the boundary line.

    Args:
        ax: Axes to draw on.
        model: Fitted classifier with predict_proba on 2D points.
        xlim: Range of the first coordinate.
        ylim: Range of the second coordinate.
        soft: Shade by probability instead of two flat colours.
        line: Draw the black line where the probability is 0.5.
    """
    xx, yy, flat = grid_points(xlim, ylim)
    proba = model.predict_proba(flat)[:, 1].reshape(xx.shape)
    if soft:
        ax.contourf(xx, yy, proba, levels=np.linspace(0, 1, 21), cmap=PROBA_CMAP, alpha=0.6)
    else:
        ax.contourf(
            xx,
            yy,
            proba >= 0.5,
            levels=[-0.5, 0.5, 1.5],
            colors=[OTHER_COLOR, EXCELLENT_COLOR],
            alpha=0.25,
        )
    if line:
        ax.contour(xx, yy, proba, levels=[0.5], colors="black", linewidths=2)
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)


# Iris (part 1 of the lesson): three colours that are not the two "excellence" colours.
IRIS_NAMES = ["Iris setosa", "Iris versicolor", "Iris virginica"]
IRIS_COLORS = ["#009E73", "#CC79A7", "#56B4E9"]
IRIS_FEATURES_IT = [
    "lunghezza del sepalo (cm)",
    "larghezza del sepalo (cm)",
    "lunghezza del petalo (cm)",
    "larghezza del petalo (cm)",
]
# Same frame in every petal plot, so that consecutive slides look like an animation.
PETAL_XLIM, PETAL_YLIM = (0.5, 7.5), (-0.1, 2.8)


def iris_petals(species: tuple[int, ...] = (0, 1, 2)) -> tuple[np.ndarray, np.ndarray]:
    """Petal length and width of the Iris flowers of the chosen species.

    Args:
        species: Indices into IRIS_NAMES (0 setosa, 1 versicolor, 2 virginica).

    Returns:
        Points (n, 2) in cm (length, width) and species index (n,).
    """
    from sklearn.datasets import load_iris

    iris = load_iris()
    keep = np.isin(iris.target, species)
    return iris.data[keep][:, 2:4], iris.target[keep]


def scatter_iris(ax: Axes, X: np.ndarray, species: np.ndarray, size: float = 60) -> None:
    """Draws Iris points in the petal plane with the lesson's species colours and frame.

    Args:
        ax: Axes to draw on.
        X: Points (n, 2): petal length and width in cm.
        species: Species index of each point (0, 1, 2).
        size: Marker area.
    """
    for k in np.unique(species):
        pts = X[species == k]
        ax.scatter(
            pts[:, 0],
            pts[:, 1],
            s=size,
            c=IRIS_COLORS[k],
            edgecolors="white",
            linewidths=0.8,
            label=IRIS_NAMES[k],
        )
    ax.set_xlim(*PETAL_XLIM)
    ax.set_ylim(*PETAL_YLIM)
    ax.set_xlabel(IRIS_FEATURES_IT[2])
    ax.set_ylabel(IRIS_FEATURES_IT[3])
