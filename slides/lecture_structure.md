# Introduzione al Machine Learning e all'utilizzo dei Dati
#### Riassunto e struttura della lezione (tempo approssimativo: 1h 30min / 1h 45min + 15/30min di domande)

La cosa migliore è che tutte le immagini e i plot vengano generati con Python.

### 0. Scopo
2 o 3 slide introduttive in cui esplicitare qual è lo scopo della lezione. 
Lo scopo effettivo è dare un'idea di come i più moderni algoritmi di Machine Learning (ML) possano essere utilizzati per estrarre informazioni dai dati. I concetti chiave sono quelli di training automatico di modelli (relativi a specifici task) a partire dai dati esistenti, e di interpretabilità del modello. Questi verranno mostrati attraverso dei "Toy model", cioè modelli di esempio in delle situazioni controllate, con cui è possibile avere un'intuizione dei dettagli tecnici dei modelli di ML, del loro allenamento, e della valutazione della loro efficienza e performance. Sullo sfondo di tutto questo, si vuole anche suscitare delle domande rilevanti relative all'utilizzo di tali modelli: Come si scelgono i dati? Chi sceglie i dati? Un modello di ML può essere dannoso? In base a cosa?

### 1. Introduzione al Machine Learning
- Che cos'è il Machine Learning? (Sarebbe bello cercare una bella definizione ufficiale di Machine Learning e Intelligenza Artificiale, o almeno le definizioni di persone importanti nell'ambito. In particolare definizioni rilevanti rispetto all'uso dei dati)
- Esempi noti anche agli studenti di strumenti e tecnologie di ML e AI:
  1. Strumenti per il riconoscimento di immagini.
  2. Google Maps
  3. ChatGPT/LLM
  4. Altri?
- Qual è la struttura essenziale di un modello di ML? Si tratta di una funzione che a un input associa un output, ossia una predizione. La correttezza di tale predizione viene migliorata tendenzialmente con algoritmi automatici che modificano i parametri del modello a partire da esempi noti (e corretti) di input e output. Questo è il training. Probabilmente nella realtà i concetti di AI e ML sono più ampi di così. Qui ci concentriamo sul fatto che si usano dei dati per cambiare dei parametri di modello.
- Come funziona il training? Accenno al fatto che c'è una funzione di loss (costo o perdita) che deve essere minimizzata. Il processo di training usa degli algoritmi per modificare i parametri del modello in modo da minimizzare tale loss. Un esempio visivo in cui si vogliono separare dei punti del piano e per farlo si modificano pochi parametri dell'equazione di una retta.
- Spiegazione di tre tipi di modelli:
  1. Decision Tree
  2. Random Forest
  3. Neural Network
Ho scelto questi qui perché, in maniera incrementale, hanno una complessità maggiore e tendenzialmente minore interpretabilità.
Piccoli esempi per ciascuno di essi (Questi esempi sono magari da cercare online, con delle belle immagini e begli schemi. Tutto open source).
- Mostrare il problema dell'overfitting. Per cui si divide il dataset in due parti, training e validation (lasciamo stare il test per questa lezione). 

### 2. Applicazione del Machine Learning a un caso specifico: Studenti dei licei portoghesi.
- Descrizione del dataset, come è stato costruito (info da cercare online), il contesto (anno, motivazioni per creare questo dataset, studi che ci sono stati fatti sopra). Quali feature sono disponibili di ciascuno studente? Possono essere divise nelle varie categorie, per iniziare a distinguere dati generici da dati sensibili.
- Noi vogliamo utilizzare questi dati in una situazione ipotetica in cui siamo un istituto scolastico senza scrupoli, molto richiesto, che vuole accettare degli studenti non solo sulla base di un eventuale test di ingresso, ma anche sulla base di un modello che è in grado di prevedere l'esito scolastico finale di uno studente sulla base dei dati che si hanno a disposizione di esso. In base al tipo e la quantità di dati a disposizione, la precisione del modello aumenta, portando però a una vera discriminazione probabilmente, perché le informazioni su cui ci si basa possono essere davvero molto sensibili.
- Nel concreto quindi definiamo una soglia di eccellenza, in modo che il problema diventi di classificazione binaria. Si può accennare al fatto che volendo si poteva decidere di fare una regressione per prevedere il voto esatto o comunque dividere in 5 categorie, come nel paper "Using data mining to predict secondary school student performance".
- L'idea è mostrare cosa succede se applichiamo tutti e tre i tipi di modelli elencati sopra in tre situazioni di gruppi di feature rilevanti (i nomi usati nelle seguenti liste si riferiscono ai gruppi di feature così come sono definiti nel file `configs/feature_groups.yaml`):
  1. Informazioni semplici, che qualsiasi scuola ha a disposizione prima dell'inizio dell'anno tendenzialmente: `school + demographic`
  2. Aggiunta di informazioni private molto sensibili, relative alla situazione familiare dello studente: `school + demographic + family_socioeconomic`
  3. Aggiunta di informazioni ancora più private (info veramente difficili per una scuola da possedere, ma comunque sono dati che ad esempio Google o Apple potrebbero avere facilmente dal monitoraggio dei cellulari o delle spese): `school + demographic + family_socioeconomic + lifestyle_health`
- Esposizione dei metodi per valutare la performance di un modello. Si prende come esempio il Decision Tree per spiegarli, così si fa anche vedere come si può interpretare un modello con il Decision Tree. Si introducono metriche rilevanti e si producono plot esplicativi. Si parla delle confusion matrix, perché sono importanti? Non basta guardare alla percentuale di azzeccati, altrimenti ci sono casi estremi di modelli sbilanciati in cui un modello che assegna sempre il voto più gettonato vince contro uno che prova a essere critico (cercare esempi con immagini online, anche se probabilmente nel paper "Using data mining to predict secondary school student performance" già ci sono questi esempi, anche se lì sono applicati alla discriminazione fra promosso o bocciato, non alla soglia di eccellenza).
- Una volta esposte bene le tecniche per valutare le performance, vogliamo vedere cosa succede nei diversi casi di gruppi di feature esposti sopra, guardare alle feature più importanti che permettono di assegnare una predizione (Su questo voglio essere fiscale su una cosa: per valutare la feature importance di una singola feature, per me non va bene randomizzare quella singola feature al momento dell'inferenza, ma riallenando tutto il modello da capo senza quella feature e guardando quanto si perde in accuratezza). Lo si fa guardando il Decision Tree, ma anche le Random Forest. Accenno al fatto che la NN è ininterpretabile di base, si può fare magari un'analisi di feature importance come quella esposta prima. (Su questo ho bisogno di idee e suggerimenti su cosa mettere per valutare un modello, e soprattutto per distinguere i modelli in base a quanto stanno discriminando).
- Altro?

### 3. Conclusioni
Ritornare un attimo sullo scopo della lezione esposto in partenza, in particolare ora è il momento in cui fare quelle domande rilevanti sull'utilizzo responsabile dei dati e dell'AI. Abbiamo visto in piccolo cosa possono fare semplici modelli di ML in casi ridotti, si può dare un'idea in grande di cosa si arriva a fare se il numero di parametri aumenta a dismisura, come nel caso dei grandi LLM. Magari si possono citare dei casi di cronaca.
