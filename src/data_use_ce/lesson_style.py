"""Colours, Italian labels and helpers shared by the lesson notebooks and scripts."""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.figure import Figure
from matplotlib.ticker import PercentFormatter

EXCELLENT_COLOR = "#E69F00"
OTHER_COLOR = "#4682B4"
TRAIN_COLOR = "#555555"
VALID_COLOR = "#009E73"
LABELS = {0: "non eccellente", 1: "eccellente"}
DPI = 200
# Probability 0 -> blue, 0.5 -> white, 1 -> orange: the shade shows how sure the model is.
PROBA_CMAP = LinearSegmentedColormap.from_list("proba", [OTHER_COLOR, "#FFFFFF", EXCELLENT_COLOR])


def apply_style() -> None:
    """Sets font sizes large enough to be read when the figures are projected."""
    plt.rcParams.update(
        {
            "figure.constrained_layout.use": True,
            "font.size": 16,
            "axes.titlesize": 18,
            "axes.labelsize": 16,
            "xtick.labelsize": 14,
            "ytick.labelsize": 14,
            "legend.fontsize": 14,
            "axes.spines.top": False,
            "axes.spines.right": False,
        }
    )


def save(fig: Figure, out_dir: Path, name: str) -> Path:
    """Saves a figure as PNG and closes it.

    Args:
        fig: Figure to save.
        out_dir: Output directory, created if missing.
        name: File name without extension.

    Returns:
        Path of the written file.
    """
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / f"{name}.png"
    fig.savefig(path, dpi=DPI, bbox_inches="tight")
    plt.close(fig)
    print(f"wrote {path}")
    return path


EXPERIMENTS = ["basic", "basic_family", "basic_family_lifestyle"]
EXPERIMENT_IT = {
    "basic": "Base\n(bocciature, viaggio, età)",
    "basic_family": "+ famiglia",
    "basic_family_lifestyle": "+ stile di vita",
}
# One-line versions, for titles.
EXPERIMENT_TITLE = {
    "basic": "Dati di base (bocciature, tempo di viaggio, età)",
    "basic_family": "Dati di base + famiglia",
    "basic_family_lifestyle": "Dati di base + famiglia + stile di vita",
}
MODELS = ["tree", "forest", "network"]
MODEL_IT = {"tree": "Albero decisionale", "forest": "Foresta casuale", "network": "Rete neurale"}
# Not orange or blue, which stand for the two classes.
MODEL_COLOR = {"tree": "#009E73", "forest": "#CC79A7", "network": "#333333"}
# Lighter to darker: the experiments add more and more private data.
EXPERIMENT_COLOR = {
    "basic": "#BDBDBD",
    "basic_family": "#7F7F7F",
    "basic_family_lifestyle": "#2B2B2B",
}
METRIC_IT = {
    "accuracy": "Accuratezza",
    "balanced_accuracy": "Accuratezza bilanciata",
    "recall": "Sensibilità\n(eccellenti riconosciuti)",
    "precision": "Precisione\n(accettati davvero eccellenti)",
    "roc_auc": "Area sotto la curva ROC",
}
FEATURE_IT = {
    "failures": "Bocciature passate",
    "higher": "Vuole l'università",
    "reason": "Motivo scelta scuola",
    "traveltime": "Tempo di viaggio",
    "sex": "Sesso",
    "age": "Età",
    "school": "Scuola",
    "Medu": "Istruzione madre",
    "Fedu": "Istruzione padre",
    "Mjob": "Lavoro madre",
    "Fjob": "Lavoro padre",
    "famsize": "Persone in famiglia",
    "Pstatus": "Genitori conviventi",
    "address": "Città o campagna",
    "internet": "Internet a casa",
    "famsup": "Aiuto della famiglia",
    "paid": "Ripetizioni a pagamento",
    "guardian": "Tutore",
    "nursery": "Scuola materna",
    "Dalc": "Alcol in settimana",
    "Walc": "Alcol nel weekend",
    "health": "Salute",
    "romantic": "Relazione sentimentale",
    "goout": "Uscite con gli amici",
    "activities": "Attività extra",
    "freetime": "Tempo libero",
}
VALUE_IT = {
    "yes": "sì", "no": "no", "U": "città", "R": "campagna", "T": "insieme", "A": "separati",
    "LE3": "≤3", "GT3": ">3", "at_home": "a casa", "health": "sanità", "other": "altro",
    "services": "servizi", "teacher": "insegnante", "course": "indirizzo", "home": "vicinanza",
    "reputation": "reputazione", "mother": "madre", "father": "padre", "F": "F", "M": "M",
}  # fmt: skip
ATTRIBUTE_IT = {
    "sex": "Sesso",
    "address": "Città o campagna",
    "school": "Scuola",
    "mother_higher_edu": "Madre laureata",
    "internet": "Internet a casa",
    "famsup": "Aiuto della famiglia",
}
GROUP_IT = {
    ("sex", "F"): "ragazze",
    ("sex", "M"): "ragazzi",
    ("address", "U"): "città",
    ("address", "R"): "campagna",
    ("school", "GP"): "scuola GP",
    ("school", "MS"): "scuola MS",
    ("mother_higher_edu", "yes"): "madre laureata",
    ("mother_higher_edu", "no"): "madre non laureata",
    ("internet", "yes"): "con internet",
    ("internet", "no"): "senza internet",
    ("famsup", "yes"): "con aiuto",
    ("famsup", "no"): "senza aiuto",
}
COUNTERFACTUAL_IT = {
    "sex": "sesso\nscambiato",
    "address": "città ↔\ncampagna",
    "school": "scuola\nscambiata",
    "internet": "internet\nsì ↔ no",
    "famsup": "aiuto famiglia\nsì ↔ no",
    "Medu_hi": "madre\nlaureata",
    "Medu_lo": "madre con\nsolo elementari",
}


def encoded_name(name: str, features: list[str]) -> str:
    """Italian label of an encoded column, such as "sex_M" or "failures".

    Args:
        name: Column name produced by the encoder.
        features: Original input columns, to tell "Mjob_teacher" apart from a plain column.

    Returns:
        "Feature" for a numeric column, "Feature = value" for a one-hot column.
    """
    if name in features:
        return FEATURE_IT.get(name, name)
    for column in sorted(features, key=len, reverse=True):
        if name.startswith(column + "_"):
            value = name[len(column) + 1 :]
            return f"{FEATURE_IT.get(column, column)} = {VALUE_IT.get(value, value)}"
    return name


def load_tables(base: Path) -> dict[str, pd.DataFrame]:
    """Reads the tables written by collect_results.py; a missing or empty one is empty.

    Args:
        base: Folder <root>/<dataset>_t<threshold>.

    Returns:
        Table name (file stem) to DataFrame.
    """
    names = [
        "metrics",
        "metrics_summary",
        "baselines",
        "drop_importance",
        "group_metrics",
        "fairness_summary",
        "counterfactual",
        "chosen_params",
        "proxy",
        "overfit_curve",
        "fixed_places_summary",
        "fixed_places_groups",
    ]
    tables = {}
    for name in names:
        path = base / f"{name}.csv"
        try:
            tables[name] = pd.read_csv(path)
        except (FileNotFoundError, pd.errors.EmptyDataError):
            print(f"  no {path.name}: the figures that need it are skipped")
            tables[name] = pd.DataFrame()
    return tables


def percent_axis(ax, axis: str = "y") -> None:
    """Shows a 0-1 axis as percentages.

    Args:
        ax: Axes to format.
        axis: "x" or "y".
    """
    (ax.yaxis if axis == "y" else ax.xaxis).set_major_formatter(PercentFormatter(1.0, decimals=0))


def comma_number(value: float) -> str:
    """Writes a tick value the Italian way: shortest form, decimal comma, typographic minus.

    Args:
        value: Number to write.

    Returns:
        The number as text, e.g. "1,5", "2" or "−0,25".
    """
    text = f"{value:g}".replace(".", ",").replace("-", "−")
    return "0" if text == "−0" else text


def comma_ticks(ax) -> None:
    """Writes the tick labels of both axes with the decimal comma and the typographic minus.

    Args:
        ax: Axes to format.
    """
    for axis in (ax.xaxis, ax.yaxis):
        axis.set_major_formatter(lambda v, _: comma_number(v))
