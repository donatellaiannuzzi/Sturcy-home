# Sturcy Home – prototipo

Prototipo dell'app costruito dal design system Figma "Sturcy Home".

## Aprirlo sul tuo computer
1. Scompatta `sturcy-home.zip`.
2. Apri un terminale nella cartella `sturcy-home` e avvia:
   python3 -m http.server 8000
3. Apri nel browser: http://localhost:8000

(Serve un piccolo server locale: aprendo index.html con doppio clic le icone della status bar non si caricano.)

## Struttura
- index.html          la Home (HTML, CSS e JS in un solo file; i token Figma sono in cima al CSS)
- assets/             immagini e icone esportate da Figma
- preview.html        versione per il link condivisibile (generata da build-preview.py)

## Mappa
La mappa a tutto schermo è la mappa statica del design: si può trascinare e ingrandire,
con la mascotte Sturcy al centro. Non usa servizi esterni né chiavi.

## Pubblicarlo online (link visibile a tutti)
1. Crea un account gratuito su https://app.netlify.com/drop
2. Trascina la cartella `sturcy-home` nel riquadro: ricevi un link pubblico.
3. Per aggiornare il sito, in "Deploys" trascina di nuovo la cartella.
