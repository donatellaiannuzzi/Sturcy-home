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

## Mappa (Leaflet + OpenStreetMap, senza chiave)
La mappa a tutto schermo è una mappa reale e interattiva: Leaflet (incluso in `vendor/leaflet`)
con la cartografia OpenStreetMap in stile chiaro (CARTO) e la mascotte Sturcy come segnaposto.
Non serve nessuna API key, account o carta: funziona allo stesso modo su qualsiasi computer.

1. Nella cartella: `python3 -m http.server 8000` e apri http://localhost:8000
2. Apri una casa e tocca il riquadro "Dove si trova?": si apre la mappa a tutto schermo.

- Le case di prova hanno coordinate inserite a mano (`HOME_COORDS` in index.html).
- Mappa statica della casa come ripiego: case senza coordinate, mappa che non si carica entro
  8 secondi (rete assente o lenta) e link di anteprima di claude.ai (lì le mappe esterne sono bloccate).
- I crediti "© OpenStreetMap © CARTO" in basso a destra sono obbligatori: non rimuoverli.

## Pubblicarlo online (link visibile a tutti)
1. Crea un account gratuito su https://app.netlify.com/drop
2. Trascina la cartella `sturcy-home` nel riquadro: ricevi un link pubblico.
3. Per aggiornare il sito, in "Deploys" trascina di nuovo la cartella.
