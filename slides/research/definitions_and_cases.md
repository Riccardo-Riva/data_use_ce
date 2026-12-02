# Definizioni, casi di cronaca, norme e ordini di grandezza

Research notes for the introduction (section 1) and the conclusions (section 3) of
`slides/lecture_structure.md`. Each item has:

- **EN notes**: what the source says and how far it was checked.
- **Slide (IT)**: wording ready for a slide. Quotes from English sources come with an Italian
  translation marked *(traduzione nostra)*. Italian official texts are quoted as published.
- **Source**: URL, accessed **2026-11-28**.

How each item was checked:
- **[V-primary]**: wording checked word for word against the primary text (the paper, the
  Official Journal, the court ruling or the official site).
- **[V-press]**: facts checked against reputable press or official summaries, without the
  full primary text.

---

## A. Definizioni di Machine Learning e Intelligenza Artificiale

### A1. Arthur Samuel (1959): the famous quote is NOT in his paper

**EN notes [V-primary].** Paper: A. L. Samuel, "Some Studies in Machine Learning Using the
Game of Checkers", *IBM Journal of Research and Development* 3(3), July 1959. I extracted the
full text from a scanned copy (20 pages). The often-quoted definition, *"Field of study that
gives computers the ability to learn without being explicitly programmed"*, **does not appear
in the paper**. The word "explicitly" never occurs in it. The phrase is a later paraphrase. Its
origin is unclear and I found no reliable first source, so it should not be shown in quotation
marks as Samuel's words. Two sentences really are in the paper and carry the same idea:

1. Introduction (p. 535 of the reprint, p. 211 of the journal):
   > "Programming computers to learn from experience should eventually eliminate the need for
   > much of this detailed programming effort."
2. Abstract:
   > "Enough work has been done to verify the fact that a computer can be programmed so that it
   > will learn to play a better game of checkers than can be played by the person who wrote
   > the program."

The paper is also one of the first to use the term "machine learning" in its title.

**Slide (IT):**
> «Programmare i computer perché imparino dall'esperienza dovrebbe, alla fine, eliminare la
> necessità di gran parte di questo lavoro di programmazione dettagliata.»
> — Arthur L. Samuel, 1959 *(traduzione nostra)*
>
> «[…] un computer può essere programmato in modo da imparare a giocare a dama meglio della
> persona che ha scritto il programma.» — A. L. Samuel, 1959 *(traduzione nostra)*

Optional speaker note: "La frase famosa 'imparare senza essere programmati esplicitamente' è
una parafrasi successiva: nell'articolo originale non c'è."

**Sources:**
- https://people.csail.mit.edu/brooks/idocs/Samuel.pdf (scan of the reprint; checked)
- https://www.cs.virginia.edu/evans/greatworks/samuel.pdf (another copy)

### A2. Tom Mitchell (1997): the E/T/P definition

**EN notes [V-primary].** T. M. Mitchell, *Machine Learning*, McGraw-Hill, 1997, Chapter 1,
section 1.1 "Well-posed learning problems". The author hosts the full PDF. Exact wording:
> "Definition: A computer program is said to learn from experience E with respect to some class
> of tasks T and performance measure P, if its performance at tasks in T, as measured by P,
> improves with experience E."

The sentence just before it: "we will define learning broadly, to include any computer program
that improves its performance at some task through experience." On the book's web page
Mitchell gives a short version: "Machine Learning is the study of computer algorithms that
improve automatically through experience."

**The open textbook in `literature/book1.pdf` cites the same definition:** K. P. Murphy,
*Probabilistic Machine Learning: An Introduction*, MIT Press 2022, §1.1 "What is machine
learning?", p. 1 (PDF page 31). Murphy calls it "A popular definition of machine learning or
ML, due to Tom Mitchell". On the next page he adds: "The experience E is given in the form of a
set of N input-output pairs … known as the training set." This sentence links the definition to
our dataset.

**Slide (IT):**
> «Si dice che un programma impara dall'esperienza **E** rispetto a una classe di compiti **T**
> e a una misura di prestazione **P**, se la sua prestazione nei compiti di T, misurata da P,
> migliora con l'esperienza E.» — Tom M. Mitchell, *Machine Learning*, 1997 *(traduzione nostra)*

Applied to our lesson (proposed slide):
- **T (compito)**: prevedere se uno studente sarà "eccellente" (voto finale G3 ≥ 14).
- **E (esperienza)**: i dati di studenti portoghesi di cui conosciamo già il voto finale
  (il *training set*).
- **P (prestazione)**: la percentuale di previsioni corrette sul validation set, ma anche
  precision e recall (confusion matrix).

**Sources:**
- http://www.cs.cmu.edu/~tom/files/MachineLearningTomMitchell.pdf (full book, Chapter 1, §1.1; checked)
- https://www.cs.cmu.edu/~tom/mlbook.html (short definition)
- `literature/book1.pdf`, Murphy 2022, §1.1 (open-access book: https://probml.github.io/pml-book/book1.html)

### A3. John McCarthy: the 1955 Dartmouth proposal and his later definition

**EN notes [V-primary].** "A Proposal for the Dartmouth Summer Research Project on Artificial
Intelligence", J. McCarthy, M. L. Minsky, N. Rochester, C. E. Shannon, dated **August 31,
1955**. It is the first document to use the phrase "artificial intelligence". Exact text, p. 2:
> "We propose that a 2 month, 10 man study of artificial intelligence be carried out during the
> summer of 1956 at Dartmouth College in Hanover, New Hampshire. The study is to proceed on the
> basis of the conjecture that every aspect of learning or any other feature of intelligence
> can in principle be so precisely described that a machine can be made to simulate it."

A later page of the same document:
> "For the present purpose the artificial intelligence problem is taken to be that of making a
> machine behave in ways that would be called intelligent if a human were so behaving."

McCarthy's own FAQ "What is Artificial Intelligence?" (Stanford, revised 2007-11-12):
> "It is the science and engineering of making intelligent machines, especially intelligent
> computer programs."

**Slide (IT):**
> «Lo studio procederà sulla base della congettura che ogni aspetto dell'apprendimento, o
> qualsiasi altra caratteristica dell'intelligenza, possa in linea di principio essere descritto
> così precisamente da poter costruire una macchina che lo simuli.»
> — McCarthy, Minsky, Rochester, Shannon, proposta di Dartmouth, 31 agosto 1955 *(traduzione nostra)*
>
> «[L'IA] è la scienza e l'ingegneria del costruire macchine intelligenti, in particolare
> programmi per computer intelligenti.» — John McCarthy, 2007 *(traduzione nostra)*

**Sources:**
- http://jmc.stanford.edu/articles/dartmouth/dartmouth.pdf (checked; the server certificate is misconfigured, the file downloads anyway)
- https://www-formal.stanford.edu/jmc/whatisai/node1.html

### A4. EU AI Act, Regulation (EU) 2024/1689, art. 3(1): definition of "AI system"

**EN notes [V-primary].** Regulation (EU) 2024/1689 of 13 June 2024, OJ L series 12.7.2024. It
entered into force 20 days after publication. I checked the English and Italian texts in the
Publications Office's official XHTML (CELEX 32024R1689). EUR-Lex blocks automated access, but
it serves the same text.

English, art. 3(1):
> "'AI system' means a machine-based system that is designed to operate with varying levels of
> autonomy and that may exhibit adaptiveness after deployment, and that, for explicit or
> implicit objectives, infers, from the input it receives, how to generate outputs such as
> predictions, content, recommendations, or decisions that can influence physical or virtual
> environments;"

**Official Italian text, art. 3, punto 1):**
> «"sistema di IA": un sistema automatizzato progettato per funzionare con livelli di autonomia
> variabili e che può presentare adattabilità dopo la diffusione e che, per obiettivi espliciti
> o impliciti, deduce dall'input che riceve come generare output quali previsioni, contenuti,
> raccomandazioni o decisioni che possono influenzare ambienti fisici o virtuali;»

Recital 12 links the definition to machine learning and data. Official Italian text:
> «Le tecniche che consentono l'inferenza nella costruzione di un sistema di IA comprendono
> approcci di apprendimento automatico che imparano dai dati come conseguire determinati
> obiettivi e approcci basati sulla logica e sulla conoscenza che traggono inferenze dalla
> conoscenza codificata o dalla rappresentazione simbolica del compito da risolvere.»

(EN: "machine learning approaches that learn from data how to achieve certain objectives, and
logic- and knowledge-based approaches that infer from encoded knowledge…")

**Slide (IT):** use the official Italian text of art. 3(1) above. Suggested short version for
the slide: «un sistema automatizzato […] che, per obiettivi espliciti o impliciti, **deduce
dall'input che riceve come generare output quali previsioni**, contenuti, raccomandazioni o
decisioni […]» (Reg. UE 2024/1689, art. 3). Recital 12 can go next to it: «approcci di
apprendimento automatico che **imparano dai dati** come conseguire determinati obiettivi».

**Sources:**
- https://eur-lex.europa.eu/eli/reg/2024/1689/oj (official page; EN `/oj/eng`, IT `/oj/ita`)
- http://publications.europa.eu/resource/celex/32024R1689 (same text, machine-readable; used for checking)

### A5. OECD definition of an AI system (revised November 2023)

**EN notes [V-primary for the wording, V-press for the date].** OECD member countries approved
the revised definition in November 2023 (OECD.AI blog post, 29 Nov 2023). It was included in
the Recommendation of the Council on AI, whose principles were updated in May 2024. The AI Act
definition follows it closely. Text on OECD.AI:
> "An AI system is a machine-based system that, for explicit or implicit objectives, infers,
> from the input it receives, how to generate outputs such as predictions, content,
> recommendations, or decisions that can influence physical or virtual environments. Different
> AI systems vary in their levels of autonomy and adaptiveness after deployment."

**Slide (IT):**
> «Un sistema di IA è un sistema basato su macchine che, per obiettivi espliciti o impliciti,
> deduce dall'input che riceve come generare output come previsioni, contenuti, raccomandazioni
> o decisioni che possono influenzare ambienti fisici o virtuali. I diversi sistemi di IA
> variano per livello di autonomia e di adattabilità dopo la messa in funzione.»
> — OCSE, 2023 *(traduzione nostra)*

Teaching point: the EU and OECD definitions are almost the same. The key verb is *infers /
deduce*: from the input (data) the system works out the output.

**Sources:**
- https://oecd.ai/en/ai-principles (definition text)
- https://oecd.ai/en/wonk/ai-system-definition-update (29 Nov 2023, explains the revision)
- https://www.oecd.org/en/publications/explanatory-memorandum-on-the-updated-oecd-definition-of-an-ai-system_623da898-en.html (explanatory memorandum, March 2024; returned HTTP 403 to automated access)

### A6. Italian AI law, Legge 23 settembre 2025, n. 132 (optional)

**EN notes [V-primary, Gazzetta Ufficiale n. 223 of 25 Sept 2025; in force since 10 Oct 2025].**
The law does not write its own definition of AI. Art. 2 points to the AI Act. It does define
"dato" (data), which fits a lesson on data use. Art. 4(4) covers minors under 14, the age of
our audience.

Art. 2, comma 1:
> «a) sistema di intelligenza artificiale: il sistema definito dall'articolo 3, punto 1), del
> regolamento (UE) 2024/1689; b) dato: qualsiasi rappresentazione digitale di atti, fatti o
> informazioni e qualsiasi raccolta di tali atti, fatti o informazioni, anche sotto forma di
> registrazione sonora, visiva o audiovisiva;»

Art. 3, comma 1 (principles):
> «[…] nel rispetto dei diritti fondamentali e delle libertà previste dalla Costituzione, del
> diritto dell'Unione europea e dei princìpi di trasparenza, proporzionalità, sicurezza,
> protezione dei dati personali, riservatezza, accuratezza, non discriminazione, parità dei
> sessi e sostenibilità.»

Art. 3, comma 2:
> «Lo sviluppo di sistemi e di modelli di intelligenza artificiale per finalità generali avviene
> su dati e tramite processi di cui devono essere garantite e vigilate la correttezza,
> l'attendibilità, la sicurezza, la qualità, l'appropriatezza e la trasparenza […]»

Art. 4, comma 4 (minors):
> «L'accesso alle tecnologie di intelligenza artificiale da parte dei minori di anni quattordici
> nonché il conseguente trattamento dei dati personali richiedono il consenso di chi esercita la
> responsabilità genitoriale […]. Il minore di anni diciotto, che abbia compiuto quattordici
> anni, può esprimere il proprio consenso per il trattamento dei dati personali connessi
> all'utilizzo di sistemi di intelligenza artificiale, purché le informazioni e le comunicazioni
> di cui al comma 3 siano facilmente accessibili e comprensibili.»

**Slide (IT), for the conclusions:** «Dai 14 anni potete dare voi il consenso al trattamento
dei vostri dati da parte di sistemi di IA (L. 132/2025, art. 4).» This makes the question
"a chi do i miei dati?" personal for the students.

**Sources:**
- https://www.normattiva.it/eli/stato/LEGGE/2025/09/23/132/ORIGINAL (Normattiva, official)
- https://www.biodiritto.org/ocmultibinary/download/4880/56912/5/1e9995d0d7fd040a7aede7c7e24413c3/file/20250925_223.pdf (copy of the Gazzetta Ufficiale issue, checked)

---

## B. Casi di cronaca: algoritmi che decidono sulle persone

### B1. UK 2020: the A-level grading algorithm (Ofqual), the closest case to our scenario

**EN notes [V-primary for the Ofqual figures, V-press for the political events].**
- **What happened:** COVID-19 cancelled the summer 2020 exams. In England, Ofqual standardised
  the teachers' "centre assessment grades" (CAGs) with a statistical model. The model used
  "the centre's historical performance and the prior attainment of current students in those
  subjects". Cohorts with fewer than 5 candidates kept the teachers' grade, and those with 5 to
  15 got a blend. Small classes are more common in private schools, so the press reported that those
  schools were favoured (The Register).
- **Numbers (Ofqual evaluation):** "For most A level entries, the calculated grade was the same
  as the CAG (59%)" and "in the vast majority of these discrepant cases the calculated grade was
  lower than the CAG (39%)". In the press this became "almost 40% downgraded".
- **Timeline:** results day 13 Aug 2020. On **17 Aug 2020** Ofqual reversed the decision.
  Statement of its chair Roger Taylor: "we have decided that the best way to do this is to award
  grades on the basis of what teachers submitted"; "For all of that, we are extremely sorry."
- **26 Aug 2020:** PM Boris Johnson told pupils at a Leicestershire school that their grades
  "were almost derailed by a mutant algorithm" (reported by PublicTechnology, 27 Aug 2020).

**Slide (IT):**
> **Regno Unito, agosto 2020.** Esami annullati per il COVID. Un algoritmo assegna i voti di
> maturità usando anche i **risultati passati della scuola**. Per il 39% dei voti il risultato
> è **più basso** di quello proposto dagli insegnanti, e penalizza gli studenti bravi delle
> scuole "meno brillanti". Dopo le proteste, il 17 agosto il governo torna ai voti degli
> insegnanti. Il primo ministro parla di un «algoritmo mutante».

Link to the lesson: the 2020 model judged a student partly by *where* they studied, not only
by *what* they did. That is the same mechanism as our "unscrupulous school" using
`school`/`address` features.

**Sources:**
- https://www.gov.uk/government/publications/evaluation-of-centre-assessment-grades-and-grading-gaps-in-summer-2020/grading-gaps-in-summer-2020-who-was-affected-by-differences-between-centre-assessment-grades-and-calculated-grades
- https://www.gov.uk/government/news/statement-from-roger-taylor-chair-ofqual (17 Aug 2020)
- https://www.theregister.com/2020/08/17/uk_exam_results/
- https://www.publictechnology.net/2020/08/27/business-and-industry/johnson-blames-mutant-algorithm-exams-debacle/

### B2. Italy 2016: the "Buona Scuola" algorithm for teacher hiring and mobility, and the rulings

**EN notes [V-primary, full texts of the rulings read].**
- **Facts (CdS 2270/2019, §2):** under the extraordinary hiring plan of L. 107/2015 ("Buona
  Scuola"), the Ministry assigned teachers to posts through an algorithm. The teachers who
  appealed had been sent to subjects and school levels they had never taught and to "province
  lontane, rispetto a quella di provenienza". Colleagues lower in the ranking, hired in a later
  phase, got posts in their home province. All of this happened "per effetto di un meccanismo
  (cd. algoritmo) di cui non si conoscerebbero le concrete modalità di funzionamento".
- **TAR Lazio, sez. III-bis** (e.g. n. 9224/2018 and 9230/2018 of 10 Sept 2018; n. 10964/2019):
  the TAR rejected the decision handed entirely to the machine. Software procedures "non
  possano mai soppiantare, sostituendola davvero appieno, l'attività cognitiva, acquisitiva e di
  giudizio che solo un'istruttoria affidata ad un funzionario persona fisica è in grado di
  svolgere" (quoted in Agenda Digitale; [V-press]).
- **Consiglio di Stato, sez. VI, sentenza 8 aprile 2019, n. 2270** [V-primary]: the court
  allowed the teachers' appeal. Algorithms are admissible in public administration, but:
  > «la regola tecnica che governa ciascun algoritmo resta pur sempre una regola amministrativa
  > generale, costruita dall'uomo e non dalla macchina» (§8.2)
  >
  > «il meccanismo attraverso il quale si concretizza la decisione robotizzata (ovvero
  > l'algoritmo) deve essere "conoscibile" […] Tale conoscibilità dell'algoritmo deve essere
  > garantita in tutti gli aspetti: dai suoi autori al procedimento usato per la sua
  > elaborazione, al meccanismo di decisione, comprensivo delle priorità assegnate nella
  > procedura valutativa e decisionale e dei dati selezionati come rilevanti.» (§8.3)
- **Consiglio di Stato, sez. VI, sentenza 13 dicembre 2019, n. 8472** [V-primary]: the court
  rejected the Ministry's appeal against TAR Lazio n. 9230/2018. It set out three principles:
  1. **conoscibilità**: «la piena conoscibilità a monte del modulo utilizzato e dei criteri
     applicati» (§13), together with «l'imputabilità della decisione all'organo titolare del
     potere»;
  2. **non esclusività della decisione algoritmica** (§15.2): «deve comunque esistere nel
     processo decisionale un contributo umano capace di controllare, validare ovvero smentire la
     decisione automatica» ("human in the loop");
  3. **non discriminazione algoritmica** (§15.3), drawn from GDPR recital 71.
  It also says that a software vendor's trade secrecy cannot override this transparency.

**Slide (IT):**
> **Italia, 2016–2019.** Un algoritmo del Ministero assegna migliaia di docenti alle sedi.
> Molti finiscono in province lontanissime, scavalcati da colleghi con punteggio più basso, e
> nessuno sa spiegare come funziona l'algoritmo. Il Consiglio di Stato (sent. 2270 e 8472 del
> 2019) stabilisce che l'algoritmo deve essere:
> 1. **conoscibile** (si deve poter sapere chi l'ha fatto, come decide, con quali dati);
> 2. **non l'unico a decidere** (serve un essere umano che possa smentirlo);
> 3. **non discriminatorio**.

**Sources:**
- https://web.unica.it/unica/protected/535726/0/def/ref/MAT397497/ (full text of CdS 2270/2019, PDF; checked)
- https://images.go.wolterskluwer.com/Web/WoltersKluwer/%7Baee89464-6ad9-479d-ac0b-ce43a7f69612%7D_consiglio-di-stato-sentenza-8472-2019.pdf (full text of CdS 8472/2019; checked)
- https://www.agendadigitale.eu/cultura-digitale/atti-amministrativi-automatizzati-ecco-perche-il-tar-lazio-dice-no-agli-algoritmi/ (TAR Lazio 10964/2019 quote)
- Official database for the rulings: https://www.giustizia-amministrativa.it (search by number)

### B3. Amazon's recruiting tool (Reuters, 10 Oct 2018)

**EN notes [V-press: the Reuters story republished by Euronews; reuters.com blocks automated access].**
From 2014 Amazon built a tool that rated applicants "from one to five stars". The models
learned from "patterns in resumes submitted to the company over a 10-year period", most of them
from men. The tool "penalized resumes that included the word 'women's', as in 'women's chess
club captain'" and "downgraded graduates of two all-women's colleges". Amazon disbanded the team
"by the start of last year" (2017). It said recruiters never relied on the rankings alone.

**Slide (IT):**
> **Amazon, 2014–2017.** Un modello per selezionare i curriculum, allenato su 10 anni di
> assunzioni passate (soprattutto uomini), impara a **penalizzare** i curriculum con la parola
> «women's» (es. «capitana del club femminile di scacchi»). Amazon lo abbandona.
> **Morale:** se i dati del passato sono ingiusti, il modello impara l'ingiustizia.

**Sources:**
- https://www.reuters.com/article/us-amazon-com-jobs-automation-insight-idUSKCN1MK08G (original)
- https://www.euronews.com/business/2018/10/10/amazon-scraps-secret-ai-recruiting-tool-that-showed-bias-against-women (republished Reuters text; checked)

### B4. COMPAS and ProPublica "Machine Bias" (23 May 2016)

**EN notes [V-primary: the ProPublica article].** J. Angwin, J. Larson, S. Mattu, L. Kirchner.
They analysed "risk scores" for more than 7,000 people arrested in Broward County, Florida, in
2013–2014. Only 20% of the people predicted to commit violent crimes went on to do so. Black
defendants who did not reoffend were labelled higher risk 44.9% of the time, against 23.5% for
white defendants: "almost twice as likely". White defendants who did reoffend were labelled
low risk 47.7% of the time, against 28.0% for Black defendants. Overall accuracy was about 61%.
The vendor (Northpointe) replied that its scores were equally *calibrated* for both groups.
Later theory showed that the two fairness criteria cannot in general hold at the same time:
Kleinberg, Mullainathan & Raghavan (2016): "except in highly constrained special cases, there
is no method that can satisfy these three conditions simultaneously". This case is useful for
the "how to measure discrimination" part of the lesson: compare error rates per group, not
only overall accuracy.

**Slide (IT):**
> **USA, 2016.** Il software COMPAS stima il "rischio di recidiva" degli imputati. Un'inchiesta
> giornalistica (ProPublica) su 7000 persone trova che, tra chi **non** ha commesso nuovi
> reati, gli afroamericani erano stati classificati "ad alto rischio" quasi il **doppio** delle
> volte (45% contro 23%). La percentuale complessiva di previsioni corrette (circa 61%) nasconde
> errori distribuiti in modo diverso tra i gruppi: è il motivo per cui guardiamo la
> **confusion matrix per gruppo**.

**Sources:**
- https://www.propublica.org/article/machine-bias-risk-assessments-in-criminal-sentencing (checked)
- https://arxiv.org/abs/1609.05807 (Kleinberg et al., "Inherent Trade-Offs in the Fair Determination of Risk Scores")

### B5. Netherlands: the childcare benefits scandal (toeslagenaffaire)

**EN notes [V-press: NOS, Amnesty International, CNBC].** For years the Dutch Tax
Administration wrongly accused tens of thousands of parents of fraud over childcare benefits
(estimates range from about 26,000 to 30,000 families) and demanded the money back. A risk
classification algorithm used whether the applicant had Dutch nationality as a risk factor
(Amnesty, "Xenophobic Machines", Oct 2021). After a parliamentary inquiry, the third Rutte
cabinet **resigned on 15 January 2021**. On **7 December 2021** the Dutch Data Protection
Authority fined the Tax Administration **€2.75 million**. It found that the dual nationality of
applicants had been processed in an "onrechtmatige, discriminerende en daarmee onbehoorlijke
wijze" (unlawful, discriminatory and therefore improper way).

**Slide (IT):**
> **Paesi Bassi, 2013–2021.** Un sistema per scovare le frodi sui sussidi per l'asilo nido usa
> anche la **nazionalità** come fattore di rischio. Decine di migliaia di famiglie vengono
> accusate ingiustamente e costrette a restituire migliaia di euro. Nel gennaio 2021 **il
> governo si dimette**. Il Garante olandese multa il fisco per trattamento **discriminatorio**.

**Sources:**
- https://www.cnbc.com/2021/01/15/dutch-government-resigns-after-childcare-benefits-scandal-.html
- https://www.amnesty.org/en/latest/news/2021/10/xenophobic-machines-dutch-child-benefit-scandal/
- https://www.amnesty.org/en/documents/eur35/4686/2021/en/ (full report)
- https://nos.nl/artikel/2408587-boete-voor-belastingdienst-van-2-7-miljoen-voor-discriminatie-toeslagenouders (7 Dec 2021; checked)

### B6. Deliveroo's "Frank": Tribunale di Bologna, ordinanza 31 dicembre 2020

**EN notes [V-press: Open, AGI, legal commentaries; I did not read the full ordinanza].**
Tribunale di Bologna, labour section, ordinanza of 31 Dec 2020 (case number given by commentators as R.G. 2949/2019), on an appeal by
the CGIL unions (Filcams, Nidil, Filt). Deliveroo's ranking system "Frank" set riders' priority
for booking work sessions from a reputational score based on reliability and participation. It
counted a missed or late-cancelled session the same way whatever the reason, so riders who
were ill or on strike lost priority. The court found the system **discriminatory** (indirect
discrimination) and ordered Deliveroo to pay damages. Commentators call it the first European
ruling on algorithmic discrimination at work. Deliveroo said the system had not been used
since Nov 2020.

**Slide (IT):**
> **Bologna, 31 dicembre 2020.** Il tribunale giudica **discriminatorio** "Frank", l'algoritmo
> con cui Deliveroo dava ai rider la priorità nella scelta dei turni: chi non si presentava
> perdeva punti, anche se era malato o in sciopero. Un algoritmo "neutro" che non distingue i
> motivi può discriminare.

**Sources:**
- https://www.open.online/2021/01/02/deliveroo-algoritmo-frank-era-discriminatorio-la-sentenza-del-tribunale-di-bologna (checked)
- https://www.agi.it/economia/news/2021-01-02/rider-cgil-algoritmo-discrimina-chi-si-ammala-sentenza-epocale-10882742/
- https://teseo.unitn.it/biolaw/en/article/view/2248 (academic commentary)

### B7. The Italian Garante blocks ChatGPT (30 March 2023)

**EN notes [V-primary: Garante press release and decision].** Provvedimento n. 112 of 30 March
2023 (press release of 31 March 2023): an immediate temporary limitation on processing the data
of Italian users by OpenAI. The grounds were "mancanza di una informativa agli utenti", no
legal basis for the mass collection of personal data used "per addestrare gli algoritmi",
inaccurate outputs, and no age verification even though the terms set a minimum age of 13. The
block was lifted at the end of April 2023 after OpenAI made changes. On 20 Dec 2024 the Garante
fined OpenAI **€15 million** (provv. n. 755 of 2 Nov 2024). **Update:** on 18 March 2026 the
Tribunale di Roma (sent. n. 4785/2026) **annulled** the fine. The ground was competence, not the
merits: since 15 Feb 2024 OpenAI had its EU main establishment in Ireland, so the Irish
authority was competent under the GDPR one-stop-shop rule. The court did not examine the
alleged violations [V-press: diritto.it, 3 Jun 2026].

**Slide (IT):**
> **Italia, 30 marzo 2023.** Il Garante della privacy blocca temporaneamente ChatGPT: non era
> chiaro **con quali dati personali** fosse stato addestrato, né su quale base legale, e non
> c'era verifica dell'età dei minori. È stata la prima autorità al mondo a farlo.

(The claim "prima autorità al mondo" appears widely in the press. If you prefer to be strictly
safe, say "tra le prime in Occidente".)

**Sources:**
- https://garanteprivacy.it/garante/doc.jsp?ID=9870832 (provvedimento 30 Mar 2023)
- https://garanteprivacy.it/garante/doc.jsp?ID=9870847 (comunicato stampa 31 Mar 2023; checked)
- https://www.agi.it/economia/news/2024-12-20/multa-garante-privacy-chatgpt-openai-29244652/ (fine of Dec 2024)
- https://www.diritto.it/open-ai-annullata-la-sanzione-del-garante-privacy/ (annulment, 2026)

### B8. Clearview AI: fines across Europe

**EN notes [V-press: EDPB national news, NOS, IAPP].** Clearview AI scraped billions of facial
images from the web to build a face recognition search engine. Fines:
- **Italy, Garante:** €20 million, announced 9 March 2022 (decision 10 Feb 2022). The Garante
  also banned processing of data of people in Italy and ordered its deletion.
- **France, CNIL:** €20 million, Oct 2022.
- **Netherlands, AP:** €30.5 million, announced 3 Sept 2024.

**Slide (IT):**
> **Clearview AI** ha raccolto miliardi di foto di volti da internet, senza chiedere a nessuno,
> per un motore di riconoscimento facciale. Multe: Italia 20 milioni € (2022), Francia 20
> milioni € (2022), Paesi Bassi 30,5 milioni € (2024). Le **vostre foto pubbliche** sono dati.

**Sources:**
- https://www.edpb.europa.eu/news/national-news/2022/facial-recognition-italian-sa-fines-clearview-ai-eur-20-million_en
- https://garanteprivacy.it/garante/doc.jsp?ID=9751323
- https://edpb.europa.eu/news/national-news/2022/french-sa-fines-clearview-ai-eur-20-million_nl
- https://nos.nl/l/2535633 (NL fine, 3 Sept 2024)

### B9. AI in schools, admissions and exam proctoring (recent cases)

**(a) Bocconi University, online proctoring: Garante, 16 Sept 2021 [V-primary].** Ordinanza
ingiunzione n. 317 of 16 Sept 2021. The Garante fined Bocconi €200,000, later reduced to
€150,000 by the Tribunale di Milano (sent. 8174/2022 and 8872/2026), for using the Respondus
proctoring software during online exams. The software processed students' biometric facial data
"in assenza di idonea base giuridica". Consent was not valid because of the imbalance between
student and university. The automatic flags on students' behaviour amounted to «una
"profilazione" degli studenti».
- https://garanteprivacy.it/garante/doc.jsp?ID=9703988

**(b) Australian Catholic University: AI detector false accusations (ABC News, 9 Oct 2025)
[V-press, ABC article read].** About 6,000 alleged academic misconduct cases at ACU in 2024,
"about 90 per cent" related to AI use according to internal documents. The university disputes
the figures as "substantially overstated". Many cases rested on Turnitin's AI indicator, although
Turnitin warns it "should not be used as the sole basis for adverse actions against a student".
ACU dropped the tool in March 2025.
- https://www.abc.net.au/news/2025-10-09/artificial-intelligence-cheating-australian-catholic-university/105863524
- https://www.abc.net.au/news/2025-10-20/universities-using-ai-to-detect-students-cheating/105905804

**(c) Sweden, facial recognition for attendance: first Swedish GDPR fine, 21 Aug 2019
[V-primary, IMY].** SEK 200,000 (about €20,000) against a municipality whose school trialled
facial recognition to record attendance. Consent was not valid because of the "clear imbalance"
between student and school.
- https://www.imy.se/en/about-us/arkiv/nyhetsarkiv/facial-recognition-in-school-renders-swedens-first-gdpr-fine/

**(d) Italy, Ministry of Education guidelines on AI in schools (DM n. 166 of 9 Aug 2025)
[V-primary, PDF read].** Not a scandal, but useful context for the conclusions. The guidelines
repeat the AI Act's classification of admission and assessment systems as high-risk, and warn
about bias: «i cosiddetti bias, che si verificano quando l'IA integra nei propri algoritmi
atteggiamenti discriminatori nei confronti di uno o più gruppi di persone, in particolare legati
al sesso, alla razza, alla religione, alle opinioni politiche o particolari condizioni personali
e sociali». The last words echo art. 3 of the Constitution.
- https://www.mim.gov.it/documents/20182/0/MIM_Linee+guida+IA+nella+Scuola_09_08_2025-signed.pdf/b70fdc45-4b75-1f7e-73bf-eab12989b928?t=1756468797694
- https://unica.istruzione.gov.it/portale/en/linee-guida-ia

**Slide (IT), summary of B9:**
> **E a scuola?** Bocconi 2021: multa per il software che sorvegliava i volti degli studenti
> durante gli esami online. Australia 2025: migliaia di studenti accusati di aver copiato
> con l'IA da un "rilevatore di IA" poco affidabile. Svezia 2019: multa a una scuola che
> registrava le presenze con il riconoscimento facciale.

---

## C. Norme rilevanti per lo scenario della "scuola senza scrupoli"

All Italian texts below are the official versions (checked).

### C1. GDPR, Regulation (EU) 2016/679, art. 22: automated decisions

**Official Italian text, art. 22(1):**
> «L'interessato ha il diritto di non essere sottoposto a una decisione basata unicamente sul
> trattamento automatizzato, compresa la profilazione, che produca effetti giuridici che lo
> riguardano o che incida in modo analogo significativamente sulla sua persona.»

Art. 22(3): even when the exceptions apply, the person keeps «almeno il diritto di ottenere
l'intervento umano da parte del titolare del trattamento, di esprimere la propria opinione e di
contestare la decisione.» Art. 22(4): such decisions «non si basano sulle categorie particolari
di dati personali di cui all'articolo 9, paragrafo 1», unless narrow exceptions apply.

Art. 4, punto 4), definition of «profilazione»:
> «qualsiasi forma di trattamento automatizzato di dati personali consistente nell'utilizzo di
> tali dati personali per valutare determinati aspetti personali relativi a una persona fisica,
> in particolare per analizzare o prevedere aspetti riguardanti il rendimento professionale, la
> situazione economica, la salute, le preferenze personali, gli interessi, l'affidabilità, il
> comportamento, l'ubicazione o gli spostamenti di detta persona fisica;»

Teaching point: our school, predicting a student's results from family and lifestyle data, is
doing *profilazione* by this definition.

**Source:** https://eur-lex.europa.eu/eli/reg/2016/679/oj (IT: `/oj/ita`); checked via http://publications.europa.eu/resource/celex/32016R0679

### C2. GDPR art. 9: special categories of personal data

**Official Italian text, art. 9(1):**
> «È vietato trattare dati personali che rivelino l'origine razziale o etnica, le opinioni
> politiche, le convinzioni religiose o filosofiche, o l'appartenenza sindacale, nonché trattare
> dati genetici, dati biometrici intesi a identificare in modo univoco una persona fisica, dati
> relativi alla salute o alla vita sessuale o all'orientamento sessuale della persona.»

Link to our dataset: `health` (state of health), and arguably `romantic` (relationships) and
`Dalc`/`Walc` (alcohol consumption, which concerns health), fall in or near this list. These
are the `lifestyle_health` features of the third experiment.

**Source:** as C1.

### C3. AI Act Annex III, point 3: education is high-risk

**Official Italian text:**
> «3. Istruzione e formazione professionale: a) i sistemi di IA destinati a essere utilizzati
> per determinare l'accesso, l'ammissione o l'assegnazione di persone fisiche agli istituti di
> istruzione e formazione professionale a tutti i livelli; b) i sistemi di IA destinati a essere
> utilizzati per valutare i risultati dell'apprendimento […]; c) i sistemi di IA destinati a
> essere utilizzati per valutare il livello di istruzione adeguato che una persona riceverà o a
> cui potrà accedere […]; d) i sistemi di IA destinati a essere utilizzati per monitorare e
> rilevare comportamenti vietati degli studenti durante le prove […].»

Recital 56 gives the reason. Official Italian text:
> «[…] possono determinare il percorso d'istruzione e professionale della vita di una persona e
> quindi può incidere sulla sua capacità di garantire il proprio sostentamento. Se progettati e
> utilizzati in modo inadeguato, tali sistemi possono essere particolarmente intrusivi e violare
> il diritto all'istruzione e alla formazione, nonché il diritto alla non discriminazione, e
> perpetuare modelli storici di discriminazione […]»

**Dates:** the obligations for Annex III high-risk systems were due to apply from 2 Aug 2026
(art. 113). The "Digital Omnibus on AI", **Regulation (EU) 2026/1744 of 8 July 2026** (OJ
24.7.2026), **postponed them to 2 December 2027** [V-primary, checked in the Official Journal
text: "the date of application of Sections 1, 2 and 3 of Chapter III is set to 2 December 2027
for AI systems classified as high-risk pursuant to Article 6(2) and Annex III"].

**Slide (IT):**
> Per la legge europea (AI Act, Allegato III, punto 3), un sistema di IA che decide **chi viene
> ammesso a una scuola** è un sistema **ad alto rischio**: valutazione dei rischi, qualità dei
> dati, documentazione, sorveglianza umana. Perché? «Possono determinare il percorso
> d'istruzione e professionale della vita di una persona» (considerando 56).

**Sources:**
- https://eur-lex.europa.eu/eli/reg/2024/1689/oj/ita (checked via http://publications.europa.eu/resource/celex/32024R1689)
- http://publications.europa.eu/resource/celex/32026R1744 (Reg. 2026/1744, Digital Omnibus; checked)

### C4. AI Act art. 5(1)(f): emotion recognition in schools is prohibited

**Official Italian text** (prohibited practices, applicable since 2 Feb 2025):
> «f) l'immissione sul mercato, la messa in servizio per tale finalità specifica o l'uso di
> sistemi di IA per inferire le emozioni di una persona fisica nell'ambito del luogo di lavoro e
> degli istituti di istruzione, tranne laddove l'uso del sistema di IA sia destinato a essere
> messo in funzione o immesso sul mercato per motivi medici o di sicurezza;»

**Slide (IT):** «Dal 2 febbraio 2025 in Europa è **vietato** usare l'IA per riconoscere le
emozioni degli studenti a scuola (AI Act, art. 5, lett. f).»

**Source:** as C3.

### C5. Italian Constitution, art. 3 and art. 34

**Art. 3:**
> «Tutti i cittadini hanno pari dignità sociale e sono eguali davanti alla legge, senza
> distinzione di sesso, di razza, di lingua, di religione, di opinioni politiche, di condizioni
> personali e sociali.
> È compito della Repubblica rimuovere gli ostacoli di ordine economico e sociale, che,
> limitando di fatto la libertà e l'eguaglianza dei cittadini, impediscono il pieno sviluppo
> della persona umana e l'effettiva partecipazione di tutti i lavoratori all'organizzazione
> politica, economica e sociale del Paese.»

**Art. 34:**
> «La scuola è aperta a tutti. L'istruzione inferiore, impartita per almeno otto anni, è
> obbligatoria e gratuita. I capaci e meritevoli, anche se privi di mezzi, hanno diritto di
> raggiungere i gradi più alti degli studi. La Repubblica rende effettivo questo diritto con
> borse di studio, assegni alle famiglie ed altre provvidenze, che devono essere attribuite per
> concorso.»

**Slide (IT), closing argument:** our model with `family_socioeconomic` predicts better
*because* it uses «condizioni personali e sociali» (parents' education and jobs, family
support). A school selecting on those features does the opposite of what art. 3 comma 2 and
art. 34 («anche se privi di mezzi») ask. Suggested slide: put the two articles next to the
feature-importance plot of experiment 2.

**Sources:**
- https://www.governo.it/it/costituzione-italiana/principi-fondamentali/2839 (art. 3; checked)
- https://www.governo.it/it/costituzione-italiana/parte-prima-diritti-e-doveri-dei-cittadini/titolo-ii-rapporti-etico-sociali (art. 34; checked)
- https://www.senato.it/istituzione/la-costituzione (official, blocks automated access)

---

## D. Ordini di grandezza: quando i parametri crescono

### D1. Table: from our models to large language models

| Modello | Anno | Parametri | Dati di addestramento | Fonte |
|---|---|---|---|---|
| Retta nel piano y = m x + q (esempio del training) | – | **2** (m, q) | punti del piano | – |
| Nostro albero decisionale, profondità d | 2026 | ≤ 2^d − 1 nodi di split, ciascuno (feature, soglia); per d = 3: ≤ 7 split, 8 foglie, cioè **qualche decina** di numeri | ~ centinaia di studenti | to be filled from our runs |
| Nostra random forest (es. 200 alberi) | 2026 | **migliaia** di nodi | stessi dati | to be filled from our runs |
| Nostra rete neurale MLP (32, 16) con p input | 2026 | p·32+32 + 32·16+16 + 16·1+1; per p = 40: **1 857** | stessi dati | arithmetic; replace p with the real number of one-hot columns |
| GPT-2 | 2019 | **1,5 miliardi** | 8 milioni di pagine web | OpenAI blog |
| GPT-3 | 2020 | **175 miliardi** | 300 miliardi di token (Common Crawl: 45 TB compressi prima del filtro, 570 GB dopo) | Brown et al. 2020 |
| GPT-4 | 2023 | **non dichiarato** | non dichiarato | GPT-4 Technical Report |
| Llama 3.1 405B (Meta, modello "aperto") | 2024 | **405 miliardi** | ~15 000 miliardi (15,6 T) di token | Llama 3 paper |
| DeepSeek-V3 | 2024 | **671 miliardi** (37 miliardi attivi per token) | 14 800 miliardi di token | DeepSeek-V3 report |

EN notes on the table [V-primary for each paper]:
- **GPT-2:** "GPT-2 is a large transformer-based language model with 1.5 billion parameters,
  trained on a dataset of 8 million web pages." (OpenAI, 14 Feb 2019)
- **GPT-3:** "an autoregressive language model with 175 billion parameters, 10x more than any
  previous non-sparse language model". "All models were trained for a total of 300 billion
  tokens." Training compute 3.14E+23 FLOPs, or 3,640 petaflop/s-days (Table D.1).
- **GPT-4, and why newer models are undisclosed:** "Given both the competitive landscape and the
  safety implications of large-scale models like GPT-4, this report contains no further details
  about the architecture (including model size), hardware, training compute, dataset
  construction, training method, or similar." The same is true for the later frontier models
  of the main companies: **parameter counts are not published**. Figures in the press are
  estimates. Do not put them on a slide as fact.
- **Llama 3.1 405B:** "pre-trained using 3.8 × 10^25 FLOPs … a flagship model with 405B
  trainable parameters on 15.6T text tokens". The model card gives 30.84 M GPU-hours (H100,
  700 W) for 405B and 8,930 t CO2eq location-based. The total for the Llama 3.1 family is 39.3 M
  GPU-hours and 11,390 t CO2eq.
- **DeepSeek-V3:** "671B total parameters with 37B activated for each token", "14.8T … tokens",
  "2.788M H800 GPU hours for its full training", $5.576 M at an assumed $2/GPU-hour. The report
  itself says this excludes "the costs associated with prior research and ablation experiments".

**Slide (IT):**
> Il nostro modello più grande ha **qualche migliaio** di parametri. GPT-3 (2020) ne ha **175
> miliardi**: 100 milioni di volte di più. I modelli più recenti (GPT-4 e successivi) non
> dichiarano più quanti parametri hanno né su quali dati sono stati addestrati.
> **Più parametri → servono molti più dati → chi possiede i dati?**

Optional comparison (our arithmetic, assumptions stated): OpenAI's rule of thumb is "1 token is
approximately three-quarters of a word". 15 trillion tokens are then about 11 trillion words.
At 250 words per minute, 8 hours a day (our assumption), a person would need about **250,000
years** to read them. Source for the token/word ratio:
https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them

### D2. Energy and compute

- **GPT-3 training:** estimated **1,287 MWh** and **552 t CO2e** (Patterson et al. 2021,
  "Carbon Emissions and Large Neural Network Training", table of model footprints; checked in the PDF). This is an estimate by Google
  and UC Berkeley researchers, not an OpenAI figure.
  https://arxiv.org/abs/2104.10350
- **Llama 3.1 405B:** 30.84 M GPU-hours; 8,930 t CO2eq location-based (Meta model card).
  https://github.com/meta-llama/llama-models/blob/main/models/llama3_1/MODEL_CARD.md
- **Data centres worldwide (IEA, Energy and AI, April 2025):** "Data centres accounted for
  around 1.5% of the world's electricity consumption in 2024, or 415 terawatt-hours (TWh)". The
  report expects them to "more than double to around 945 TWh by 2030", which "is slightly more
  than Japan's total electricity consumption today". IEA update of 16 April 2026: "Electricity
  demand from data centres soared by 17% in 2025."
  https://www.iea.org/reports/energy-and-ai/executive-summary
  https://iea.org/news/data-centre-electricity-use-surged-in-2025-even-with-tightening-bottlenecks-driving-a-scramble-for-solutions

**Slide (IT):**
> Addestrare GPT-3 ha richiesto circa **1 300 MWh** di elettricità (stima), più o meno il
> consumo annuo di qualche centinaio di famiglie italiane. Nel 2024 i data center del mondo
> hanno consumato circa l'**1,5%** dell'elettricità globale. Entro il 2030 si prevede circa
> quanto consuma oggi l'intero Giappone (IEA).

(The "qualche centinaio di famiglie" comparison is ours. It assumes about 2,700 kWh per Italian
household per year, which gives about 480 households. Check that figure against ISTAT/ARERA
before using it, or drop the comparison.)

---

## E. Suggestions for using this material in the lecture

1. **Opening definition slide:** Mitchell's E/T/P, applied directly to our task (A2). It is the
   bridge between "what is ML" and the Portuguese students dataset. Samuel's real 1959 sentence
   (A1) gives the historical hook, and the note that the famous quote is a paraphrase is a nice
   lesson in checking sources.
2. **Legal definition slide:** AI Act art. 3(1) in Italian with the word «deduce» highlighted,
   plus recital 12 «imparano dai dati» (A4). One slide, no more: the audience is 14 years old.
3. **Conclusions, three cases at most:** UK 2020 (B1: judged by the school you attend), Italy
   Buona Scuola (B2: an Italian case, with the three principles of the Consiglio di Stato as
   the "rules" to remember), Amazon (B3: biased past data give a biased model). Keep COMPAS (B4)
   for the evaluation section, because it shows why a confusion matrix per group matters.
4. **Closing slide:** art. 34 Cost. «I capaci e meritevoli, anche se privi di mezzi…» next to
   AI Act Annex III point 3. The unscrupulous school of our scenario is both high-risk under EU
   law and against the Italian Constitution.
5. **Personal note for the students:** L. 132/2025 art. 4. From age 14 they consent to AI
   processing of their own data.
