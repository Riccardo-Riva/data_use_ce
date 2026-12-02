# Legal check: data categories, minors, law slides

Check asked by the author on the v2 slide «Dati generici, personali, sensibili» (v2 slide 41):
«rifare un check approfondito sul fatto che sia tutto vero secondo la legge, su quali dati sono
personali e sensibili». It covers:
`slides/numbers/por_t14/feature_table.csv` (column `data_type`, defined in the `FEATURES` dict of
`notebooks/lesson/02_dataset.ipynb` and `slides/scripts/dataset_figures.py`), the slides 2.3-2.6
(`deck_part2_data.py`, `deck_part2_scenario.py`), the law slides 3.2-3.5 (`deck_part3_law.py`),
the notes of 3.7 (`deck_part3_end.py`) and backup B9 (`deck_backup.py`).

How it was checked (2026-11-29):
- **Primary texts, read word for word**: GDPR (Reg. UE 2016/679) and AI Act (Reg. UE 2024/1689)
  in the official Italian and English versions; Reg. UE 2026/1744 (Omnibus digitale sull'IA);
  EU Charter of Fundamental Rights; Codice privacy (D.Lgs. 196/2003) art. 2-ter, 2-quinquies,
  2-sexies and D.Lgs. 101/2018 art. 22 on Normattiva; L. 132/2025 art. 4 on Normattiva; the
  Garante's school guide «La scuola a prova di privacy», **2025 edition** (it replaces the 2023
  one); CJEU judgments C-184/20, C-21/23, C-413/23 P; Article 29 Working Party annex on health
  data (2015) and guidelines WP251rev.01 on automated decisions; Consiglio di Stato 2270/2019 and
  8472/2019; Ofqual statement of 17 Aug 2020.
- EUR-Lex HTML pages block scripted access; the Official Journal texts were read from the EU
  Publications Office (`http://publications.europa.eu/resource/celex/<CELEX>`, same text).
- Confidence: **high** = the text of the law says it; **medium** = prevailing interpretation
  (guidelines, case law by analogy), not written in the law; **low** = open question.

---

## 0. Short answers

1. **All 33 columns are personal data** (GDPR art. 4, punto 1) when they refer to an identifiable
   student. "Generico" is **not** a legal category, and the slide must not suggest that "generic"
   data are not personal.
2. **Categorie particolari (art. 9)** in the dataset: `health` (sure); `Dalc`, `Walc` (alcohol
   consumption: data concerning health according to the prevailing interpretation, not written
   in the law). **Nothing else** is art. 9: not `romantic` (a yes/no relationship does not reveal
   sex life or sexual orientation), not the parents' data, not the grades. No column is art. 10
   (criminal convictions).
3. **"Dato sensibile"** was the legal term of the old Codice (art. 4, c. 1, lett. d). Since
   25 May 2018 the law says it must be read as "categorie particolari di dati di cui
   all'articolo 9" (D.Lgs. 101/2018, art. 22, c. 2). It is still understood, but the correct
   current term is **«categorie particolari di dati personali»**; write «(un tempo "dati
   sensibili")» once.
4. **"Dati di minori"** is not a category but a protection that applies on top: the GDPR asks for
   «specifica protezione» (considerando 38). In the Portuguese file, 468 of 649 students (72%)
   were under 18.
5. **Anonymous?** The published CSV has no names, but it is **de-identified, not necessarily
   anonymous**: 537 of 649 students (83%) are the only one in the file with their combination of
   school, sex, age, urban/rural, family size, parents together/apart, parents' education and
   jobs. Recital 26: data from which a person can be identified "with means reasonably likely to
   be used" remain personal data.
6. **14 years** is the age for consenting **alone** only (a) to **information society services
   offered directly to minors** when the legal basis is consent (GDPR art. 8; Codice art.
   2-quinquies) and (b) since 10 Oct 2025, to the processing of personal data **connected with the
   use of AI systems** (L. 132/2025, art. 4, c. 4). It is **not** a general age of consent. A
   school does **not** base its processing on consent: it processes students' data for its
   institutional tasks provided by law (GDPR art. 6(1)(c)/(e); art. 9(2)(g) with Codice art.
   2-sexies, lett. bb "istruzione e formazione in ambito scolastico"). This holds for public and
   private schools alike (Garante, vademecum 2025, p. 8-9).
7. Law slides: AI Act and GDPR quotes are correct word for word. Imprecise: the Buona Scuola
   timeline mixes two procedures (2015 hiring, 2016 transfers); the UK 2020 reversal gave the
   **higher** of teacher grade and calculated grade; art. 22(3) safeguards are described too
   generally; the AI Act message should say that our system is high-risk **always**, because it
   profiles (art. 6, par. 3, last subparagraph). Details in section 2.

---

## 1. Per-variable table

Columns: CSV name; Italian label; where it is used (`basic` = Base, `family` = + famiglia,
`lifestyle` = + stile di vita, `—` = not an input of the lesson experiments); current `data_type`
in the deck (`FEATURES` in notebook 02); **legal category**; flags; legal reference; confidence.

Flags (not legal categories, but useful on the slide or in the notes):
- **QI** quasi-identifier: helps single out a student when combined with other columns
  (recital 26).
- **SES** socio-economic proxy: tells about the family's social or economic position, a
  protected ground of discrimination («origine sociale», «patrimonio», EU Charter art. 21;
  «condizioni personali e sociali», Costituzione art. 3), but not an art. 9 category.
- **3P** also personal data of third persons (the parents), identifiable through the student.
- **DISC** protected ground of discrimination (Charter art. 21), not art. 9.

| Column | Label in the deck | Used in | Deck now | Legal category | Flags | Reference | Conf. |
|---|---|---|---|---|---|---|---|
| failures | Bocciature passate | basic | generico | personale comune (school record) | — | art. 4(1) | high |
| traveltime | Tempo casa-scuola | basic | generico | personale comune | QI (rough location) | art. 4(1) | high |
| age | Età | basic | generico | personale comune; tells whether the student is a minor | QI, DISC (età) | art. 4(1); cons. 38; Carta art. 21 | high |
| Medu, Fedu | Istruzione della madre / del padre | family | personale | personale comune | QI, SES, 3P | art. 4(1) («identità … economica, culturale o sociale») | high |
| Mjob, Fjob | Lavoro della madre / del padre | family | personale | personale comune (value "sanità" = works in health care: **not** health data) | QI, SES, 3P | art. 4(1) | high |
| famsize | Persone in famiglia | family | personale | personale comune | QI | art. 4(1) | high |
| Pstatus | Genitori conviventi | family | personale | personale comune (family life, Carta art. 7) | QI, SES, 3P | art. 4(1) | high |
| address | Città o campagna | family | personale | personale comune (coarse location) | QI, SES | art. 4(1) | high |
| internet | Internet a casa | family | personale | personale comune | SES | art. 4(1) | high |
| famsup | Aiuto allo studio dalla famiglia | family | personale | personale comune | SES | art. 4(1) | high |
| paid | Ripetizioni a pagamento | family | personale | personale comune | SES («situazione economica», art. 4(4)) | art. 4(1) | high |
| guardian | Chi è il tutore | family | personale | personale comune; value "altro" (41 students) may hint at foster care: delicate, still not art. 9 or 10 | SES, 3P | art. 4(1) | high |
| nursery | Ha frequentato la scuola materna | family | personale | personale comune | SES (weak) | art. 4(1) | high |
| health | Stato di salute (1-5) | lifestyle | sensibile | **categoria particolare: dato relativo alla salute** | — | art. 4(15); art. 9(1); cons. 35 («qualsiasi informazione riguardante … lo stato fisiologico») | high |
| Dalc, Walc | Alcol nei giorni di scuola / nel fine settimana | lifestyle | sensibile | **categoria particolare (salute), probably**: drinking habits reveal a health risk | — | art. 4(15), art. 9(1), cons. 35 («il rischio di malattie»); WP29 2015 annex: health data include «excessive alcohol consumption» and national authorities treated «smoking and drinking habits» as health data; CJEU C-21/23, punto 83: health data are data «idonei a rivelare, mediante un'operazione intellettuale di raffronto o di deduzione, informazioni sullo stato di salute» | medium |
| romantic | Ha una relazione sentimentale | lifestyle | personale | personale comune, intimate private life (Carta art. 7). **Not** art. 9: yes/no says nothing on sex life or orientation. It would become art. 9 only combined with data that reveal them, e.g. the partner's identity (CJEU C-184/20, partner's name in a public declaration) | — | art. 9(1); C-184/20 | medium-high |
| goout | Uscite con gli amici | lifestyle | personale | personale comune (behaviour) | — | art. 4(4) («comportamento») | high |
| activities | Attività extrascolastiche | lifestyle | personale | personale comune (yes/no: reveals no religion or politics) | — | art. 4(1) | high |
| freetime | Tempo libero dopo la scuola | lifestyle | personale | personale comune (behaviour) | — | art. 4(4) | high |
| sex | Sesso | — (groups only) | generico | personale comune. «Sesso» ≠ «vita sessuale»: not art. 9 | QI, DISC | Carta art. 21; Cost. art. 3 | high |
| school | Scuola | — (groups only) | generico | personale comune | QI | art. 4(1) | high |
| reason | Perché ha scelto la scuola | — | generico | personale comune | — | art. 4(1) | high |
| higher | Vuole andare all'università | — | generico | personale comune | — | art. 4(1) | high |
| studytime | Studio settimanale | — | generico | personale comune | — | art. 4(1) | high |
| schoolsup | Sostegno scolastico extra | — | generico | personale comune **as the dataset defines it** ("extra educational support"). Careful with the Italian label: «sostegno» at school evokes support for disability, which **is** health data (vademecum 2025, p. 10) | — | art. 4(1); art. 9 if it revealed a disability | medium |
| famrel | Rapporti in famiglia | — | personale | personale comune, intimate family life | 3P | art. 4(1) | high |
| absences | Assenze | — | (none) | personale comune (a count; reasons for absence would be health data) | — | art. 4(1) | high |
| G1, G2, G3 | Voti dei periodi, voto finale (label) | label G3 | (none) | personale comune; the Garante forbids publishing grades online («forma di diffusione di dati particolarmente invasiva», vademecum 2025, p. 26-27) | — | art. 4(1) | high |

Notes on the table:
- Medu/Fedu/Mjob/Fjob/Pstatus are information *about the parents* too: they are personal data of
  the parents, identifiable through the child. The paper says that the family income question
  was dropped because almost nobody answered «probably due to privacy issues» (paper p. 2).
- `Dalc`/`Walc`: the GDPR does not list alcohol. The classification rests on recital 35 ("risk of
  disease"), the WP29 2015 annex (written under Directive 95/46, endorsed practice, not binding)
  and the broad CJEU test of C-184/20 and C-21/23 (data that reveal health by deduction). A
  self-reported 1-5 scale filled in by minors is a clear case of "drinking habits". So: say «dato
  relativo alla salute secondo l'interpretazione prevalente», not «per la legge è un dato sulla
  salute».
- Under-18 drinking is not a crime of the minor, so `Dalc`/`Walc` are not art. 10 data either.
- The data were collected in 2005-2006, when Directive 95/46/EC applied (its art. 8 already
  protected health and sex life as special categories, through the Portuguese law of the time).
  Using the GDPR "come metro di oggi" is correct.

### Proposed wording for the slide «Dati generici, personali, sensibili»

New title: **«Che tipo di dati sono, per la legge»** (or «Dati personali e categorie
particolari»). Plain bullets, no boxes (global rule of the deck):

> - **Dati personali** (GDPR, art. 4, punto 1): qualsiasi informazione su una persona
>   identificata o identificabile. Lo sono **tutte** le variabili del dataset, se riferite a uno
>   studente riconoscibile.
> - **Categorie particolari** (art. 9, un tempo «dati sensibili»): trattamento vietato, salvo le
>   eccezioni del par. 2. Nel dataset: **stato di salute**; **consumo di alcol** (dato relativo
>   alla salute secondo l'interpretazione prevalente).
> - **Dati di minori**: il 72% degli studenti aveva meno di 18 anni; il GDPR chiede per i minori
>   una «specifica protezione» (considerando 38).
> - Non sono art. 9, ma sono **delicati**: istruzione e lavoro dei genitori, genitori separati,
>   tutore, ripetizioni a pagamento, internet a casa, relazione sentimentale. Possono fare da
>   *proxy* dell'origine sociale (Carta UE, art. 21).

One grey line under the bullets: «"Generico" non è una categoria della legge: qui indica i dati
personali che una scuola ha già all'iscrizione.»

Colour legend of slides 2.3-2.5 and of the dataset figures (proposal; the three colours can stay,
only the names change):

| `data_type` now | Proposed legend text |
|---|---|
| generico | «dato personale comune: scuola e anagrafica» |
| personale | «dato personale comune ma delicato: famiglia e vita privata» |
| sensibile | «categoria particolare (GDPR, art. 9): salute» |

If one word per colour is needed: «scolastico» / «familiare e privato» / «art. 9 (salute)».
Avoid «generico» on the legend: it reads as "not personal". Avoid also the near-homograph
«genetico», which **is** an art. 9 category. `schoolsup`, if it stays in `rates_excluded.png`:
relabel «Supporto didattico extra della scuola» (not «sostegno»).

### Proposed line on anonymisation (slide 2.1 notes or slide 2.6)

> Il dataset pubblicato non contiene nomi, ma non per questo è anonimo: l'83% dei 649 studenti è
> l'unico del file con la sua combinazione di scuola, sesso, età, città/campagna, famiglia e
> studi e lavoro dei genitori. Finché qualcuno può essere riconosciuto con mezzi ragionevoli, i
> dati restano personali (GDPR, considerando 26).

Precise points for the notes:
- Recital 26: pseudonymised data «dovrebbero essere considerati informazioni su una persona fisica
  identificabile»; anonymous data are those «resi sufficientemente anonimi da impedire o da non
  consentire più l'identificazione»; account is taken of «tutti i mezzi, come l'individuazione,
  di cui il titolare del trattamento o un terzo può ragionevolmente avvalersi», including cost and
  time.
- Being unique in the file is a necessary condition for re-identification, not a proof of it:
  someone must also know those attributes of the person (e.g. a classmate in 2006). After 20
  years the risk is lower; anonymity is judged case by case.
- CJEU C-413/23 P (EDPS v SRB, 4 Sept 2025), punti 75-77: the same pseudonymised data can be
  personal for whoever can re-identify (here: the researchers, who linked questionnaires to
  report cards by name) and not personal for a recipient who reasonably cannot. Punto 81 recalls
  C-479/22 P: a text without the name is personal data if the public can identify the person by
  combining it with other available information.
- Computation (local, `data/raw/student-performance/student-por.csv`, all 649 rows): unique
  students on school+sex+age: 6 (1%); + address, famsize, Pstatus: 31 (5%); + Medu, Fedu, Mjob,
  Fjob: 537 (83%); on the 13 attributes of `student-merge.R`: 626 (96%). Maths file (395 rows):
  86% and 98%. Minors: 468/649 (72%); after dropping G3 == 0, 464/634.

### Proposed text on minors and consent (slide 2.6)

> **Minorenni.** In Italia dai 14 anni si può dare da soli il consenso ai servizi online offerti
> direttamente ai minori (app, social network; GDPR art. 8, Codice privacy art. 2-quinquies) e al
> trattamento dei dati legato all'uso di sistemi di IA (L. 132/2025, art. 4). Sotto i 14 anni
> serve chi esercita la responsabilità genitoriale. La scuola invece non chiede il consenso: tratta
> i dati degli studenti per i compiti che la legge le assegna.

Precise points for the notes:
- Art. 8(1) GDPR applies only «qualora si applichi l'articolo 6, paragrafo 1, lettera a) [il
  consenso], per quanto riguarda l'offerta diretta di servizi della società dell'informazione ai
  minori»; default 16 years, Member States may go down to 13. Art. 8(3): national contract law
  is not affected.
- Codice art. 2-quinquies, c. 1 (in force since 19 Sept 2018): «il minore che ha compiuto i
  quattordici anni può esprimere il consenso al trattamento dei propri dati personali in relazione
  all'offerta diretta di servizi della società dell'informazione. **Con riguardo a tali
  servizi**, il trattamento dei dati personali del minore di età inferiore a quattordici anni,
  fondato sull'articolo 6, paragrafo 1, lettera a), del Regolamento, è lecito a condizione che sia
  prestato da chi esercita la responsabilità genitoriale.» So «a 14 anni si può dare il consenso»
  **in general** is wrong.
- L. 132/2025, art. 4, c. 4: under 14, «l'accesso alle tecnologie di intelligenza artificiale …
  nonché il conseguente trattamento dei dati personali richiedono il consenso di chi esercita la
  responsabilità genitoriale»; from 14 to 18 the minor «può esprimere il proprio consenso per il
  trattamento dei dati personali connessi all'utilizzo di sistemi di intelligenza artificiale,
  purché le informazioni e le comunicazioni di cui al comma 3 siano facilmente accessibili e
  comprensibili».
- School: GDPR art. 6(1)(c) (legal obligation) and (e) (public interest task); for art. 9 data
  art. 9(2)(g) with Codice art. 2-sexies, c. 2, lett. bb) «istruzione e formazione in ambito
  scolastico, professionale, superiore o universitario». Garante, vademecum 2025, p. 9: «tutte le
  scuole possono trattare i dati personali degli studenti, anche relativi a categorie
  particolari, funzionali all'attività didattica e formativa, per il perseguimento di specifiche
  finalità istituzionali quando espressamente previsto dalla normativa di settore. Basi
  giuridiche quali il consenso e/o il contratto, possono trovare invece applicazione per attività
  non strettamente connesse a quelle didattiche». Example on p. 42: distance learning needs no
  consent.
- Research questionnaires like the Portuguese one, in an Italian school today (vademecum 2025,
  p. 65): allowed «soltanto se i ragazzi, o i genitori nel caso di minori, sono stati
  preventivamente informati», and «studenti e genitori devono comunque essere lasciati liberi di
  non aderire». Good link to slide 2.1 (voluntary questionnaire, family income question dropped).
- The «scuola senza scrupoli» reusing research data to select students would break purpose
  limitation and data minimisation (art. 5(1)(b)-(c)), and the art. 9 ban for health data: no
  art. 9(2) exception covers admission by alcohol consumption.

---

## 2. Wrong or imprecise statements in the current slides

Ordered by slide. "Now" = exact current text; "Proposed" = Italian replacement.

### 2.3-2.5 «Che cosa sappiamo di ogni studente (1)(2)(3)» (`deck_part2_data.py`)

1. 2.3, `type_legend` (on the slide): «dato generico / dato personale / dato sensibile».
   **Wrong**: it says that "generic" data are not personal. Proposed: the legend of section 1
   («dato personale comune: scuola e anagrafica» / «… delicato: famiglia e vita privata» /
   «categoria particolare (art. 9): salute»).
2. 2.3 notes: «Il colore dice il tipo di dato (generico, personale, sensibile)». Proposed: «Il
   colore dice di che tipo di dato personale si tratta: comune (scuola), delicato (famiglia e vita
   privata), categoria particolare (art. 9).»
3. 2.5 heading: «Stile di vita e salute: 7 dati, 3 sensibili». Proposed: «Stile di vita e salute:
   7 dati, 3 di categoria particolare (art. 9)».
4. 2.5 legend card: «In rosa: dati sulla salute, i più protetti dalla legge». Acceptable;
   precise: «In rosa: categorie particolari (GDPR, art. 9): dati relativi alla salute».
5. 2.5 notes: «Salute, alcol nei giorni di scuola, alcol nel fine settimana: per la legge sono
   dati sulla salute». **Overstated for alcohol.** Proposed: «Lo stato di salute è un dato
   relativo alla salute (GDPR, art. 4, punto 15); il consumo di alcol lo è secondo
   l'interpretazione prevalente (Gruppo Articolo 29, 2015; Corte di giustizia, C-21/23): rivela un
   rischio per la salute.»
6. 2.5 notes: «non sono «sensibili» per la legge». Proposed: «non sono categorie particolari».
7. 2.5 notes: «La divisione generico / personale / sensibile è nostra, ispirata al GDPR».
   Proposed: «Per la legge sono tutti dati personali; la divisione in tre colori è nostra, e solo
   il rosa corrisponde a una categoria della legge (art. 9).»
8. 2.1 notes: «Quindi il questionario non era anonimo.» Correct. Add the anonymisation line of
   section 1 (the published file has no names but is not anonymous).

### 2.6 «Dati generici, personali, sensibili» (`deck_part2_scenario.py`)

9. Title. Proposed: «Che tipo di dati sono, per la legge».
10. Card «Generici: Quelli che la scuola ha già. Per la legge sono comunque personali». The second
    sentence is right, but the card makes "generic" a category on the same level as the other
    two. Proposed: the bullets of section 1.
11. Card «Sensibili: GDPR art. 9: «categorie particolari», come la salute». Proposed: «Categorie
    particolari (art. 9, un tempo «dati sensibili»): stato di salute; consumo di alcol».
12. Card «Personali — Es.: istruzione della madre, genitori conviventi, ripetizioni a pagamento,
    ha una relazione sentimentale». Correct as examples of ordinary personal data; say they are
    "delicati" and socio-economic proxies, not a separate legal category.
13. Notes: «L'art. 9 vieta di trattare le «categorie particolari» di dati (origine etnica,
    opinioni politiche, religione, dati genetici e biometrici, salute, vita sessuale)».
    **Incomplete list.** Proposed: «(origine razziale o etnica, opinioni politiche, convinzioni
    religiose o filosofiche, appartenenza sindacale, dati genetici, dati biometrici intesi a
    identificare una persona, dati relativi alla salute, alla vita sessuale o all'orientamento
    sessuale)».
14. Notes: «Salute e alcol sono dati sulla salute; la relazione sentimentale è al confine.»
    Proposed: «Lo stato di salute è un dato relativo alla salute; il consumo di alcol lo è secondo
    l'interpretazione prevalente. La relazione sentimentale (sì/no) non è una categoria
    particolare: non rivela la vita sessuale né l'orientamento sessuale; è però vita privata.»
15. Notes: «Minorenni: il GDPR (art. 8) fissa a 16 anni l'età per dare da soli il consenso ai
    servizi online e permette agli Stati di scendere fino a 13». Correct in substance; precise:
    «… ai servizi della società dell'informazione offerti direttamente ai minori, quando il
    trattamento si basa sul consenso …».
16. Notes: «La legge italiana sull'IA (L. 132/2025, art. 4) usa la stessa soglia per i dati
    trattati da sistemi di IA.» Proposed: «La legge italiana sull'IA (L. 132/2025, art. 4, c. 4)
    usa la stessa soglia: sotto i 14 anni l'accesso alle tecnologie di IA e il trattamento dei
    dati richiedono il consenso dei genitori; dai 14 anni si può acconsentire da soli al
    trattamento dei dati connessi all'uso di sistemi di IA.»
17. Card on the slide: «Minorenni: in Italia dai 14 anni si può dare da soli il consenso ai
    servizi online; sotto i 14 serve un genitore.» Correct, but students may read it as a general
    rule. Proposed: the «Minorenni» text of section 1 (adds the AI law and «la scuola non chiede
    il consenso»).
18. Notes: «I dati sono del 2005-2006, prima del GDPR: lo usiamo come metro di oggi.» Correct;
    may add «Allora valeva la direttiva 95/46/CE, che già proteggeva in modo speciale i dati sulla
    salute.»

### 3.2 «La legge: l'AI Act» (`deck_part3_law.py`)

Quotes checked word for word against the official Italian text: Annex III, punto 3, lett. a;
considerando 56; art. 5, par. 1, lett. f; dates (art. 113, lett. a: 2 Feb 2025). Reg. (UE)
2026/1744 of 8 July 2026 (OJ L 24.7.2026), «Omnibus digitale sull'IA», sets the application of
Chapter III, sections 1-3 to **2 December 2027** for Annex III systems (and 2 Aug 2028 for
Annex I): the slide is correct.

19. Message: «La nostra «scuola senza scrupoli» sarebbe un sistema ad alto rischio.» A school is
    not a system. Proposed: «Il modello della nostra scuola sarebbe un sistema di IA ad alto
    rischio: Allegato III, punto 3, lettera a.» For the notes: art. 6, par. 3 lets a provider
    argue that an Annex III system is not high-risk (narrow procedural task etc.), **but** «un
    sistema di IA di cui all'allegato III è sempre considerato ad alto rischio qualora esso
    effettui profilazione di persone fisiche»: ours profiles, so no way out.
20. Card «Obblighi: dati di qualità, documentazione, sorveglianza umana.» Correct (provider: art.
    9-15). Notes may add: a public school using it (deployer, «organismo di diritto pubblico»)
    must also carry out a **valutazione d'impatto sui diritti fondamentali** (art. 27) and follow
    art. 26 (human oversight, logs, informing the persons concerned). Same application date.
21. Notes, optional: a learned decision tree or random forest **is** an AI system under art. 3,
    punto 1 (it «deduce dall'input … come generare output quali previsioni»); recital 12 excludes
    only «sistemi basati sulle regole definite unicamente da persone fisiche».
22. Not to put on the slide: whether the school would also fall under the **ban on social
    scoring** (art. 5(1)(c): evaluation on «comportamento sociale o … caratteristiche personali»
    with detrimental treatment «in contesti sociali che non sono collegati ai contesti in cui i
    dati sono stati originariamente generati»). Using lifestyle data collected for research might
    come close, but this is **not clear-cut** (confidence low): keep it at most as a question in
    the notes.
23. The v2 note mentions the Omnibus as «Reg. UE 2026/1744, «Digital Omnibus»». Official Italian
    name: «Omnibus digitale sull'IA». Note: the Omnibus also added two prohibitions (art. 5(1)
    lett. b bis, b ter: non-consensual intimate deepfakes and child sexual abuse material),
    applicable from 2 Dec 2026, and rewrote art. 4 (AI literacy). Not needed on the slide.

### 3.3 «La legge: il GDPR» (`deck_part3_law.py`)

Art. 22(1), 22(3), 22(4), art. 9(1) and art. 4, punto 4 are quoted correctly.

24. Card: «Si ha diritto a un intervento umano e a contestare la decisione.» **Imprecise.** Art.
    22(1) is a right **not to be subject** to such a decision (WP251rev.01: «a general
    prohibition»). There are three exceptions (par. 2: contract, Union or national law, explicit
    consent); only in the contract and consent cases does par. 3 grant «almeno il diritto di
    ottenere l'intervento umano …, di esprimere la propria opinione e di contestare la decisione»
    (with the law exception, the law must provide safeguards). Proposed card line: «Eccezioni:
    contratto, legge, consenso esplicito. Anche allora: intervento umano, diritto di dire la
    propria e di contestare (par. 3).»
25. Notes, to add: an admission decision has legal effects (WP251rev.01, p. 22, lists «decisions
    that affect someone's access to education, for example university admissions» among the
    significant ones). Recital 71: such a measure «non dovrebbe riguardare un minore»; WP29 reads
    it not as an absolute ban but recommends not relying on the art. 22(2) exceptions for
    children (WP251rev.01, p. 28).
26. Chips «salute, origine etnica, religione, opinioni politiche, dati genetici, vita sessuale»:
    **«religione» → «convinzioni religiose»**; the list is a subset, fine on a slide if the notes
    give the full list (point 13). Possibly add «orientamento sessuale».
27. Line «Nei nostri dati: salute e alcol.» Proposed: «Nei nostri dati: salute; alcol
    (interpretazione prevalente).»
28. Notes: «Prevedere i risultati di uno studente dai dati della sua famiglia è profilazione.»
    Correct (the list of art. 4(4) is introduced by «in particolare», so school performance is
    covered even though the text says «rendimento professionale»). Message line, more precise:
    «Valutare o prevedere aspetti personali di uno studente con un algoritmo è «profilazione»
    (art. 4, punto 4).»

### 3.4 «Italia 2016: l'algoritmo della Buona Scuola» (`deck_part3_law.py`)

Checked on the full texts of CdS 2270/2019 and 8472/2019.

29. The two rulings concern **two different procedures**:
    - CdS **2270 of 8 April 2019**: teachers hired in **September 2015**, «fase B» of the
      extraordinary hiring plan (L. 107/2015, art. 1, c. 95-104), sent to subjects, school levels
      and distant provinces they had not asked for, while colleagues ranked lower and hired in
      «fase C» got their province (punti 1-2.1). The **TAR Lazio had rejected** their appeal (sent.
      12026 of 1 Dec 2016); the CdS reversed it.
    - CdS **8472 of 13 December 2019**: teachers hired in fase C, against the **2016 national
      transfer procedure** (mobilità, O.M. 241/2016, L. 107/2015 art. 1, c. 108), run by «un
      algoritmo non conosciuto e che non ha correttamente funzionato». TAR Lazio **9230/2018** had
      accepted their appeal; the CdS rejected the Ministry's appeal and set the three principles
      (conoscibilità, non esclusività, non discriminazione: punti 13-15.3; the third is drawn from
      GDPR recital 71).
30. Notes: «Con il piano straordinario di assunzioni della legge 107/2015 («Buona Scuola») il
    Ministero assegnò i docenti alle sedi con un algoritmo.» Proposed: «Con la legge 107/2015
    («Buona Scuola») il Ministero usò algoritmi per assegnare le sedi ai docenti assunti con il
    piano straordinario (2015) e per i trasferimenti nazionali del 2016.»
31. Timeline «2016 — Un algoritmo assegna i docenti alle sedi: molti finiscono lontano da casa,
    superati da chi ha meno punti.» Proposed: «2015-2016 — Algoritmi del Ministero assegnano
    assunzioni e trasferimenti dei docenti: molti finiscono lontano da casa, superati da chi ha
    meno punti.»
32. Timeline «2018 — Il TAR del Lazio dà ragione ai docenti: non si può lasciare tutta la
    decisione a una macchina.» Correct for TAR Lazio 9230/2018 (cite the number). The notes cite
    also «9224 … del 10 settembre 2018»: number and date **not verified** here; keep only 9230 or
    check on giustizia-amministrativa.it.
33. Timeline «2019 — Il Consiglio di Stato dà ragione ai docenti e fissa tre regole (sentenze 2270
    e 8472).» Proposed: «2019 — Il Consiglio di Stato dà ragione ai docenti (sentenze 2270 e
    8472): gli algoritmi nella pubblica amministrazione sono ammessi, ma a tre condizioni
    (sentenza 8472).»
34. Title «Italia 2016» is acceptable; «Italia 2015-2019: gli algoritmi della Buona Scuola» is
    exact.

### 3.5 «Regno Unito 2020: l'algoritmo dei voti» (`deck_part3_law.py`)

35. Bullet «17 agosto: si torna ai voti degli insegnanti.» and notes «Ofqual torna ai voti degli
    insegnanti». **Imprecise**: the Ofqual statement of 17 Aug 2020 awards the centre assessment
    grade «or the moderated grade, whichever is higher». Proposed: «17 agosto: a ogni studente il
    voto proposto dalla scuola, o quello dell'algoritmo se più alto.»
36. The other facts (13 Aug results, 59% / 39% from Ofqual's evaluation, 26 Aug «mutant
    algorithm») were verified in `definitions_and_cases.md` B1 and are not re-checked here.
    Strictly the model used «the centre's historical performance and the prior attainment of
    current students»; the slide's wording is fine.

### 3.7 «Dati ovunque» notes and backup B9

37. 3.7 notes: «Dai 14 anni potete dare voi il consenso al trattamento dei vostri dati da parte di
    sistemi di IA (legge 132/2025, art. 4, comma 4).» Proposed: «Dai 14 anni potete acconsentire
    da soli al trattamento dei dati personali connessi all'uso di sistemi di IA, purché
    l'informativa sia chiara e accessibile (L. 132/2025, art. 4, c. 4); vale quando la base del
    trattamento è il consenso.»
38. B9 notes («L'albero con tutti i dati»): «l'istruzione della madre e il consumo di alcol, cioè
    dati personali e sensibili». Proposed: «l'istruzione della madre (un dato socio-economico) e il
    consumo di alcol (un dato relativo alla salute, categoria particolare dell'art. 9)».

### Also verified, no change needed

- 1.1 (`deck_part0_intro.py`): AI Act art. 3, punto 1 quoted word for word; recital 12 does
  contain «approcci di apprendimento automatico che imparano dai dati».
- 2.7 notes: AI Act Annex III, punto 3 = high-risk for admission: correct.
- Costituzione art. 3 and art. 34 quotes (`deck_backup.py`, `deck_part3_end.py`): correct.

---

## 3. Sources

EU law (official Italian text; EUR-Lex link, read via the Publications Office):
- GDPR, Reg. (UE) 2016/679: https://eur-lex.europa.eu/eli/reg/2016/679/oj/ita (art. 4 punti 1,
  4, 5, 13-15; art. 5, 6, 8, 9, 10, 22; considerando 26, 35, 38, 51, 71). Read at
  http://publications.europa.eu/resource/celex/32016R0679
- AI Act, Reg. (UE) 2024/1689: https://eur-lex.europa.eu/eli/reg/2024/1689/oj/ita (art. 3 punto 1,
  art. 5, art. 6, art. 26, art. 27, art. 50, art. 113, Allegato III punto 3, considerando 12 e 56)
- Omnibus digitale sull'IA, Reg. (UE) 2026/1744 dell'8 luglio 2026 (GU L 24.7.2026):
  https://eur-lex.europa.eu/eli/reg/2026/1744/oj/ita (art. 113 as amended; art. 5 lett. b bis,
  b ter; art. 4). Read at http://publications.europa.eu/resource/celex/32026R1744
- Carta dei diritti fondamentali dell'UE, art. 7, 21, 24:
  https://eur-lex.europa.eu/legal-content/IT/TXT/?uri=CELEX:12016P/TXT

Italian law (Normattiva, text in force):
- Codice privacy, art. 2-quinquies:
  https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2003-06-30;196~art2quinquies
- Codice privacy, art. 2-ter:
  https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2003-06-30;196~art2ter
- Codice privacy, art. 2-sexies (c. 2, lett. bb):
  https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2003-06-30;196~art2sexies
- D.Lgs. 101/2018, art. 22, c. 2 («dati sensibili» → categorie particolari):
  https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2018-08-10;101~art22
- L. 132/2025, art. 4, c. 4: https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:2025-09-23;132~art4

Garante per la protezione dei dati personali:
- «La scuola a prova di privacy», edizione 2025 (doc. web 10190259, 12 Nov 2025; pages cited:
  8-10, 26-27, 32-33, 42, 65, 68-69):
  https://www.garanteprivacy.it/home/docweb/-/docweb-display/docweb/10190259
- Press release of the 2023 edition (doc. web 9887111):
  https://www.garanteprivacy.it/garante/doc.jsp?ID=9887111
- School section: https://www.garanteprivacy.it/temi/scuola

Guidelines (Article 29 Working Party, endorsed by the EDPB):
- Annex «health data in apps and devices», 5 Feb 2015 (p. 2: drinking habits, excessive alcohol
  consumption):
  https://ec.europa.eu/justice/article-29/documentation/other-document/files/2015/20150205_letter_art29wp_ec_health_data_after_plenary_annex_en.pdf
- WP251rev.01, guidelines on automated decision-making and profiling (p. 22, p. 28):
  https://ec.europa.eu/newsroom/article29/redirection/document/49826

Court of Justice of the EU:
- C-184/20, Vyriausioji tarnybinės etikos komisija, 1 Aug 2022 (indirectly revealed special
  categories): https://eur-lex.europa.eu/legal-content/IT/TXT/?uri=CELEX:62020CJ0184
- C-21/23, Lindenapotheke, 4 Oct 2024 (punto 83, health data by deduction):
  https://eur-lex.europa.eu/legal-content/IT/TXT/?uri=CELEX:62023CJ0021
- C-413/23 P, EDPS v SRB, 4 Sept 2025 (punti 75-77, 81, pseudonymised data):
  https://eur-lex.europa.eu/legal-content/IT/TXT/?uri=CELEX:62023CJ0413

Cases:
- Consiglio di Stato, sez. VI, 8 Apr 2019 n. 2270:
  https://web.unica.it/unica/protected/535726/0/def/ref/MAT397497/
- Consiglio di Stato, sez. VI, 13 Dec 2019 n. 8472:
  https://images.go.wolterskluwer.com/Web/WoltersKluwer/%7Baee89464-6ad9-479d-ac0b-ce43a7f69612%7D_consiglio-di-stato-sentenza-8472-2019.pdf
- Ofqual, statement of Roger Taylor, 17 Aug 2020:
  https://www.gov.uk/government/news/statement-from-roger-taylor-chair-ofqual

## 4. Open points

- `Dalc`/`Walc` as health data: prevailing interpretation, not black-letter law (medium).
- Social scoring ban (AI Act art. 5(1)(c)) for the «scuola senza scrupoli»: not clear-cut; do
  not claim it.
- TAR Lazio n. 9224/2018 and the date 10 Sept 2018 in the 3.4 notes: not verified.
- The 72% and 83% figures are on the published Portuguese file (649 rows, before dropping
  G3 == 0); if the deck quotes them, cite them as computed from `student-por.csv`, or have
  notebook 02 write them to `data_facts.json`.
