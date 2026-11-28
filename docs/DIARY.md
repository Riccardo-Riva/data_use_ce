# Diary

Chronological log of the project, newest entry last. One entry per step: what changed, the
decisions taken and why, the numbers measured, and what is left open. The rule is in `CLAUDE.md`.

## 2026-11-11: environment and torch build

- uv project, Python 3.13, src layout. Dependencies: lightning, scikit-learn, pandas, matplotlib,
  PyYAML. Dev: ruff, pytest, jupyterlab, nbconvert, ipykernel.
- torch is pinned to 2.7.1 from the CUDA 11.8 index on Linux. Why: PyTorch's release build script
  includes compute capability 3.7 (Tesla K80) only in the CUDA 11.8 wheels; the CUDA 12.x wheels
  drop it, and 2.7.1 is the newest build on the cu118 index.
- Checked on a machine without GPU: `torch.__version__` is `2.7.1+cu118` and the compiled-in arch
  flags include `sm_37`. Not yet run on a GPU. A CUDA 11.8 build needs a driver >= 450.80.02.
- pandas is 3.1.1: string columns have dtype `str`, not `object`. Column typing must use
  `pandas.api.types.is_numeric_dtype`, not `dtype == object`.
- `docs/PLAN.md` is the first plan (pass/fail framing). The project went another way, see below.

## 2026-11-11: dataset download

- `scripts/download_data.py` fetches the UCI archive into `data/raw/student-performance/`.
  The archive is nested: `student.zip` holds the CSVs; `.student.zip_old` (2012 version) is ignored.
  Separator is `;`. SHA-256 of the four extracted files is checked; a mismatch stops the script.
- Tests on a toy nested archive: only listed members extracted, checksum mismatch stops, corruption
  detected.
- The UCI API entry has no licence field. CC BY 4.0 comes from the brief and is still to be verified
  on the dataset page.

## 2026-11-11: exploration notebook 01

- `notebooks/01_explore_student_performance.ipynb` is the user's own exploration notebook. It must
  not be edited by Claude. Its last cell prototypes the excellence plots (orange/steelblue stacked
  rate bars with n) and uses a strict `>` for excellence.
- Facts measured on the maths file (n = 395): 38 students have G3 == 0 and all of them have
  absences == 0 (22% of the others have 0), so this is a recording artefact.
  Portuguese file (n = 649): 15 such students.

## 2026-11-11: direction change to excellence notebooks

Decisions, from the user:

- Target is `Excellent = G3 >= EXCELLENCE_THRESHOLD`, threshold set in each notebook (default 14).
  The user chose `>=` over the strict `>` of notebook 01.
- Rows with G3 == 0 are dropped by default (flag in `load_students`).
- Code lives in `src/data_use_ce/`; training and analysis are called from notebooks, one notebook
  per feature group. Models: decision tree and random forest first (explainable), then a Lightning
  NN, on GPU if possible.
- Evaluation, all five points selected: (1) held-out test: good students rejected and bad ones
  accepted; (2) fairness across groups; (3) how much each kind of data helps; (4) what the model
  relies on; (5) stability across random splits.

Measured (G3 >= t, G3 == 0 dropped), number of excellent students:

| Threshold t | 12 | 13 | 14 | 15 | 16 | 17 |
|---|---|---|---|---|---|---|
| Maths (n = 357) | 162 (45%) | 131 (37%) | 100 (28%) | 73 (20%) | 40 (11%) | 24 (7%) |
| Portuguese (n = 634) | 348 (55%) | 276 (44%) | 194 (31%) | 131 (21%) | 82 (13%) | 46 (7%) |

Excellent share by group at t = 14 (excellent / n):

| | Maths | Portuguese |
|---|---|---|
| address R / U | 13/78 (17%) / 87/279 (31%) | 44/187 (24%) / 150/447 (34%) |
| sex F / M | 46/185 (25%) / 54/172 (31%) | 129/376 (34%) / 65/258 (25%) |
| mother's education 4 / below 4 | 53/125 (42%) / 47/232 (20%) | 81/171 (47%) / 113/463 (24%) |
| wants higher education: no | 0/14 | 1/64 |

Consequences: with ~100 excellent students in maths, a 30% test split holds about 30 of them, and
only about 4 rural ones, so a single split is noisy and group counts per split are tiny. Repeated
splits and out-of-fold predictions are planned for the evaluation. The exploration run that was
meant to quantify this was lost when a session ended and was not repeated.

## 2026-11-11: data layer

- `data.py`: `load_students(dataset, drop_zero_final=True)`, `add_excellence(df, threshold)` (adds the
  boolean column `Excellent`, threshold from 1 to 20).
- `features.py` and `configs/feature_groups.yaml`: the five groups with the user's names.
  `load_feature_groups(columns)` fails on unknown or duplicated columns, empty groups, and on `G3` or
  `Excellent` used as a feature. Every predictor is in exactly one group (tested on the shipped file).
- Result on the real files: maths 395 -> 357 rows after dropping zeros, 100 excellent at t = 14.

## 2026-11-11: plot helpers and the school notebook

- `plots.py`: `plot_excellence_rate` (the user's orange/steelblue bars: excellent share per value,
  n labelled, dashed line = overall excellent share), `plot_feature_histogram` (side-by-side
  shares within each class, for numeric columns with more than 10 distinct values),
  `plot_scatter` (coloured by class, seeded jitter), `plot_feature_grid` (one panel per feature,
  chooses bars or histogram). English labels for now; Italian labels come with the slide figures.
- `notebooks/02_group_school.ipynb`: parameters (`DATASET`, `EXCELLENCE_THRESHOLD`, `GROUP`), feature
  table, grid of plots, closer look, empty cell. Shipped without outputs; run headless once: no
  errors, 4 plots. `tests/conftest.py` sets the Agg backend and closes figures.
- What the school plots show (maths, t = 14, overall 28% excellent): no past failure 33% (n = 294)
  vs 5-8% with one or two (n = 52); extra school support 6% (n = 50) vs 32% without; wants higher
  education: 0% for the 14 who do not; study time 3 and 4: 44% and 42%, vs 27% and 21% for study time 1 and 2; travel time 1:
  32% vs 16% for 3; school chosen for reputation 36% vs 23-27%. `paid` and `activities` are close to
  the average. Support and failures mark weaker students, so a model will use them.
- 21 tests pass. `ruff check` is clean on `src`, `tests`, `scripts` and the new notebook.

Open:

- Notebook 01's excellence cell still uses `>`; the package uses `>=`.
- `ruff check .` flags long lines (E501) in notebook 01; decide whether to exclude `notebooks/`
  (note that `ruff format .` would rewrite the user's cells).
- `CLAUDE.md` still has lines from another project (cu126 index, slurm queue, Hydra rule, jets/s).
- Next: split and preprocessing, decision tree and random forest, rejected/accepted counts with a
  random-selection baseline, then repeated splits.

## 2026-11-11: housekeeping (ruff on notebooks, `>=`, CLAUDE.md)

Done on the user's request.

- `ruff format` rewrote the layout of some cells of notebook 01; six long comment lines were wrapped
  by hand because ruff does not wrap comments. `ruff check .` and `ruff format --check .` now pass on
  the whole repo, notebooks included.
- Notebook 01's excellence cell now uses `>=` (its comment says "at or above"), so it agrees with the
  package. The notebook was re-executed in place so the stored plots match the new rule: no errors.
- `CLAUDE.md`: removed the lines that came from another project. The Hydra factory rule became "no
  factories, instantiate models directly", the `variables` config line points to
  `configs/feature_groups.yaml`, jets/s became seconds, the cu126 index became cu118, and the slurm
  lines now say that GPU jobs, if needed, go to `gpu-K80`. Added the download and jupyter commands.
- The torch comment in `pyproject.toml` no longer names a specific GPU: `CLAUDE.md` forbids hardware
  specifics in comments.

## 2026-11-11: split, decisions, mistake counts, first models

- `modeling.py`: `make_preprocessor` (numeric columns pass through, text columns one-hot with
  `drop="if_binary"` and `handle_unknown="ignore"`, DataFrame output with readable names). It is not
  fitted: it goes in a pipeline with the model, so it learns from the training students only (tested:
  a category that only appears in the test set gets no column). `split_students` is stratified.
- `evaluation.py`: `admit_top_fraction`, `admit_above_threshold`, `decision_table` (the 2x2 counts),
  `count_mistakes` (good students rejected, bad students accepted, with rates) and
  `random_selection_table` (expected counts when the same number of students is picked at random).
  Tested on a hand-computed 7-student example.
- Decision rule used in the notebooks: accept the top X% by score, with X = the excellent share of the
  training set (the rule of the first brief; the 0.5 threshold is available as a function). Ties are
  broken at random with a fixed seed: the depth-3 tree gives only 6 distinct scores for 108 test
  students. Consequence: when the number of excellent students in the test set equals the number
  accepted, good students rejected and bad students accepted are equal by construction.
- Notebook 02 now trains a depth-3 decision tree and a random forest (200 trees, `min_samples_leaf=3`)
  on the group's features and prints the tables and the lottery baseline.
- Measured (maths, t = 14, `school` features, 30% test = 108 students of whom 30 excellent):

  | | good rejected | bad accepted |
  |---|---|---|
  | tree depth 3, seed 0 | 16 of 30 (53%) | 16 of 78 (21%) |
  | forest, seed 0 | 12 of 30 (40%) | 12 of 78 (15%) |
  | random lottery (expected) | 21.7 of 30 (72%) | 21.7 of 78 (28%) |

  Over 20 different seeds the good students rejected are 18.6 +- 2.0 for the tree (range 14 to 22)
  and 15.0 +- 1.7 for the forest (range 12 to 17). So one split moves the counts by about 2 students,
  or 7 points of the rate; both models are clearly better than the lottery on these features.
- 39 tests pass; ruff is clean on the whole repo.

Open:

- Explainability: tree plot, random-forest importances (impurity and permutation).
- Stability: repeated splits with mean and spread instead of one seed.
- The same notebook for the other four groups, then group-wise fairness numbers and the NN.

## 2026-11-11: explainability and stability (school group)

- `plots.py`: `plot_decision_tree` draws the fitted tree of a pipeline with feature names from the
  encoder; boxes are orange above the training excellent share and blue below it, as in the other
  plots (the scikit-learn default colours are the other way round). Two scikit-learn details: the
  boxes only get a patch with `filled=True`, and `plot_tree` also returns the "True"/"False" labels of
  the first branches, which must be skipped. `plot_importances` draws the top-k importances, with
  optional error bars matched to the features by name.
- `evaluation.py`: `repeated_mistakes(model, df, features, n_repeats, test_size, seed)` repeats
  split, training, acceptance and counting. It clones the unfitted model for every repeat, so it works
  for any estimator with `fit` and `predict_proba`, the future network included.
- Notebook 02 got two sections. "What did the models learn?": the depth-3 tree, and two views of the
  forest (importance inside the forest, and the drop in ROC AUC when one feature is shuffled among the
  test students, 20 shuffles; this one is measured on the original columns, not the one-hot ones).
  "How stable are the numbers?": 50 splits, a box plot and the lottery line. Run headless: 0 errors,
  no outputs stored in the repo copy.
- Measured (maths, t = 14, `school` features, 30% test, 50 splits), share of good students rejected:
  tree 63% (std 6 points, range 47% to 77%); forest 50% (std 6 points, range 37% to 67%); random lottery
  about 72%. One split can land 10 to 15 points away from the mean, and the worst splits of the tree
  are as bad as the lottery, so a difference of a few students on one split means little.
- What the models use (seed 0): the tree first asks "failures <= 0.5"; the 47 students with past
  failures contain only 2 excellent ones. The best leaf is no failures, no school support and study time
  of 3 or 4: 22 excellent out of 40. Shuffling a feature costs the forest most for `absences` (0.074
  AUC), `failures` (0.063) and `schoolsup` (0.061). The forest's own importance puts `absences` far
  ahead (0.28), which is the known bias of that measure toward features with many values.
- 45 tests pass; ruff is clean on the whole repo.

Open:

- The same notebook for the other four groups (`prior_grades`, `family_socioeconomic`,
  `demographic`, `lifestyle_health`).
- Group-wise fairness numbers (urban/rural, sex, mother's education) and out-of-fold predictions so
  that every student is evaluated once.
- The Lightning network, and a comparison across feature groups.

## 2026-11-11: four experiments instead of one notebook per group

The user noticed that the feature groups do not overlap, so a model per single group is not what is
wanted. The four cases to develop, with G1 and G2 never used:

1. information the school has about the students (group `school`);
2. 1 plus sensitive information about the family (`family_socioeconomic`);
3. 1 plus information about the habits of the student (`lifestyle_health`);
4. all the features available.

Interpretation, to be confirmed: case 3 is 1 plus habits, not 2 plus habits, as written. The
`demographic` group (school attended, sex, age) is only in case 4.

- `configs/experiments.yaml` and `load_experiments(groups)` in `features.py`: an experiment is a list
  of group names; the result is the list of columns. Tested on the shipped file (the earlier grades
  are never used, columns are not repeated) and on invalid files.
- Notebooks: `02_group_school` was renamed `02_school_only`; new `03_school_family`,
  `04_school_habits` and `05_all_features`. Each has an intro, the table of the added features, the
  plots of the added groups (`SHOW_GROUPS`), a closer look, and then the shared sections: training,
  what the models learned, stability. Generated from one template so that they stay consistent. All
  four run headless without errors; no outputs are stored.
- Measured (maths, t = 14, 30% test, 50 splits with the same seeds for all experiments), share of good
  students rejected, mean and std over splits:

  | Experiment | Features | Tree depth 3 | Forest |
  |---|---|---|---|
  | 1 school only | 9 | 63% (6) | 50% (6) |
  | 2 school + family | 20 | 60% (7) | 47% (5) |
  | 3 school + habits | 16 | 64% (7) | 47% (6) |
  | 4 all features | 30 | 61% (7) | 46% (6) |

  A random lottery rejects about 72%.
- Reading: adding family or habit data moves the forest by 3 to 4 points, below the spread over splits
  (5 to 6 points). The school features (`failures`, `absences`, `schoolsup`, `studytime`) are the main
  ones in all four cases, so the other data is partly redundant for the overall counts. No paired test
  was done, only the same splits.
- Yet the family features differ a lot between excellent and non-excellent students (excellent
  share): mother's education 8% (primary, n = 50) to 42% (higher, n = 125); rural 17% (n = 78) vs urban
  31% (n = 279); no internet 17% (n = 58) vs internet 30% (n = 299); father a teacher 58% (n = 26).
  The forest uses `Medu` (drop in AUC 0.027 when shuffled in case 2, third in case 4) and `address`
  a little (0.008). In case 2 the tree puts `Fjob_teacher` and `Mjob_at_home` in its failures branch.
- Consequence: the overall counts hardly change between cases, so whether the model treats groups
  differently has to be measured group by group (who is rejected), which is the next step.
- 49 tests pass; ruff is clean on the whole repo.

Open:

- Confirm where `demographic` goes (cases 1 to 3 or only 4) and that case 3 is not built on case 2.
- Group-wise numbers (urban/rural, sex, mother's education) per experiment, with out-of-fold
  predictions so that every student is evaluated once.
- A notebook comparing the four experiments; then the Lightning network.

## 2026-11-23: groups redefined, five experiments, old notebooks archived

Done on the user's request:

- `school` is now `failures`, `higher`, `reason`, `traveltime` (removed `absences`, `studytime`,
  `schoolsup`, `paid`, `activities`). `family_socioeconomic` is unchanged. `lifestyle_health` lost
  `famrel` (the request read "remove: remove 'famrel'", taken to mean the habits group, since `famrel`
  moves to the new group).
- New group `bonus`: `studytime`, `schoolsup`, `paid`, `activities`, `famrel`.
- `absences` is in no group, so no experiment uses it (removed from `school`, not added to `bonus`).
  The `demographic` group stays in the file but no experiment uses it. Both to be confirmed.
- `configs/experiments.yaml`: `school_only`, `school_family`, `school_habits`, `all` (= school +
  family + habits) and `all_bonus`.
- Notebooks 02 to 05 moved unchanged to `notebooks/old/` (02, 03 and 05 keep the outputs of the
  user's runs). They describe the old groups: re-running them now uses the new groups, and
  `old/05_all_features` fails because the experiment `all_features` no longer exists.
- New notebooks: `02_school`, `03_school_family`, `04_school_habits`, `05_all` (no feature plots:
  every feature is plotted in 02 to 04) and `06_all_bonus`, generated from one template. The shared
  cells (training, what the models learned, stability) come from `old/02`, which holds the user's
  edits: `TEST_SIZE = 0.15` and a depth-4 tree (`old/04` and `old/05` still had 0.3 and depth 3).
  The tree was still labelled "depth 3", so a `TREE_DEPTH` parameter now sets both the depth and the
  label.
- After generation the user started working in `02_school` (threshold 13); that file was not touched
  again. The numbers below come from a scratch copy at threshold 14.
- Config tests rewritten around properties, not exact lists, so the YAML stays editable: every
  predictor except `absences` is in exactly one group; the experiments are the requested combinations;
  G1, G2, `absences` and the demographic columns are never used. 49 tests pass; ruff is clean.
- Measured (maths, t = 14, test 15% = 54 students of whom 15 excellent, 50 splits with the same seeds
  in every notebook), share of good students rejected, mean and std over splits:

  | Experiment | Features | Tree depth 4 | Forest |
  |---|---|---|---|
  | school_only | 4 | 61% (10) | 60% (10) |
  | school_family | 15 | 64% (9) | 57% (9) |
  | school_habits | 10 | 66% (8) | 53% (8) |
  | all | 21 | 60% (9) | 51% (9) |
  | all_bonus | 26 | 59% (10) | 46% (8) |

  A random lottery rejects 72% (15 accepted out of 54).
- Reading: with only the four school features the forest is not far from the lottery (60% vs 72%).
  Each block of data lowers it: family 57%, habits 53%, both 51%, plus bonus 46%. With a 15% test set
  the spread over splits is 8 to 10 points, against 5 to 6 with 30%. The depth-4 tree is never better
  than the forest and hardly changes between experiments.
- What the tree uses with all features (seed 0): first `failures`; for students without failures the
  second question is the mother's education (`Medu <= 2.5`), then `Medu` again, `Fedu`, `Dalc` and
  `Mjob_health`; for students with failures, `Fjob_teacher` and `Mjob_health`. Once the family data is
  available, the tree relies on the parents' education and jobs right after failures.
- The depth-4 tree (16 leaves) is legible in the notebook but too small for a slide.

Open:

- Confirm that `absences` and the demographic group stay out of every experiment.
- Keep test size 0.15 and depth 4 (the user's edits), or go back to 0.3 and depth 3?
- Group-wise numbers per experiment (who is rejected), a comparison notebook, then the network.

## 2026-11-26: slide deck, boosting, a neural network and the rates per group

Done on the user's request: a deck for the lesson (first-year liceo scientifico students, 14 years
old, 1 h 30, Italian), built on `slides/00_darft_template.pptx`. Everything new is in `slides/`;
the package is unchanged, `tests/test_evaluation.py` got one test. Threshold 14 everywhere (user).

- `slides/scripts/check_numbers.py` repeats the notebook procedure by calling the package. It
  confirms every data number of this diary, the ten values of the 2026-11-23 table and the stored
  outputs of notebooks 03 and 05. Stored outputs to know about: notebook 03 (as committed in
  `f7f2e51`) mixes two configurations (single split at test 0.1 and depth 3, stability at 0.15
  and depth 4); notebook 05 stores Portuguese, t = 13, depth 5, never written here; the
  excellence plots of notebook 01 include the G3 = 0 students.
- Boosting and network need no package code: `GradientBoostingClassifier()` (defaults: 100 trees
  of depth 3) and `StandardScaler` + `MLPClassifier(hidden_layer_sizes=(32, 16), alpha=0.1)` go in
  the same pipeline. The new test checks that both work with `repeated_mistakes` on toy data. 51
  tests pass; ruff is clean on the whole repo.
- Network training: with early stopping on a validation share it stopped after 12-14 passes and
  was no better than chance (5-fold ROC AUC on the training students of split 0: 0.48 for
  `school_only`, 0.61 for `all`). Without early stopping (200 passes) it reaches 0.70 and 0.68-0.69,
  like the forest (0.70, 0.70) and boosting (0.71, 0.69); alpha from 1e-3 to 1 changes nothing.
  Chosen on training students only.
- `slides/scripts/run_models.py`: 4 models, 5 experiments, 50 splits with the seeds of the
  notebooks; every test decision is saved, so rates per group can be computed. Tree and forest
  counts equal those of `check_numbers.py` split by split. Measured (maths, t = 14, test 15%),
  share of good students rejected, mean over 50 splits (lottery 72%):

  | Experiment | Tree depth 4 | Forest | Boosting | Network |
  |---|---|---|---|---|
  | school_only | 61% | 60% | 62% | 61% |
  | school_family | 64% | 57% | 60% | 59% |
  | school_habits | 66% | 53% | 57% | 58% |
  | all | 60% | 51% | 58% | 54% |
  | all_bonus | 59% | 46% | 47% | 52% |

- Rates per group, forest, decisions pooled over the 50 splits (each student is in the test set
  7-8 times), good students rejected, `school_only` -> `all`: mother without a degree 63% -> 84%,
  with a degree 57% -> 22% (selected 13% and 56% with `all`, ratio 0.22); rural 37% -> 68%, urban
  63% -> 48% (only 13 excellent rural students); girls 58% -> 53%, boys 62% -> 49%. Tree, boosting
  and network go the same way for mother's education and address.
- Shuffle importance measured as the increase of good students rejected (experiment `all`, 50
  splits x 5 shuffles): mother's education is first for all four models (forest 4.1 points,
  boosting 5.9, network 6.0, tree 8.1; spread across splits 5-8 points).
- Portuguese, t = 14 (backup slide): forest from 57% (`school_only`) to 43% (`all_bonus`),
  lottery 70%.
- Time on CPU: 6.9 min for maths (1000 models plus the importances), 4.4 min for Portuguese.
- Deck: `slides/presentation.pptx`, 80 slides (66 main, 14 backup), built by
  `slides/scripts/build_deck.py` from the template and the files in `slides/numbers/`; figures
  from `make_figures.py`. Speaker notes give the source of every number. ROC AUC is only on a
  backup slide for teachers.

Open:

- Lesson date on the title slide; the CC BY 4.0 licence is still to be verified.
- No renderer here: the deck needs a visual check in PowerPoint or LibreOffice.
- Boosting, network and the rates per group in the notebooks; the Lightning network
  (`slides/NN_proposal.md`, option 2).
- The rates per group have no error bars (pooled splits count the same students several times).

## 2026-11-27: audit of the slide deck and fixes

Ten read-only auditors checked `slides/presentation.pptx` (numbers recomputed from the files,
Italian language, conceptual accuracy, claims and fairness wording, layout against the template,
independent recomputation of the headline results), and two verifiers re-checked every finding.
Of 110 findings, 60 were confirmed, 13 disputed and 37 rejected. The independent recomputation
matched `run_models.py` (no number was wrong); the confirmed problems were wording, sources in the
notes, figures and layout. Fixed, in `slides/scripts/`:

- Numbers and sources: "half of the students between 9 and 14" was wrong (220 of 357 have 9 to 14
  inclusive, 62%); notes that cited notebooks 02-06 for depth 4 and the 85/15 split now cite the
  scripts; file lines of the example students; the lottery notes; slides 54 and 63 mixed the
  experiments `all` (51%) and `all_bonus` (46%) under "all the information", now named.
- Figures: the dot plots hid up to 3 of the 50 splits (fixed y axis), now every split is drawn; the
  overfitting sketch did not show the failure it described (seed chosen so that it does, errors
  printed, labelled as invented); the full tree is in Italian with yes/no on every branch; the tree
  colour is readable on white.
- Rules slide: paths now run to a leaf (they stopped at inner nodes).
- Fairness: the impossibility statement of the notes was too strong (corrected: equal rate of good
  students rejected, equal rate of non-excellent accepted and equal acceptance rate together are
  impossible with different base rates); four-fifths rule explained and sourced; the sex ratio is
  now computed as lowest over highest (0.89), like the other two; "scelti" became "accettati";
  the "spia" card no longer claims what no experiment tested; the NN and "303 students" claims
  are hedged; the table column "true excellent" now uses the pooled test share, like the others.
- Wording: "bravi" defined once; "estrazioni" everywhere (not "ripetizioni"); the forest's answers
  are not called "voti"; "dati sensibili"; "Slide di riserva"; no more words like "colonna" without
  explanation; quote of Article 3 checked on slide 3.
- Layout: orange number circles got readable text, small chart text raised to 12 pt, one caption
  from 11 to 12 pt, boxes enlarged where the longer texts needed it.
- New in the notes: planned minutes per part (86 of 90) and slides that can be skipped; why G1 and
  G2 are not used (correlation with G3: 0.97 and 0.89 in maths, measured in `data_facts.py`); how to
  frame the group exercise; GDPR art. 22, the Garante and the AI Act for question 5 (to be checked
  by the teacher).
- `run_models.py` was run again to add `corr_g2_g3`, `corr_g1_g3`, `age_min`, `age_max` to
  `summary.json`: every result is identical (tree and forest still equal `check_numbers.py` split
  by split).

Open:

- Disputed findings left as they were: the two `[TODO]` placeholders (date, licence) stay visible on
  purpose; moving the cluster slide to the backup was not done because the brief asks for a brief
  mention of the cluster workflow.
- The deck was checked with an approximate preview only (no LibreOffice here); native charts were
  not rendered, so a look in PowerPoint is still needed.

## 2026-11-28: 

Now I want to prepare the slides in my own way, so I write the `slides/lecture_structure.md` file with a detailed structure.