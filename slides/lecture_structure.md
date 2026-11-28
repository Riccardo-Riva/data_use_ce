## Introduzione al Machine Learning e all'utilizzo dei Dati
#### Riassunto e struttura della lezione (tempo approsismativo 1h30min/1h45min + 15/30min di domande)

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
