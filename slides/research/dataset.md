# Dataset section: factual base

Factual base for part 2 of the lesson ("Applicazione del Machine Learning a un caso specifico").
Every fact is followed by its source in square brackets:

- `[paper p.N, Section]`: Cortez & Silva 2008, `literature/student.pdf` (8 pages; page numbers are
  PDF pages).
- `[UCI]`: https://archive.ics.uci.edu/dataset/320/student+performance (checked 2026-11-28).
- `[student.txt]` / `[student-merge.R]`: files shipped with the UCI archive, in
  `data/raw/student-performance/`.
- `[computed: mat]` / `[computed: por]`: computed from `student-mat.csv` / `student-por.csv`
  (sep=`;`). "After dropping" means after removing the rows with G3 == 0, as `load_students` does.
- `[web]`: other web pages, linked inline.

Suggested Italian wording for slide bullets is in the blocks marked **IT**.

---

## 1. Citation and licence

- Dataset citation: Cortez, P. (2008). *Student Performance* [Dataset]. UCI Machine Learning
  Repository. https://doi.org/10.24432/C5TG7T `[UCI]`
- Dataset licence: **CC BY 4.0** (Creative Commons Attribution 4.0 International). Sharing and
  adapting are allowed for any purpose, as long as credit is given. `[UCI]` (This settles the
  "licence still to be verified" item in `docs/DIARY.md`.)
- Donated to UCI on 2014-11-26. UCI lists 649 instances and 30 features. `[UCI]`
- Paper: P. Cortez and A. Silva, "Using Data Mining to Predict Secondary School Student
  Performance", in A. Brito and J. Teixeira (eds.), *Proceedings of the 5th FUture BUsiness
  TEChnology Conference (FUBUTEC 2008)*, pp. 5-12, Porto, Portugal, April 2008, EUROSIS,
  ISBN 978-9077381-39-7. `[web: UCI citation and RepositóriUM record, see search results]`; the
  title, authors and affiliation (University of Minho, Guimarães) are on `[paper p.1]`.
- Paper licence: open access in the University of Minho repository
  (https://repositorium.uminho.pt/handle/1822/8024, labelled "Acesso aberto", peer reviewed). The
  record shows **no Creative Commons licence**. So the figures cropped from the paper are
  **copyright of the authors/publisher: cite them, and prefer re-typesetting the numbers**. `[web]`

**IT** (citation line for the slide footer):
> Dati: P. Cortez, A. Silva (2008), *Using Data Mining to Predict Secondary School Student
> Performance*, FUBUTEC 2008. Dataset UCI "Student Performance", doi:10.24432/C5TG7T, licenza CC BY 4.0.

---

## 2. When, where, how, why

### When and where
- School year **2005-2006**. `[paper p.2, Student Data]`
- **Two public secondary schools in the Alentejo region of Portugal**. `[paper p.2, Student Data]`
- School names: **Gabriel Pereira** (code `GP`) and **Mousinho da Silveira** (code `MS`).
  `[paper p.3, Table 1]` `[student.txt]`
- **Towns: not stated in the paper.** The two Alentejo secondary schools with these names are the
  Escola Secundária Gabriel Pereira in **Évora** and the Escola Secundária Mouzinho da Silveira in
  **Portalegre** (official spelling "Mouzinho"; another school with that name is in the Azores, but
  the paper places both schools in Alentejo). `[web: e.g.
  https://www.cm-evora.pt/wp-content/uploads/2025/09/Agrupamento-de-Escolas-Gabriel-Pereira.pdf;
  https://diariodarepublica.pt/dr/detalhe/aviso/7871-2021-162314542]`. This is my identification,
  not the authors' statement. On the slide, say "due scuole pubbliche dell'Alentejo (probabilmente
  Évora e Portalegre)", or leave the towns out.

### How the data was collected
- In Portugal secondary school lasts 3 years, after 9 years of basic education. Grades use a
  **0-20 scale**, and students are graded in **three periods**. The last grade (G3) is the final
  grade. `[paper p.2, Student Data]`
- The schools' information systems were "very poor, relying mostly on paper sheets". `[paper p.2]`
- There were two sources `[paper p.2, Student Data]`:
  1. **School reports** (on paper): only the three period grades (G1, G2, G3) and the number of
     absences.
  2. **Questionnaires** with closed questions about demographic (e.g. mother's education, family
     income), social/emotional (e.g. alcohol consumption) and school-related (e.g. past failures)
     variables.
- School professionals reviewed the questionnaire, and it was pilot-tested on **15 students**. The
  final version had **37 questions on one A4 sheet**. **788 students** answered it in class.
  **111 answers were discarded** because they lacked identification details, which were needed to
  merge them with the school reports. `[paper p.2]`
- Result: two datasets, **Mathematics (395 records)** and **Portuguese language (649 records)**.
  `[paper p.2]` `[computed: mat, por]`
- **382 students are in both files.** They can be matched by 13 attributes (school, sex, age,
  address, famsize, Pstatus, Medu, Fedu, Mjob, Fjob, reason, nursery, internet). `[student.txt]`
  `[student-merge.R]`. Re-running that merge in pandas gives 382 rows. `[computed]`
- Some questions were dropped in preprocessing because they did not tell students apart. **Few
  students answered the family income question, "probably due to privacy issues".** Almost 100%
  lived with their parents and had a personal computer at home. `[paper p.2]`
  (This is a good point for the lesson: the students themselves refused one question.)
- Participation was voluntary: "students and school professionals who voluntarily participated".
  `[paper p.7, Acknowledgments]`

### Why the authors built it
- Portugal's educational level had improved, but the country was "at Europe's tail end" because of
  high student failure and dropout rates. `[paper p.1, Abstract and Introduction]`
- **In 2006 the early school leaving rate in Portugal was 40% for 18-24 year olds, against an EU
  average of 15%** (Eurostat 2007). `[paper p.1, Introduction]`
- Failure in **Mathematics and Portuguese** is "extremely serious" because these subjects are the
  base for all the others (e.g. physics, history). `[paper p.1]`
- Aims: (i) to predict student achievement, and (ii) to find the key variables behind success or
  failure, so that schools could act early, e.g. with remedial classes for weak students.
  `[paper p.1-2, Introduction]`
- In the conclusions they propose a "student prediction engine" inside a school management system.
  `[paper p.7, Conclusions]`. That is the benign version of the lesson's "unscrupulous school".

**IT**
> - Anno scolastico 2005-2006, due scuole superiori pubbliche del Portogallo (regione Alentejo)
> - Fonti: pagelle (voti e assenze) + **questionario con nome**, 37 domande su un foglio A4, compilato in classe
> - 788 studenti hanno risposto, 111 questionari scartati perché senza nome
> - Perché? Nel 2006 in Portogallo il 40% dei giovani (18-24 anni) lasciava la scuola presto; media UE: 15%
> - Curiosità: quasi nessuno ha risposto alla domanda sul reddito familiare → domanda eliminata

(Do not write "anonimo": the questionnaires had to carry identification, which is why 111 were
discarded.)

---

## 3. The attributes (Table 1 of the paper)

Domains as in `[paper p.3, Table 1]`, with the CSV codes from `[student.txt]`. The last four rows
(absences, G1, G2, G3) came from the school reports; all the others came from the questionnaire.
`[paper p.2]`. The column called `paidclass` in the paper is `paid` in the CSV.

| CSV column | Description (domain) | Group in `configs/feature_groups.yaml` |
|---|---|---|
| school | student's school (binary: GP Gabriel Pereira / MS Mousinho da Silveira) | demographic |
| sex | student's sex (binary: F / M) | demographic |
| age | student's age (numeric: 15 to 22) | demographic |
| address | home address type (binary: U urban / R rural) | family_socioeconomic |
| famsize | family size (binary: LE3 ≤ 3 / GT3 > 3) | family_socioeconomic |
| Pstatus | parents' cohabitation status (binary: T together / A apart) | family_socioeconomic |
| Medu | mother's education (0 none, 1 primary (4th grade), 2 5th-9th grade, 3 secondary, 4 higher) | family_socioeconomic |
| Fedu | father's education (same scale) | family_socioeconomic |
| Mjob | mother's job (teacher, health, services (civil, e.g. administrative or police), at_home, other) | family_socioeconomic |
| Fjob | father's job (same categories) | family_socioeconomic |
| reason | reason to choose this school (home, reputation, course, other) | school |
| guardian | student's guardian (mother, father, other) | family_socioeconomic |
| traveltime | home-to-school travel time (1 < 15 min, 2 15-30 min, 3 30-60 min, 4 > 1 h) | school |
| studytime | weekly study time (1 < 2 h, 2 2-5 h, 3 5-10 h, 4 > 10 h) | bonus (unused) |
| failures | number of past class failures (n if 1 ≤ n < 3, else 4) | school |
| schoolsup | extra educational support from the school (yes/no) | bonus (unused) |
| famsup | family educational support (yes/no) | family_socioeconomic |
| paid | extra paid classes in the course subject (yes/no) | family_socioeconomic |
| activities | extra-curricular activities (yes/no) | lifestyle_health |
| nursery | attended nursery school (yes/no) | family_socioeconomic |
| higher | wants to take higher education (yes/no) | school |
| internet | Internet access at home (yes/no) | family_socioeconomic |
| romantic | in a romantic relationship (yes/no) | lifestyle_health |
| famrel | quality of family relationships (1 very bad to 5 excellent) | bonus (unused) |
| freetime | free time after school (1 very low to 5 very high) | lifestyle_health |
| goout | going out with friends (1 very low to 5 very high) | lifestyle_health |
| Dalc | workday alcohol consumption (1 very low to 5 very high) | lifestyle_health |
| Walc | weekend alcohol consumption (1 very low to 5 very high) | lifestyle_health |
| health | current health status (1 very bad to 5 very good) | lifestyle_health |
| absences | number of school absences (0 to 93) | none (unused) |
| G1 | first period grade (0-20) | prior_grades (unused) |
| G2 | second period grade (0-20) | prior_grades (unused) |
| G3 | final grade (0-20) | **target** |

Notes:
- 33 columns in each CSV (30 inputs + G1, G2, G3). `[computed: mat, por]`
- `failures`: the documented coding says "else 4", but the CSVs contain only the values 0-3
  (maths 312/50/17/16, Portuguese 549/70/16/14 for 0/1/2/3, before dropping G3 == 0).
  `[computed: mat, por]`. The top value is in practice "3 or more".
- `absences`: the documented range is 0-93; the observed maximum is 75 (maths) and 32 (Portuguese).
  `[computed: mat, por]`
- The experiments use neither G1 nor G2. Their correlation with G3 after dropping is maths
  0.89 (G1) and 0.97 (G2), Portuguese 0.87 and 0.93. `[computed: mat, por]`. This agrees with the
  diary (0.97 and 0.89, maths). Their absence is exactly the paper's "setup C" (section 4).

**IT**: on the slide, split the attributes into colour-coded groups (the same as the three
experiments), not one long list:
> - **Scuola e dati anagrafici** (li ha ogni scuola): scuola, sesso, età, bocciature passate, vuole andare all'università, motivo della scelta della scuola, tempo di viaggio
> - **Famiglia**: titolo di studio e lavoro di madre e padre, genitori separati, numero di familiari, città o campagna, internet a casa, lezioni private a pagamento, asilo nido...
> - **Vita privata e salute**: alcol nei giorni feriali e nel weekend, salute, fidanzato/a, uscite con amici, tempo libero, attività extra

---

## 4. What the paper did

### Three tasks `[paper p.2-3]`
1. **Binary classification**: pass if G3 ≥ 10, else fail.
2. **5-level classification** on the Erasmus scale `[paper p.4, Table 2]`: I excellent/very good
   16-20, II good 14-15, III satisfactory 12-13, IV sufficient 10-11, V fail 0-9.
3. **Regression**: predict G3 itself (0-20).

Link to the lesson: **our "eccellente" (G3 ≥ 14) is exactly levels I + II of the paper's Table 2**
(good or excellent). On a 0-10 scale, 14/20 corresponds to 7/10.

### Three input setups `[paper p.5, Results]`
- **A**: all variables except G3.
- **B**: like A, but without G2.
- **C**: like B, but without G1. In other words, no grades at all.
  **Our lesson works in setup C** (without absences and with fewer columns).

### Models `[paper p.4-5]`
- **NV, the naive predictor (baseline)**: in setup A it predicts G2 (or its pass/fail or 5-level
  version); in setup B it predicts G1; in setup C it predicts **the most common class**
  (classification) or the mean (regression). `[paper p.5]`
- **DT** decision tree (R `rpart`); **RF** random forest, T = 500 trees (`randomForest`); **NN**
  multilayer perceptron with one hidden layer, H ∈ {0, 2, 4, 6, 8}, 100 BFGS epochs (`nnet`);
  **SVM** with a Gaussian kernel, γ ∈ {2⁻⁹, 2⁻⁷, 2⁻⁵, 2⁻³, 2⁻¹} (`kernlab`). The NN and SVM
  hyperparameters were chosen by grid search on the training data only. All of it ran in R with
  their RMiner library. `[paper p.4-5]`
- Preprocessing for NN/SVM: nominal variables were one-hot encoded ("1-of-C"), and all attributes
  were standardised to mean 0 and standard deviation 1. `[paper p.5]`
- The paper notes that NN and SVM are "difficult to understand by humans" and are hurt more by
  irrelevant inputs, while DT and RF do their own feature selection. `[paper p.4]`

### Evaluation `[paper p.2-3, p.5]`
- PCC (Percentage of Correct Classifications, i.e. accuracy) for classification; RMSE for
  regression (formulas on p.3).
- **20 runs of 10-fold cross-validation** (200 fits) per configuration, reported as mean ± 95%
  Student-t confidence interval. `[paper p.5]`

### Main results (exact numbers)

Table 3, binary pass/fail, PCC % `[paper p.6, Table 3]` (cropped: `figures/paper/table3_binary_pcc.png`):

| Setup | Mat NV | Mat NN | Mat SVM | Mat DT | Mat RF | Por NV | Por NN | Por SVM | Por DT | Por RF |
|---|---|---|---|---|---|---|---|---|---|---|
| A | **91.9**† ±0.0 | 88.3 ±0.7 | 86.3 ±0.6 | 90.7 ±0.3 | 91.2 ±0.2 | 89.7 ±0.0 | 90.7 ±0.5 | 91.4 ±0.2 | **93.0**† ±0.3 | 92.6 ±0.1 |
| B | **83.8**† ±0.0 | 81.3 ±0.5 | 80.5 ±0.5 | 83.1 ±0.5 | 83.0 ±0.4 | 87.5 ±0.0 | 87.6 ±0.4 | 88.0 ±0.3 | 88.4 ±0.3 | **90.1**† ±0.2 |
| C | 67.1 ±0.0 | 66.3 ±1.0 | **70.6*** ±0.4 | 65.3 ±0.8 | 70.5 ±0.5 | 84.6 ±0.0 | 83.4 ±0.5 | 84.8 ±0.3 | 84.4 ±0.4 | **85.0*** ±0.2 |

† significant against all the other methods; * significant against NV only.

Table 4, 5-level, PCC % `[paper p.6, Table 4]`:

| Setup | Mat NV | Mat NN | Mat SVM | Mat DT | Mat RF | Por NV | Por NN | Por SVM | Por DT | Por RF |
|---|---|---|---|---|---|---|---|---|---|---|
| A | **78.5**† | 60.3 | 59.6 | 76.7 | 72.4 | 72.9 | 65.1 | 64.5 | **76.1** | 73.5 |
| B | **60.5**† | 49.8 | 47.9 | 57.5 | 52.7 | 58.7 | 52.0 | 51.7 | **62.9** | 55.3 |
| C | 32.9 | 30.4 | 31.0 | 31.5 | **33.5** | 31.0 | 33.7 | 34.9 | 32.8 | **36.7**† |

Table 5, regression, RMSE (lower is better) `[paper p.6, Table 5]`:

| Setup | Mat NV | Mat NN | Mat SVM | Mat DT | Mat RF | Por NV | Por NN | Por SVM | Por DT | Por RF |
|---|---|---|---|---|---|---|---|---|---|---|
| A | 2.01 | 2.05 | 2.09 | 1.94 | **1.75**† | **1.32** | 1.36 | 1.35 | 1.46 | **1.32** |
| B | 2.80 | 2.82 | 2.90 | 2.67 | **2.46**† | 1.89 | 1.88 | 1.87 | **1.78*** | 1.79 |
| C | 4.59 | 4.41 | 4.37 | 4.46 | **3.90**† | 3.23 | 2.79 | 2.76 | 2.93 | **2.67**† |

(The ± intervals for Tables 4-5 are on `[paper p.6]`.)

Authors' reading `[paper p.5]`:
- A is the best setup, B is worse, and C (no grades) is the worst.
- For maths classification (both binary and 5-level) and for Portuguese regression in setup A,
  **just copying the last grade (NV) is the best option**: "the non evaluation inputs are of no
  use" there.
- Otherwise RF is best in 8 cases and DT in 4. The tree-based models beat NN and SVM, which the
  authors attribute to many irrelevant inputs.

### Accuracy vs the naive predictor (class imbalance): the key point for the confusion-matrix slide
- In setup C, NV predicts the most common class, so its PCC equals the share of the majority class.
  Maths: 265 of 395 pass = **67.1%**. Portuguese: 549 of 649 pass = **84.6%**.
  `[computed: mat, por]`, which matches the NV column of `[paper p.6, Table 3]`.
- **In Portuguese, setup C, the best model (RF, 85.0%) beats "always say pass" (84.6%) by only
  0.4 points**. In maths the best model (SVM, 70.6%) beats it by 3.5 points. `[paper p.6, Table 3]`
- In the 5-level task the same holds: NV in setup C gets 32.9% in maths (level V, 130/395) and
  31.0% in Portuguese (level IV, 201/649). `[computed]` `[paper p.6, Table 4]`
- The paper does not discuss class imbalance or metrics other than PCC/RMSE explicitly; the point
  above follows from their own numbers.
- Same check for the lesson's target, after dropping: "always say *non eccellente*" is right for
  **72.0%** of maths students (257/357) and **69.4%** of Portuguese students (440/634).
  `[computed: mat, por]`

**IT**
> - Nel paper: un "modello" che dice sempre *promosso* indovina l'84,6% degli studenti di portoghese
> - Il miglior modello vero (Random Forest), senza voti precedenti: 85,0%
> - Da noi: dire sempre *non eccellente* indovina il 72% (matematica). Un modello con 72% di accuratezza non ha imparato niente!

### Confusion matrices in the paper `[paper p.8, Figure 3]`
- DT, Portuguese, setup A. Binary: Pass→Pass 480, Pass→Fail 69, Fail→Pass 12, Fail→Fail 88. The row
  sums (549, 100) equal the true pass/fail counts, so **rows are the true classes**.
  `[paper p.8]` `[computed: por]`
- **Caveat:** the matrices give an accuracy of (480+88)/649 = 87.5% (binary) and
  (44+54+84+111+88)/649 = 58.7% (5-level). Table 3/4 report 93.0% and 76.1% for the same model. Also,
  the 5-level row V sums to 89, while the dataset has 100 level-V students. `[computed]` Use the
  figure only to show what a confusion matrix looks like, not to quote accuracies.
- The same figure has an RF scatter plot of predicted vs observed G3 (maths, setup A). The G3 = 0
  students are predicted between about 1 and 8, which visually supports dropping them.
  `[paper p.8, Figure 3]`

### Most relevant features `[paper p.6-7, Descriptive Knowledge, Table 6]`
- Relative importance from RF (the RF's internal measure, *not* drop-column retraining), top 5 per
  model. These 5 add up to 43-77% of the total, so "a high number of irrelevant inputs". Grades
  account for 23-46%. `[paper p.6]`
- Setup C, which is closest to the lesson:
  - C-Mat-Bin: failures 21.8%, absences 9.4%, schoolsup 7.0%, goout 6.5%, higher 6.4%
  - C-Por-Bin: failures 16.8%, school 13.2%, higher 13.1%, traveltime 5.9%, famrel 5.7%
  - C-Mat-5L: failures 18.3%, schoolsup 9.5%, sex 5.7%, absences 5.6%, Medu 4.5%
  - C-Por-5L: failures 16.8%, higher 9.9%, school 9.3%, schoolsup 6.9%, Walc 6.6%
  - C-Mat-Reg: failures 19.7%, absences 18.9%, schoolsup 8.3%, higher 5.4%, Mjob 4.2%
  - C-Por-Reg: failures 20.7%, higher 11.4%, schoolsup 6.9%, school 6.7%, Medu 5.6%
- **With no grades, past failures is the most important variable in every model.** `[paper p.6]`
- Decision-tree rules quoted by the authors (setups A/B, Portuguese), which show the influence of
  the mother's job, of going out and of absences `[paper p.6]`:
  "if G1 < 10 ∧ G2 = 9 ∧ Mjob ∈ {teacher, other} then pass"; "... ∧ Mjob ∈ {home, health, civil
  services} then fail"; "if 12 ≤ G2 < 14 ∧ goout > 1 then III"; "... goout = 1 then II".
  - **A good discussion example**: in this tree, two students with the same grades get a different
    prediction because of their **mother's job**.
- Authors' conclusion: grades dominate, but absences, reason to choose the school, school support,
  age, parents' job and education, going out and alcohol also matter. They call for "sociological
  studies" to understand *why*. `[paper p.7, Conclusions]`. Correlation is not causation, which is
  worth one sentence on a slide.

---

## 5. Descriptive facts for the slides (computed)

All computed from the CSVs. The maths numbers match `docs/DIARY.md` (395 → 357, 100 excellent at
t = 14; group shares identical).

| | Maths (`student-mat.csv`) | Portuguese (`student-por.csv`) |
|---|---|---|
| Rows in file | 395 | 649 |
| Rows with G3 == 0 (all with absences = 0, so a recording artefact) | 38 | 15 |
| Rows after dropping G3 == 0 | **357** | **634** |
| Excellent (G3 ≥ 14), after dropping | **100 (28.0%)** | **194 (30.6%)** |
| Not excellent | 257 (72.0%) | 440 (69.4%) |
| G3 mean ± std, after dropping | **11.52 ± 3.23** (median 11, range 4-20) | **12.19 ± 2.69** (median 12, range 1-19) |
| G3 mean ± std, full file | 10.42 ± 4.58 | 11.91 ± 3.23 |
| Threshold 14 in standard deviations above the mean | (14 − 11.52)/3.23 ≈ 0.77 | (14 − 12.19)/2.69 ≈ 0.67 |
| Pass (G3 ≥ 10), full file (paper's binary task) | 265 (67.1%) | 549 (84.6%) |
| School GP / MS | 315 (88%) / 42 (12%) | 422 (67%) / 212 (33%) |
| Excellent share GP / MS | 30% / 17% | 35% / 23% |
| Sex F / M | 185 (52%) / 172 (48%) | 376 (59%) / 258 (41%) |
| Excellent share F / M | 25% / 31% | 34% / 25% |
| Address urban / rural | 279 (78%) / 78 (22%) | 447 (71%) / 187 (29%) |
| Excellent share urban / rural | 31% / 17% | 34% / 24% |
| Age range (after dropping) | 15-22 | 15-22 |
| Ages 15/16/17/18/19/20/21/22 | 76/97/90/70/19/3/1/1 | 112/175/177/132/29/6/2/1 |
| Minors (age < 18) | 263 (74%) | 464 (73%) |
| Does not want higher education: excellent | 0 of 14 | 1 of 64 |
| Excellent by grade: 14/15/16/17/18/19/20 | 27/33/16/6/12/5/1 | 63/49/36/29/15/2/0 |

Small groups to keep in mind (after dropping, maths/Portuguese): parents living apart 39/78,
guardian "other" 27/40, school support 50/67, Dalc ≥ 4 18/31, Walc ≥ 4 74/129. `[computed]`

**IT**
> - Matematica: 357 studenti (dopo aver tolto 38 con voto finale 0), 100 "eccellenti" (28%)
> - Voto finale medio 11,5 su 20, deviazione standard 3,2
> - Eccellente = voto ≥ 14, cioè circa 0,8 deviazioni standard sopra la media
> - Età da 15 a 22 anni: 3 studenti su 4 erano minorenni

---

## 6. Figures cropped from the paper

In `slides/figures/paper/`, 250 dpi crops of `literature/student.pdf`, each checked by eye.
**Licence for all of them: copyright of the authors/publisher. Cite them, and prefer
re-typesetting the numbers** (the paper is open access, but the repository shows no CC licence).

| File | Content | Source | Suggested use |
|---|---|---|---|
| `table1_attributes.png` | Table 1, all 33 attributes with domains | p.3 | Backup slide or quick flash; too dense for a main slide, so re-typeset the groups instead |
| `table2_five_levels.png` | Table 2, Erasmus 5-level scale | p.4 | "We could have done 5 classes"; shows 14-15 = "good" |
| `fig1_histograms.png` | Figure 1, histograms of pass/fail, 5 levels and G3 (maths and Portuguese) | p.4 | Shows the G3 = 0 spike and the imbalance; better to redo in matplotlib with Italian labels |
| `table3_binary_pcc.png` | Table 3, binary PCC for all models and setups | p.6 | The naive-predictor point; better re-typeset with only setup C highlighted |
| `table6_rf_importance.png` | Table 6, RF relative importance | p.7 | "Failures is always first" |
| `fig3_confusion_matrices.png` | Figure 3 (top), DT confusion matrices, binary and 5-level | p.8 | What a confusion matrix looks like (see the caveat in section 4) |
| `fig3_full.png` | All of Figure 3, matrices plus RF scatter of predicted vs observed G3 | p.8 | Optional; shows the G3 = 0 points |
| `fig4_decision_trees.png` | Figure 4, four small decision trees (A/B setups) | p.7 | A real tree from the paper; the Mjob rule for the discrimination discussion |

Not cropped: Figure 2, an R/RMiner screenshot (p.5). It is of no use for this audience.

---

## 7. GDPR: "dati generici / dati personali / dati sensibili"

### What the law says (to be checked by the teacher before quoting)
- **Art. 4(1) GDPR, personal data**: any information relating to an identified or *identifiable*
  natural person, including through "one or more factors specific to the physical, physiological,
  genetic, mental, economic, cultural or social identity". In the strict legal sense, **once linked
  to a student, every column of this dataset is personal data.** "Dati generici" is not a GDPR term.
  In the lesson, use it informally for "low-risk data a school normally holds".
- **Art. 4(15), data concerning health**: data on physical or mental health. **Art. 9(1)** lists the
  *special categories* (the old Italian "dati sensibili", now "categorie particolari di dati
  personali"): racial or ethnic origin, political opinions, religious or philosophical beliefs,
  trade-union membership, genetic data, biometric data used to identify someone, **data concerning
  health**, and **data concerning a person's sex life or sexual orientation**. Processing them is
  forbidden unless an art. 9(2) exception applies (e.g. explicit consent).
- **Art. 4(4), profiling**: automated evaluation of personal aspects, explicitly including
  "performance at work, economic situation, health, personal preferences, interests, reliability,
  behaviour". The lesson's admission model is profiling.
- **Art. 5(1)(b)-(c), purpose limitation and data minimisation**: data collected for research cannot
  simply be reused to select students, and only the data *necessary* for the purpose may be used.
  The "unscrupulous school" breaks both principles.
- **Art. 22 + Recital 71**: right not to be subject to a decision based solely on automated
  processing (including profiling) with legal or similarly significant effects. Recital 71 adds that
  such a measure **"should not concern a child"**.
- **Minors**: Recital 38, "children merit specific protection with regard to their personal data".
  Art. 8: for online services the age of digital consent is 16, and member states may lower it to 13.
  **Italy set it at 14** (art. 2-quinquies, D.Lgs. 196/2003 as amended by D.Lgs. 101/2018), which is
  the age of the audience. Art. 12(1): information addressed to a child must be in clear and plain
  language. Art. 6(1)(f): legitimate interests do not override the data subject's rights
  "in particular where the data subject is a child".
- **Recital 26, anonymisation**: the CSVs have no names, yet the 382 students present in both files
  can be matched using 13 ordinary attributes (`student-merge.R`). Combinations of "harmless" data
  (school, sex, age, address, parents' jobs...) act as **quasi-identifiers**. In a small town they
  could identify a person. That makes this a good concrete example.
- **Related, not GDPR**: the EU **AI Act** (Reg. 2024/1689), **Annex III, point 3(a)**, classifies as
  **high-risk** "AI systems intended to be used to determine access or admission" to educational
  institutions, which is exactly the lesson's scenario (https://artificialintelligenceact.eu/annex/3/).
  `sex` is not an art. 9 category, but it is a protected ground against discrimination (EU Charter
  of Fundamental Rights art. 21; Italian Constitution art. 3).
- Historical note: the data was collected in 2005-2006, before the GDPR (2016/2018). The Portuguese
  data protection law of the time applied. The GDPR is used in the lesson as today's yardstick.

### Proposed mapping (by feature group)

| Category for the lesson | Columns | Group(s) | Why |
|---|---|---|---|
| **Dati "generici"** (personal, but ordinary data a school already holds from enrolment or its own records) | school, sex, age, failures, higher, reason, traveltime | demographic + school (= experiment `basic`) | Needed for enrolment, low intrinsic sensitivity. Still personal data (art. 4(1)) and quasi-identifiers; `sex` is a protected ground against discrimination; `traveltime` hints at where you live |
| | G1, G2, G3, absences, studytime, schoolsup | prior_grades, target, (none), bonus | School-record data. Caveat: `schoolsup` could reveal a learning difficulty or disability, and then it would become health data |
| **Dati personali** (private life of the family: ordinary personal data in GDPR terms, but about third parties too and revealing social and economic status) | Medu, Fedu, Mjob, Fjob, famsize, Pstatus, address, internet, famsup, paid, guardian, nursery | family_socioeconomic (added in `basic_family`) | Economic/social identity (art. 4(1) wording); parents' separation (`Pstatus`), guardian "other" (e.g. foster care), money for private lessons (`paid`). Using these to admit students means discriminating by family background |
| | famrel | bonus (unused) | Quality of family relationships: very private, self-reported |
| **Dati sensibili** (special categories, art. 9) | **health**, **Dalc**, **Walc** | lifestyle_health (added in `basic_family_lifestyle`) | Data concerning health (art. 4(15)): health status, and alcohol consumption by minors |
| | romantic | lifestyle_health | Not literally "sex life" under art. 9, but intimate private life: treat as borderline and say so |
| | goout, freetime, activities | lifestyle_health | Not art. 9, but behavioural data typical of profiling (art. 4(4)); exactly what phones and apps can infer |

The three lesson experiments therefore climb the ladder: `basic` = only "generic" data;
`basic_family` = + personal and family data; `basic_family_lifestyle` = + art. 9 special-category
data (health, alcohol) and behavioural data.

**IT**
> - **Dati generici**: quelli che la scuola ha già all'iscrizione (scuola, età, sesso, bocciature, tempo di viaggio)
> - **Dati personali**: la vita della famiglia (studi e lavoro dei genitori, genitori separati, lezioni private a pagamento)
> - **Dati sensibili** (GDPR art. 9, "categorie particolari"): **salute**, consumo di **alcol**; e la vita privata (fidanzato/a, uscite)
> - Per la legge, *tutti* questi sono dati personali se si riferiscono a una persona riconoscibile
> - Minorenni: il GDPR dice che meritano una "protezione specifica" (considerando 38); in Italia il consenso digitale si dà da soli a 14 anni
> - AI Act europeo: un'IA che decide chi viene ammesso a scuola è "ad alto rischio"

---

## 8. Open points
- The towns (Évora, Portalegre) are my identification, not the paper's. Keep the hedge or drop them.
- Legal citations (GDPR articles, D.Lgs. 101/2018, AI Act Annex III) were checked against memory and
  one AI Act page. The teacher should check them against the official text (EUR-Lex) before quoting.
- Figure 3 of the paper does not match Tables 3-4 numerically (section 4). Do not quote accuracies
  from it.
