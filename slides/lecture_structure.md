## Introduzione al Machine Learning e all'utilizzo dei Dati
#### Riassunto e struttura della lezione (tempo approsismativo 1h30min/1h45min + 15/30min di domande)

La cosa migliore è che tutte le immagini e i plot vengano generati con python

### 0. Scopo
2 o 3 slide introduttive in cui esplicitare qual'è lo scopo della lezione. 
Lo scopo effettivo è dare un'idea di come i più moderni algoritmi di Machine Learning (ML) possano essere utilizzati per estrarre informazioni dai dati. I concetti chiave sono quelli di training automatico di modelli (relativi a specifici task) a partire dai dati esistenti, e di interpretabilità del modello. Questi verranno mostrati attraverso dei "Toy model", cioè modelli di esempio in delle situazioni contriollate, con cui è possible avere una intuizione dei dettagli tecnici dei modelli di ML, del loro allenamento, e della valutazione della loro efficienza e performance. Sullo sfondo di tutto questo, si vuole anche suscitare delle domande rilevanti relative all'utilizzo di tali modelli: Come si scelgono i dati? Chi sceglie i dati? Un modello di ML può essere danno? In base a cosa?

### 1. Introdzuione al Machine Learning
- Che cos'è il Machine Learning? (Sarebbe bello cercare una bella definizione ufficiale di Machine Learning e Intelligenza Artificiale, o almeno le definizioni di persone importanti nell'ambito. In particolare definizioni rilevanti rispetto all'uso dei dati)
- Esempi noti anche agli studenti di strumenti e tecnologie di ML e AI:
  1. Strumenti per il riconoscimento di immagini.
  2. Google Maps
  3. ChatGPT/LLMs
  4. Altri?
- Qual è la struttura essenziale di un modello di ML? Si tratta di una funzione che a un inut associa un output, ossia una predizione. La correttezza di tale predizione viene migliorata tendenzialmente con algoritmi automatici che modificano i parametri del modello a partire da esempi noti (e corretti) di input e output. Questo è il training. Probabilmente nella realtà i concetti di AI e ML sono più ampi di così. Quì ci concentriamo sul fatto che si usano dei dati per cambiare dei parametri di modello.
- Come funziona il training? Accenno al fatto che c'è una funzione di loss (costo o perdita) che deve essere minimizzata. Il processo di training usa degli algoritmi per modificare i parametri del modello in modo da minimizzare tale loss. Un esempio visivo in cui si vogliono separare dei punti del piano e per farlo si modificanopochi parametri dell'equazione di una retta.
- SPiegazione di tre tipi di modelli:
  1. Decision Tree
  2. Random Forest
  3. Neural Network
Ho scelto questi quà perchè, in maniera incrementale, hanno una complessità maggiore e tendenzialmente minore interpretabilità.
Piccoli esempi per ciascuno di essi (Questi esempi sono magari da cercare online, con delle belle immagini e begli schemi. Tutto open source).
- Mostrare il problema dell'overfitting. Per cui si dividide il dataset in due parti, training e validation (lasciamo stare il test per questa lezione). 

### 2. Applicazione del Machine Learning a un caso specifico: Studenti dei licei portoghesi.
- Descrizione del dataset, come è stato cotruito (info da cercare online), il contesto (anno, motivazioni per creare questo dataset, studi che ci soono stati fatti sopra). Quali feature sono disponibili di ciascuno studente? Possono essere divise nelle varie categorie, per iniziare a distinguere dati generici da dati sensibili.
- Noi vogliamo utilizzare questi dati in una sitazione ipotetica in cui siamo un istituto scolastico senzza scrupoli, molto richiesto, che vuole accettare degli studenti non solo sulla base di un eventuale test di ingresso, ma anche sulla base di un modello che è in grado di prevedere l'esito finale scolastico finale di uno studente sulla base di dati che si hanno a siposizione di esso. In base al tipo e la quantità di dati a disposizione, la precisione del modello aumenta, portando però a una vera discriminazione probabilmente, perchè le informazioni su cui ci si basa possono essere davvero molto sensibili.
- Nel concreto quindi definiamo una soglia di eccellenza, in modo che il problema diventi di classificazione binaria. Si può accennare al fatto che volendo si poteva decidere di fare una regressione per prevedere il voto esato o comunque dividere in 5 categorie, come nel paper "Using data mining to predict secondary school student performance".
- L'idea è mostrare cosa succede se applichiamo tutte e tre i tipi di modelli elencati sopra in tre sitazioni di gruppi di feature rilevanti (i nomi usati enelle seguenti liste si riferiscono ai gruppi di feature così come sono definiti nel file `configs/feature_groups.yaml`):
  1. Informazioni semplici, chequalsiasi scuola ha a disposizione prima dell'inizio dell'anno tenddenzialmente: `school + demographic`
  2. Aggiunta di informazioni private molto sensibili, relative alla situazione famigliare dello studente: `school + demographic + family_socioeconomic`
  3. Aggiunta di informazioni ancora più private (info veramente difficili per una scuola da possedere, ma comunque sono dati che ad esempio google o apple potrebbe avere facilmente dal monitoraggio dei cellulari o delle spese): `school + demographic + family_socioeconomic + lifestyle_health`
- Esposizione dei metodi per valutare la performance di un modello. Si prende come esempio il Decision Tree per spiegarli, così si fa anche vedere come si può interpretare ul modello con il Decision Tree. Si introdcuono metriche rilevanti e si producono plot esplicativi. Si parla delle confusion matrix, perchè sono importanti? Non basta guardare alla percentuale di azzecati, altrimenti ci sono casi estremi di modelli sbilanciati in cui modello che assegna sempre il voto più gettonato vince contro uno che prova a essere critico (cercare esmpi con immagini online, anche se probabilmente nel paper "Using data mining to predict secondary school student performance" già ci sono questi esempi (anche se li sono applicati alla discriminazione fra passato o non passato, non alla soglia di eccellenza).
- Una volta esposti bene le tecniche per valutare le performance, vogliamo vedere cosa succede nei diversi casi di gruppi di feature esposti sopra, guardare alle feature più importanti che permettono di assegnare una predizione (Su questo voglio essere fiscale su una cosa:per valutare una feature importance di una singola feature, per me non va bene randomizzare quella singola feature al momento dell'inferenza, ma riallenando tutto il modello da capo senza quella feature e guardando quanto si perde in accuratezza). Lo si fa guardando ill decision Tree, ma anche le random forest. Accenno al fatto che la NN è initerpretabile di base, si puoò fare magari una analisi di feature importance come quella esposta prima. (Su questo ho bisogno di idee e suggerimenti su cosa mettere per valutare un modello, e soprattutto per distinguere i modelli in base a quanto stanno discriminando)
- Altro?

### 3. Conclusioni
Ritornare un attimo sulllo scopo della lezione esposto in partenza, in particolare ora è il momento in cui fare quelle domande rilevanti sull'utilizzo resposnabile dei dati e dell'AI. Abbiamo visto in piccolo cosa possono fare semplici modelli di MLin casi ridotti, si pu; dare una idea in grande di cosa si arrivare fare se il numero di paramentri aumenta a dismisura, come nel caso dei grandi LLM. Magari si posso citare dei casi di cronaca.
