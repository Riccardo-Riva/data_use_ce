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
## 2026-11-28: new analysis for the restructured lesson (no deck yet)

Done on the user's request, following `slides/lecture_structure.md`. The deck is not rebuilt yet:
it waits for the user's answers to the questions below.

- Config: `configs/experiments.yaml` adds the three lesson experiments, `basic` (school +
  demographic), `basic_family` (+ family_socioeconomic) and `basic_family_lifestyle`
  (+ lifestyle_health). The old five experiments stay because notebooks 02-06 use them.
  `tests/test_features.py` updated (the demographic group is now used).
- Old deck material (`scripts/`, `figures/`, `numbers/`, `outline.md`, `NN_proposal.md`,
  `presentation.pptx`) moved to `slides/old/`, to be deleted once the new deck exists.
- Package: `validation.py` (nested repeated cross-validation, metrics, baselines, a
  `BalancedMLPClassifier` that weights the classes like `class_weight="balanced"`) and
  `fairness.py` (rates per group, summary ratios, counterfactual "flip" tests). Toy-data tests in
  `tests/test_validation.py` and `tests/test_fairness.py`: 69 tests pass, ruff is clean.
- Design, chosen because the lesson keeps only training and validation:
  - outer 5-fold x 10 repeats (`random_state=0`), the same splits for every experiment, model and
    dropped feature, so comparisons are paired; each student is validated once per repeat;
  - hyperparameters tuned inside each training fold (3-fold grid search on balanced accuracy),
    so the validation numbers are not optimistic;
  - balanced training and "eccellente" when the probability is >= 0.5. Without balancing the
    models almost never say "eccellente";
  - feature importance as the user asked: the model is retrained from scratch without the feature
    (same splits, same tuning), loss of balanced accuracy and ROC AUC paired per repeat. No
    permutation importance;
  - groups: sex, address, school, mother with a degree (Medu == 4), internet, family support.
    Amplification = (selection-rate ratio min/max) / (real excellent-share ratio min/max); below 1
    the model widens the real gap;
  - flip test: the decision again with one input changed (sex, address, school, internet, famsup
    swapped; Medu set to 4 or to 1); proxy test: a forest guesses a removed attribute from the
    other `basic_family_lifestyle` inputs.
- Scripts in `slides/scripts/`: `run_experiment.py`, `tasks.py`, `submit_all.sh` (slurm array on
  `cpu-all`), `proxy_test.py`, `overfit_curve.py`, `collect_results.py`, `results_figures.py`,
  `results_fairness_figures.py`, `toy_figures*.py`, `dataset_figures.py`. Outputs in
  `slides/numbers/{mat,por}_t14/` and `slides/figures/{toy,data_*,results_*}/`.
- Assets: 33 crops from Murphy, *Probabilistic Machine Learning: An Introduction* (CC BY-NC-ND 4.0:
  no modifications, so English figures with Italian captions, or Italian versions regenerated
  from the MIT-licensed pyprobml code) in `slides/figures/textbook/` with `SOURCES.md`; paper
  crops in `slides/figures/paper/`; about 45 open-licence web images in `slides/figures/web/`
  with sources in three files (`SOURCES_part1_verified.md`, `SOURCES_part2.md`,
  `SOURCES_part3_recovered.md`: the first image agent was stopped by a usage limit before
  writing its own list, so its sources were recovered from its download metadata). Notes in
  `slides/research/dataset.md` and `slides/research/definitions_and_cases.md`. Suggestions on the
  lesson plan in `slides/lecture_suggestions.md`.
- Slurm: 165 tasks per dataset, 4 CPUs each. 4 of 330 tasks failed with a transient joblib
  semaphore error (`FileNotFoundError` in `_SemLock._rebuild`) and passed on resubmission. Summed task
  time: maths 1091 min (forest 794, network 266, tree 32), Portuguese 1251 min; the longest task
  19 min (a forest). Wall clock about 1 h 30 with
  queueing.
- Measured, maths (n = 357, 100 excellent), mean over 10 repeats, balanced accuracy (std):

  | Experiment | Tree | Forest | Network |
  |---|---|---|---|
  | basic | 0.617 (0.016) | 0.621 (0.017) | 0.620 (0.022) |
  | basic_family | 0.596 (0.030) | 0.615 (0.020) | 0.611 (0.028) |
  | basic_family_lifestyle | 0.596 (0.024) | 0.643 (0.009) | 0.633 (0.012) |

  Baselines: "sempre non eccellente" accuracy 0.720, balanced 0.50; lottery 0.50.
  Portuguese (n = 634): basic 0.63-0.64, basic_family 0.62-0.68, basic_family_lifestyle
  0.63-0.67 (std 0.01-0.02); "sempre non eccellente" accuracy 0.694.
- Reading: the overall quality hardly moves with more data (differences of 1-4 points, often
  within the std), but who is selected does. Forest, maths, mother with a degree vs not: real
  excellent-share ratio 0.48, selection ratio 0.67 with `basic` and 0.22 with `basic_family`
  (amplification 1.40 -> 0.46); address: real 0.53, selection 0.68 -> 0.36. Portuguese goes the
  same way (mother's degree 0.78 -> 0.34, real 0.52; address 0.77 -> 0.46, real 0.70). In `basic`
  the school attended already weighs a lot in maths (selection ratio MS/GP 0.14, real 0.56).
- Flip test, maths forest `basic_family`: setting Medu to 1 changes 26% of the decisions, to 4
  changes 19%; swapping sex in `basic` changes 24%. Proxy test (ROC AUC, maths / Portuguese):
  mother with a degree 0.92 / 0.93, address 0.72 / 0.75, sex 0.70 / 0.74.
- Drop-column importance: no single feature costs more than about 2 points of balanced accuracy,
  with a std of similar size; correlated features replace each other (Medu/Fedu, Dalc/Walc), so
  the comparison between experiments (dropping a whole group) is the stronger evidence.

Open:

- Questions for the user: maths or Portuguese for the deck; whether `demographic` stays in
  experiment 1; decision rule (balanced + 0.5, or a fixed number of places); textbook figures in
  English or regenerated in Italian; deck format; which suggestions to adopt.
- The result figures were produced but not yet checked visually.
- The review agent of the workflow was stopped by the usage limit; the consistency review
  (leakage, paths, flip test, pairing) was done by hand and found no problem.
- Delete `slides/old/` once the new deck exists; decide whether notebooks 02-06 move to the new
  experiments.

## 2026-11-28: sex, school, higher and reason out of the lesson experiments

Decisions, from the user (answers to the questions of the previous entry):

- Experiments: sex, the school attended, `higher` and `reason` are no longer used. They moved to
  `bonus` (no lesson experiment uses it). Now `school` = failures, traveltime; `demographic` = age.
  So `basic` has 3 features, `basic_family` 15, `basic_family_lifestyle` 22.
- Dataset: the one where the message is stronger, to be chosen on the new results.
- Textbook figures stay in English; the user translates them while speaking.
- Deck: `.pptx` on the template, PNG figures, Italian speaker notes; make every slide, the user cuts.
- Metrics on the slides: accuracy, sensibilità (recall), precisione; equal opportunity for the
  groups. English terms stay in English when they are the usual ones (feature, label, training...).
- Suggestions accepted: vocabulary on the "input -> output" slide, mean ± std, correlation is not
  causation (while saying that the mother's education is a good proxy for the grade), proxies by
  voice, feedback loop in the notes, minors' consent, the law and the real cases as short slides
  with a link, the YouTube/Instagram feed. Rejected: dataset-shift critique, polls, the activity.
  Do not focus on sex.

Why sex and school were taken out, measured on the previous runs (experiment `basic`, which had
them): dropping them costs no accuracy (balanced accuracy loss between -0.016 and +0.014, within
the std of 0.01-0.03, maths and Portuguese, all models), but they move many decisions. Swapping
sex changes 19-28% of the decisions; in maths the forest recognised 9% of the excellent students
of the second school (MS, 42 students) against 67% for the first (GP).

- `proxy_test.py` also tests the school attended. `submit_all.sh` retries a failed array task once
  after 60 s (the transient joblib semaphore error).
- Outputs of the previous groups moved to `slides/old/groups_v1_2026-11-28/` (numbers and
  figures), so that the runner does not reuse them. New runs submitted for both datasets (129 tasks
  each), plus the dataset figures. 69 tests pass; ruff is clean.

Open: the user asked for a clearer explanation of the decision rule (threshold 0.5 with balanced
training, or a fixed number of places).

## 2026-11-28: rule B (fixed number of places) for one slide

Decision, from the user: the lesson uses rule A (accepted when the probability is >= 0.5, with
balanced training); rule B (the school has a fixed number of places) gets a single slide before
part 3.

- `evaluation.fixed_places_decisions(oof, y)`: in each (repeat, fold), accept among the validation
  students the share with the highest probability equal to the excellent share of that fold's
  training students. Uses the stored out-of-fold probabilities, so nothing is retrained. Toy test
  on 8 students; 70 tests pass, ruff clean.
- `slides/scripts/fixed_places.py`: tables `fixed_places_summary.csv`, `fixed_places_groups.csv`
  and the figure `posti_fissi.png` (sensibilità = precisione per model and experiment, with the
  lottery line; excellent students accepted per group of one attribute, forest). Chained after
  collect in `submit_all.sh`.
- Checked on the runs of the previous groups (maths): with fixed places sensibilità = precisione =
  39-48%, lottery 28%; excellent students accepted, mother with a degree vs not: 48% vs 34% with
  the basic data, 76% vs 10% once the family data is added. To be recomputed on the new groups.
- Figure labels now say "Sensibilità" and "Precisione"; experiment 1 is "Base (bocciature,
  viaggio, età)".

## 2026-11-28: dataset figures as a notebook

- `notebooks/lesson/02_dataset.ipynb`: the figures and numbers of `dataset_figures.py` in a
  notebook, one cell per output file, so that each figure can be changed and redrawn on its own.
  Parameters `DATASET`, `THRESHOLD`; outputs in the same folders and with the same names
  (`slides/figures/data_<dataset>/`, `slides/numbers/<dataset>_t<threshold>/`). The group columns
  are read from `configs/feature_groups.yaml`; the long Italian descriptions (`FEATURES`), the
  short tick labels and the group titles stay in a notebook cell, as they are only used here.
  The script is left as it is.
- `apply_style()` is called, then the notebook goes back to the sizes the dataset figures were
  drawn with (15 pt font, matplotlib relative sizes, no constrained layout, since the grids use
  `tight_layout`): with the shared style alone the figures would change.
- Checked on slurm (`cpu-all`, mat and por, outputs in a scratch folder): all 24 PNG files and both
  `feature_table.csv` are byte-identical to the script's outputs. `data_facts.json` matches
  except the last digit of three correlations (e.g. 0.8918050309914126 vs ...127): the same
  expression gives the notebook's values on the node where it ran, so it is floating-point
  rounding of the node, not the code.

Open: `HIGHLIGHTS` still shows `higher` and `school`, which are now in `bonus` (no lesson
experiment uses them).

## 2026-11-28: toy figures of section 1 as a notebook

- `notebooks/lesson/01_toy_models.ipynb` draws the 15 toy figures of section 1 (line frames 1-6,
  loss landscape, tree partitions and diagram, forest, network vs line, network training,
  overfitting boundaries and curve, accuracy trap) and writes them in `slides/figures/toy/`, under
  the same names. Helpers come from `data_use_ce.lesson_style` and `data_use_ce.toy_plots`.
- One code cell per figure, with its data, its model and all its plotting code, so that colours,
  labels and sizes can be changed in place. The data generators used by more than one figure
  (`line_data`, `box_data`, `noisy_data`) and the line model (`loss`, `gradient_descent`,
  `equation`) are defined once per section; every figure cell regenerates its data from the seed,
  so a cell can be re-run alone. `SMOKE` keeps the reduced counts of the script's `--smoke`.
- `save_and_show` saves through `lesson_style.save` (which closes the figure) and shows the written
  PNG, so what the notebook shows is what the slides get.
- Checked on slurm (`cpu-all`, outputs in a scratch folder): all 15 PNG files are pixel-identical
  to the reference ones in `slides/figures/toy/`, which the script also still reproduces exactly.
  Run time 48 s with kernel start-up (the script alone: 10 s). Shipped without outputs; ruff clean.
- `slides/scripts/toy_*.py` are left as they are.

Open: delete the toy scripts once nothing else uses them, or keep one source only.

## 2026-11-28: groups and discrimination figures as a notebook

- `notebooks/lesson/04_discrimination.ipynb` redraws the 17 figures about groups from the tables
  computed on slurm (`load_tables` on `slides/numbers/<dataset>_t<threshold>/`): `selezione_<attr>`
  (6, forest), `selezione_gruppi_<model>` and `eccellenti_riconosciuti_gruppi_<model>` (3 + 3),
  `rapporto_selezione`, `amplificazione`, `controfattuale`, `proxy`, and `posti_fissi` (only the
  drawing of `fixed_places.py`, from `fixed_places_summary.csv` and `fixed_places_groups.csv`).
  Output in `slides/figures/results_<dataset>/`, same names. Parameters: `DATASET`, `THRESHOLD`,
  `ATTRIBUTE` (groups of the rule-B panel).
- One code cell per figure family with all its plotting code inline (the bars per group are
  repeated in the three cells that use them, so each can be changed alone). Labels defined only in
  `results_fairness_figures.py` (`ATTRIBUTES`, `MAIN_MODEL`, `PROXY_IT`) are in a settings cell;
  everything else comes from `data_use_ce.lesson_style`. `show(save(...))` displays the written PNG.
- Checked on slurm (`cpu-all`, scratch output folder): for both `mat` and `por` all 17 PNG files
  are byte-identical to the ones written by the scripts on the new runs (also on the archived v1
  tables). Cell execution 10 s per dataset. Shipped without outputs; ruff clean.
- `slides/scripts/` left as they are.

Open, seen while checking (the notebook keeps the scripts' look): in `proxy.png` the "a caso"
label overlaps the title; `rapporto_selezione`/`amplificazione` panels have different x ranges per
model, and `controfattuale` different y ranges, so models are hard to compare; the rule-B panel
uses the class colours (orange/blue) for the two groups.

## 2026-11-28: model results figures as a notebook

- `notebooks/lesson/03_results.ipynb` redraws the 12 model-results figures from the tables computed
  on slurm (`load_tables` on `slides/numbers/<dataset>_t<threshold>/`): `confusione_albero`,
  `confronto_modelli`, `importanza_<metric>_<experiment>` (2 metrics x 3 experiments),
  `albero_<experiment>` (3; the trees are fitted on all students in the cell, as the script does)
  and `overfit_tree` (only the drawing of `overfit_curve.py`, from `overfit_curve.csv`). Output in
  `slides/figures/results_<dataset>/`, same names. Parameters: `DATASET`, `THRESHOLD`. The fairness
  figures are in `04_discrimination.ipynb`.
- One code cell per figure family with all its plotting code inline; `TOP_FEATURES` and
  `TREE_MAX_DEPTH` sit in their cells, and the short overfit panel titles (`OVERFIT_TITLE`) too,
  since they differ from `EXPERIMENT_IT`. The overfit cell creates its figure with `layout="none"`
  and calls `tight_layout`: same pixels as the script (constrained layout replaced by tight), without
  the "layout has changed to tight" warning. Each cell shows the written PNG.
- Checked on slurm (`cpu-all`, scratch output folder): for both `mat` and `por` all 12 PNG files
  are pixel-identical to the ones written by the scripts on the new runs (also on the archived v1
  tables, mat). Execution 12 s per dataset with kernel start-up. Shipped without outputs; ruff clean.
- `slides/scripts/` left as they are.

Open, seen while checking (the notebook keeps the scripts' look): in `overfit_tree.png` the dotted
best-depth line crosses the legend of the first panel, the y axis is 0.4-1.0 instead of percentages
and the titles are lower case; in the `importanza_*` figures each model has its own x range, and
the ROC title reads "curva roc" (`.lower()`); in the trees, one-hot questions read as double
negatives ("Internet a casa ≠ sì ?", "Città o campagna ≠ città ?"), the basic tree title says
"almeno 1 studenti per foglia" (the default, could be left out), and "Bocciature passate ≤ 0 ?"
could read "nessuna bocciatura?".

## 2026-11-28: results with the new groups, Portuguese chosen for the deck

- Reruns with the new groups finished for both datasets (129 tasks each, 4 transient failures
  retried automatically by `submit_all.sh`), with collect, result figures and rule B.
- Choice (the user asked for the dataset where the message is stronger): **Portuguese**.
  Forest, excellent students accepted (equal opportunity), mother with a degree vs not:

  | | Portuguese (n = 634) | Maths (n = 357) |
  |---|---|---|
  | basic | 69% vs 73% (equal) | 81% vs 65% |
  | + family | 92% vs 45% | 79% vs 22% |
  | balanced accuracy, basic -> + family | 0.60 -> 0.65 (std 0.01) | 0.62 -> 0.60 |

  In Portuguese the gap appears only when the family data is added, and the school really gains
  accuracy by adding it: a trade-off between accuracy and discrimination, which is the question
  for the class. Internet at home: selection ratio 0.82 -> 0.20. Rule B (fixed places): excellent
  accepted 40% vs 51% with basic data, 84% vs 23% with family data. Proxy test: mother with a
  degree guessed from the other data with ROC AUC 0.93.
- Notebooks `notebooks/lesson/01`-`04` reproduce every figure pixel by pixel (entries above).
  The user asked to keep the figure scripts in `slides/scripts/` for now. Readability fixes are
  made in the notebooks only, so rerunning the old figure scripts (also chained in
  `submit_all.sh`) would overwrite them with the old look.
- Deck: `slides/deck_outline.md` is the slide-by-slide plan; `build_deck.py` builds it from the
  template with one module per part (`deck_part0_intro`, `deck_part1_models`, `deck_part2_data`,
  `deck_part2_results`, `deck_part3_end`, `deck_backup`), helpers in `deck_style.py`, numbers
  through the getters of `deck_data.py`, and `deck_try.py` builds one module alone.

## 2026-11-28: readability fixes of the lesson figures

Notebooks `02_dataset`, `03_results` and `04_discrimination` changed (`lesson_style.py` and
`slides/scripts/` untouched); figures regenerated for por and mat by running a copy of each
notebook per dataset on slurm (`cpu-all`, copies deleted afterwards). Exactly the figures below
changed (checksums before and after); all the others are byte-identical.

- Trees (`albero_*.png`): every question is positive and every arrow says «sì» or «no» (sklearn
  only labelled the first split). A one-hot column sends the students *without* the value to the
  left, so a two-value feature asks for the other value and keeps «sì» on the left ("Internet a
  casa = no ?", "Abita in campagna ?"); a feature with more values asks for the value itself and
  «sì» is the right arrow ("Lavoro madre = servizi ?"). Wording overrides in `QUESTION_IT`
  ("Nessuna bocciatura ?" for failures ≤ 0, address, Pstatus, famsize). The title mentions
  "almeno N studenti per foglia" only when N > 1, and drops "a sinistra = sì". Checked against
  child counts computed from the raw columns: por + famiglia, internet = no -> 15 of 165,
  Mjob = services -> 19 of 91; mat + famiglia, campagna -> 28 of 109, Fjob = teacher -> 22 of 185.
- `confusione_albero.png`: accuratezza, sensibilità and precisione under each matrix
  ("precisione –" for the always-no model).
- `confronto_modelli.png`: first panel is accuratezza, with the always-no model (69% por, 72% mat)
  as a blue dashed line next to the lottery: no model beats it on accuracy.
- `importanza_*.png`: shared x axis across the model panels; title "curva ROC" (only the first
  letter lower-cased).
- `overfit_tree.png`: legend under the panels (with the best-depth line), percent y axis, titles
  from `EXPERIMENT_IT`.
- `proxy.png`: "a caso" above the top of the line, title padded. `posti_fissi.png`: the two groups
  in purple and dark grey (`GROUP_COLORS`), not the class colours.
- `rates_highlights.png`: chosen from the data among the lesson groups: the 6 features with the
  largest standard deviation of the excellent share over their values, weighted by students per
  value (max - min was driven by values with a handful of students). por: failures, age, Medu,
  Mjob, Dalc, health; mat: failures, Medu, Mjob, Fjob, Dalc, Walc. Scale meaning under the title
  of the 0-4 / 1-5 features (`SCALE_IT`).

- Follow-up (user's choice): one-line metrics made `confusione_albero.png` 26 in wide instead of 21,
  so its text shrank by about 20% on the slide; they are now three stacked lines, anchored in points
  under the axis label, with figure 20.8 x 6 in: 3988 x 1237 px vs 3995 x 1231 before, same sizes.

Open: `data_facts.json` was rewritten by the rerun (untracked, so not diffed; the last digits of
the correlations depend on the node, see the dataset-notebook entry).

## 2026-11-28: the new deck (97 slides)

- `slides/presentation.pptx`, built by `uv run --with python-pptx python slides/scripts/build_deck.py`
  from the template, the Portuguese tables and the figures. 97 slides: title; Parte 0 (goal,
  toy models, the opening questions); Parte 1 (definitions of AI and ML, everyday examples with
  the YouTube/Instagram feed, input -> output with the vocabulary, the loss and six training
  frames, gradient descent, tree / forest / network, overfitting, 5 parts x 10 repeats);
  Parte 2 (the dataset, features and data categories, consent at 14, the scenario, threshold 14,
  the three situations, correlation is not causation, evaluation: confusion matrix, accuracy
  trap, sensibilità and precisione, mean ± std; results, drop-column importance, equal
  opportunity, flip test, "un po' più precisi, molto più ingiusti", rule B); Parte 3 (summary,
  AI Act, GDPR, Buona Scuola, UK 2020, scale of large models, data everywhere, the questions
  again, thanks); 19 backup slides ending with the list of image credits.
- Code: one module per part (`deck_part0_intro`, `deck_part1_*`, `deck_part2_*`,
  `deck_part3_*`, `deck_backup*`), helpers in `deck_style.py`, numbers only through
  `deck_data.py`, `deck_try.py` builds one module alone. Written by five agents in parallel;
  the session restarted while four of them were checking their work, which they completed in
  the old process (files stopped changing at 18:17).
- `slides/scripts/preview_deck.py`: approximate renderer (no LibreOffice here) that draws every
  slide as PNG and warns about text overflow, overlaps, shapes off the slide and small fonts.
  Final run: no overflow, no overlap; the remaining warnings are the image placeholder of the
  UK protests (no openly licensed photo exists) and the 11 pt credit lists. The pptx skill's
  validator passes (`--original` the template); every slide has Italian speaker notes.
- Fixes after assembly: four overflowing texts shortened; the caption of "Tre modelli, tre
  situazioni" now says that no model beats "sempre non eccellente" in accuracy (the figure's
  first panel became plain accuracy).

Open:

- Visual check in PowerPoint (the preview is approximate); lesson date on the title slide.
- 97 slides for 90 minutes: the user cuts (slides marked "saltabile" in the notes go first).
- Placeholder: UK 2020 protest photo.

## 2026-11-29: part-1 figures with the decimal comma, schoolsup label, privacy facts

What changed:

- `lesson_style.comma_number` / `comma_ticks` (moved from notebook 01, which now imports them,
  test on toy axes): tick labels with the decimal comma and the typographic minus. Notebook 05
  uses them in `iris_albero_regioni.png` (it had "1.0, 1.5" next to "1,5" of `iris_punti.png`),
  `foresta_bootstrap.png` ("1.00, 1.25" -> "1, 1,25") and `attivazioni.png` ("0.2" -> "0,2").
  The other 05 figures were checked by eye: no ticks or already comma/percent.
- `iris_punti.png` uses the same legend box as `iris_albero_regioni.png` (white, no edge:
  invisible on white, the PNG is byte-identical). The two PNGs have the same size (1523 x 1123)
  and differ only inside the axes area: same ticks, labels and legend position.
- schoolsup: «Sostegno scolastico (extra)» -> «Supporto didattico extra della scuola» in notebook
  02 (`PANEL_TITLE`, `FEATURES`), because «sostegno» at school means disability support, i.e.
  health data (legal check in `slides/research/data_categories_check.md`). It is not in
  `lesson_style.FEATURE_IT`. `rates_excluded_1.png` regenerated for por and mat: the title wraps
  on three lines and fits.
- Notebook 02, new cell before the facts cell: `unique_quasi_identifiers_n/_share` (students
  who are the only one of the raw file, grade 0 included, with their combination of school, sex,
  age, address, famsize, Pstatus, Medu, Fedu, Mjob, Fjob) and `minors_n/_share` (age < 18 after
  dropping G3 == 0) in `data_facts.json`; `n_raw` was already there.
- `slides/figures/toy/README.md` rewritten for the notebook figures (one row per file, JSON
  key); the old `01_*` ... `06_*` files listed as superseded (kept on disk).

Numbers:

- por: 537 / 649 unique = 82,7% (same as the legal check), 464 / 634 minors = 73,2%.
- mat: 341 / 395 unique = 86,3%, 263 / 357 minors = 73,7%.
- md5 of every other output of notebooks 01, 02 (por, mat) and 05 unchanged: only
  `iris_albero_regioni.png`, `foresta_bootstrap.png`, `attivazioni.png`,
  `rates_excluded_1.png` (por, mat) and the two `data_facts.json` changed; the old keys of
  `data_facts.json` serialise to the same md5 as before.

Open:

- `rates_comments.md` (por, mat) still says «Sostegno scolastico extra».
- `deck_part1_validation.py` and `deck_part2_eval.py` still use `05_overfitting_*` and
  `06_trappola_accuratezza.png`; the notebook versions are `overfitting_*` and
  `trappola_accuratezza.png`.

## 2026-11-29: deck v3 from the author's review of v2

The author reviewed the 97-slide deck (`slides/261130_presentation_v2.pptx`, comments in the
speaker notes of slides 1-59). All comments, the answers to the author's questions and the
slide-by-slide plan are in `slides/deck_v3_plan.md`. Output: `slides/261130_presentation_v3.pptx`
(111 slides; v2 left untouched).

What changed:

- Style, every slide: no grey/coloured boxes (except the power-vs-interpretability table, which
  the author liked), plain black text, classic Office bullets and numbering, big figures,
  technical Italian, formulas where useful, explanations in full speaker notes again (the v2
  notes had been replaced by the review comments). Dividers without subtitles.
- `deck_style.bullets` (lists; level-1 items get their outline level and numbered items an
  explicit start, so PowerPoint does not restart the numbering after a sub-item) and
  `deck_media.formula` (mathtext formula rendered to a cached PNG in `slides/figures/formulas/`).
  Pictures, credits and slide order moved to `deck_media.py` to keep `deck_style.py` under 300
  lines. Each module now builds only its own slides; `build_deck.py` calls them in order.
- Part 1 uses the Iris dataset instead of invented students (notebooks `01_toy_models.ipynb`,
  new `05_models.ipynb`; shared `toy_plots.iris_petals/scatter_iris` with a test): points then
  tree regions as consecutive frames, the training of a line (cross-entropy, full-batch
  gradient descent, frames at epochs 0-1000, "epoca" defined), loss formulas (MSE, error rate,
  cross-entropy), Gini impurity, depth on well-separated synthetic clusters, the Titanic tree
  redrawn in Italian, bootstrap trees, sigmoid/ReLU, LLM next-word and feed probabilities
  (illustrative values). Training/validation now precedes overfitting; v2 slides 33, 34 and 54
  removed; sensibilità/precisione before the trap in our data.
- 1955 Dartmouth (portraits of McCarthy, Minsky, Shannon; no free portrait of Rochester), seventy
  years of training compute (OWID data redrawn to 2026), AI Act definition.
- Part 2: map without Beja; data categories rewritten from the legal check
  (`slides/research/data_categories_check.md`: all variables are personal data, only health and
  - by prevailing interpretation - alcohol are art. 9, "categorie particolari" not "sensibili",
  consent at 14 only for online services/AI, no names but not anonymous); «La nostra Scuola»
  rewritten as a statement of position; one slide per rates figure (10, all variables including
  the excluded ones, comments in the notes); correlation vs causation with a spurious
  correlation (Tyler Vigen, CC BY 4.0) and the four explanations; drop-and-retrain importance
  with its formula; legal module split out of the scenario module (`deck_part2_legal.py`).
- Part 3 and backup restyled; law slides corrected (two Consiglio di Stato rulings, UK 2020 "the
  higher of teacher and calculated grade", GDPR art. 22 safeguards, AI Act high-risk/profiling,
  FRIA, Reg. 2026/1744 dates). The model-size slide shows Moore's law instead of repeating the
  compute chart. The "eccellenti per valore" backup slides moved into the main part.
- Image credits: collected from the credit line of every slide (now wherever it sits), links
  added for Murphy, Milborrow and the network diagram.

How it was done: a first workflow (figures via slurm, web images, legal check), a second one
rewriting the modules part by part. The second stopped at the usage limit after the writers of
part 0, part 1 and part 3/backup and the figure fixes had finished; the part-2 writers were cut
off near the end and the per-part reviews and the credits agent never ran. I finished part 2 and
reviewed the whole deck myself from the preview (numbering, repeated chart, question wording,
schoolsup label in the comments, credits, file sizes, long lines).

Checks: build OK (111 slides); preview: no overflow or overlap, warnings only for the 10-11 pt
credit lines and the UK 2020 placeholder; pptx validator passed; `ruff check .` clean; pytest 75
passed. Nothing committed.

Open:

- Look at the deck in PowerPoint (the preview is approximate: it always draws "1." for numbered
  lists, the XML has the right numbers).
- 111 slides for 90 minutes: the author will cut (several slides are marked «Saltabile» in the
  notes; the 10 data-exploration slides can be reduced).
- Slides 60-77 of v2 (now about 73-96) and the backup were restyled without the author's
  comments; the independent per-part reviews did not run.
- UK 2020 photo: still a placeholder (no free image).
- `deck_part2_results_fairness.py` is 303 lines.
- The old figure scripts in `slides/scripts/toy_figures*.py` produce the superseded `01_*`-`06_*`
  files; the notebooks are the source now.

## 2026-11-30: deck v6 from the author's review of v5

The author edited the deck by hand (Google Slides export, `261130_presentation_v5.pptx`, 89
slides) and wrote review notes in the speaker notes. v5 is no longer produced by the deck
modules, so it is not rebuilt: `slides/scripts/edit_v6.py` (helpers in `edit_v6_tools.py`, notes
text in `edit_v6_notes.py`) opens v5, changes only the slides named in the review and writes
`261130_presentation_v6.pptx`. v5 is untouched. Slide numbers below are those of v5 (unchanged in
v6: no slide added or removed).

What changed:

- 2: GDPR written in full ("Regolamento generale sulla protezione dei dati (GDPR)").
- 3: the grade histogram is a plain histogram with blue bars (`grade_histogram_plain.png`, new
  cell in notebook 02); the excellent/not split stays on slide 50.
- 8, 13, 30, 44: the review asked questions or for notes; the answers are now the speaker notes
  (who McCarthy, Minsky, Shannon and Rochester were and what the 1955 proposal is about; why
  Fisher and Anderson made the Iris data and why versicolor and virginica are hard to tell apart
  by eye; Titanic tree accuracy about 80% from the leaf numbers, 17% of the "non sopravvive" leaf
  survived; Cortez and Silva's stated aim is both to predict and to find the key variables).
- 14: label values y = 0, 1, 2 in the text and in the legend (`iris_punti_label.png`, notebook 01).
- 17: E is the number of errors (no 1/N).
- 27-28: 27 speaks only of the threshold and says it is computed from the training data; nodes,
  leaves, depth and the meaning of p_k, N_L, N_R, G_L, G_R moved to 28 (tree picture smaller).
- 32: no bootstrap: title "Random forest: il voto della maggioranza", majority-vote formula, new
  figure `foresta_voto.png` (notebook 05: all points drawn, 50% majority line; the trees are
  still trained on bootstrap samples, only the slide does not name it).
- 44: purpose "prevedere il rendimento e capire quali fattori sono legati all'insuccesso". The
  slide had no mention of G1/G2, so nothing to remove there.
- 45-48: colours mean the three groups (green: data the school has, yellow: family, red:
  lifestyle and health): legend on 45 relabelled, the four non-health boxes on 47 now red, no
  fills on 48 (the legal categories do not follow the groups). 52 already matched.
- 63: real data instead of margarine/divorces: monthly US ice cream production (USDA NASS Dairy
  Products Annual Summary, thousand gallons, shown as million litres) and accidental drowning
  deaths (CDC WONDER, ICD-10 W65-W74), 2015-2019, r = 0.74 over 60 months; data with sources in
  `slides/research/gelati_annegamenti_usa.csv`, chart from the new notebook
  `06_correlation.ipynb`, notes added. Caveat: production, not consumption (no monthly
  consumption series exists); production peaks in June, drownings in July.
- 64: chance example now mozzarella consumption vs civil engineering doctorates (USA 2000-2009,
  r = 0.96, Tyler Vigen; the page survives only on the Wayback Machine).
- 66: no "iperparametri"; text "Albero di profondità 3, allenato su tutti i 634 studenti con i
  dati di base". No other slide text mentions hyperparameters.
- 70-71: no mention of the 10 repetitions: notes removed from `confusione_albero.png` and
  `confronto_modelli.png` (notebook 03), the caption line on 71 deleted, and the error bars of 71
  removed too (unexplained bars would raise the same question).

Other review comments (all "ok", 33) need no change; the review comments stay in the notes of
every slide not listed above.

Checks: notebooks 01, 02, 03, 05, 06 run on slurm without errors; v6 validator passed (against
v5); text diff v5 → v6 touches only the slides above; preview: no new warnings (slides 6, 42 and
88, untouched, show the same estimated overflow as v5); `ruff check .` clean; pytest 75 passed.
Nothing committed.

Open:

- Look at v6 in PowerPoint: subscripts (x_j, p_k, N_L...) are runs with a baseline offset that
  the preview does not draw.
- The deck modules (`build_deck.py`, `deck_*.py`) no longer describe the deck in use; they still
  build v3. `deck_part1_models_net.py` points to `foresta_bootstrap.png`, which notebook 05 no
  longer writes (the old file is still on disk). Decide whether to delete the generator.
- Slides 73, 74, 77, 78 and 80 still mention averages over 10 repetitions (not in the review).
