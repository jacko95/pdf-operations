# pdf-operations

**Script Python per operazioni su file PDF**

Questo repository contiene uno script Python semplice per manipolare file PDF utilizzando la libreria **PyPDF2**.

### Contenuti principali

- **Estrazione testo**: Leggono un PDF di input e estraggono tutto il testo contenuto nelle pagine, stampandolo a console o salvandolo in un file.
- **Unione/Merge PDF**: Combinano più pagine o più file PDF in un singolo PDF output.
- **Divisione/Split**: Suddividono un PDF in pagine singole o in chunk specifici, generando file separati per ogni parte.
- **Rotazione pagine**: Ruotano pagine specifiche (es. di 90/180/270 gradi) e salvano il PDF modificato.

### Prerequisiti

- Python 3.x
- Installa la dipendenza richiesta:
  ```bash
  pip install PyPDF2

### Esecuzione
- Clona il repository e avvia lo script:
- Bash git clone https://github.com/jacko95/pdf-operations.git
- cd pdf-operations
- python nome_dello_script.py  # es. python crop-pdf.py o lo script presente
- Apri lo script ( es. python crop-pdf.py) con un editor.
- Cerca le righe dove si chiama la funzione (es. extract_page('C:/Users/Domenico/Desktop/input.pdf', 123, 'C:/Users/Domenico/Desktop/extracted_page.pdf')) e sostituisci il primo argomento con il path del file
