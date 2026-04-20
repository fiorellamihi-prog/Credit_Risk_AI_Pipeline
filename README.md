# Credit Risk AI Pipeline 

### Obiettivo del Progetto
Questa repository contiene una pipeline end-to-end per l'analisi e la valutazione del **rischio creditizio**. Il sistema automatizza il processo di analisi dei profili finanziari, trasformando dati grezzi in insight strutturati per supportare le decisioni di prestito.

### Tecnologie Utilizzate
* **Python**: Linguaggio core per l'elaborazione dei dati.
* **Llama 3 (via Groq/LangChain)**: Modello linguistico avanzato utilizzato per l'analisi predittiva e la classificazione del rischio.
* **Pandas**: Libreria fondamentale utilizzata per la manipolazione e la pulizia del dataset finanziario.

### Struttura dei Dati
Il cuore del progetto risiede nella gestione dei dati, organizzata come segue:
1. **Dati Grezzi**: Situati in `Dati/Raw/loan_data.csv`.
2. **Dati Puliti**: Il file **`loan_data_clean_ai.csv`** è il risultato del processo di pulizia e normalizzazione.
3. **Analisi**: Il notebook `pulizia.ipynb` documenta tutti i passaggi logici seguiti per preparare i dati.

### Come Leggere i Risultati
Per consultare i dati pronti per l'analisi AI, puoi aprire direttamente il file: `App/loan_data_clean_ai.csv`.