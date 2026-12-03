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

## Mappa Google Maps (su più computer)
La mappa a tutto schermo usa Google Maps con la mascotte Sturcy. La chiave NON è su GitHub
(il repository è pubblico): ogni computer ha il suo file `config.js`, escluso da `.gitignore`.

Una sola volta, in Google Cloud (https://console.cloud.google.com/google/maps-apis):
1. Abilita "Maps JavaScript API" e la fatturazione (c'è una quota gratuita mensile).
2. Crea una chiave API e limitala:
   - Referrer HTTP: `http://localhost:8000/*` e `http://127.0.0.1:8000/*`
     (localhost è uguale su ogni computer: la stessa chiave funziona su tutti)
   - API: solo "Maps JavaScript API".

Su OGNI computer:
1. `git clone https://github.com/donatellaiannuzzi/Sturcy-home.git` (oppure `git pull` se c'è già)
2. Copia `config.example.js` in `config.js` e incolla la chiave al posto di `INSERISCI_QUI_LA_TUA_CHIAVE`
   (passa la chiave all'altro computer in modo privato, non via GitHub né in chat pubbliche).
3. Nella cartella: `python3 -m http.server 8000` e apri http://localhost:8000 (proprio la porta 8000).
4. Apri una casa e tocca il riquadro "Dove si trova?": si apre la mappa Google.

Se compare la mappa statica: apri la console del browser, il messaggio "[Sturcy]" dice cosa controllare.
Nel link di anteprima di claude.ai la mappa resta statica (lì Google è bloccato).

## Pubblicarlo online (link visibile a tutti)
1. Crea un account gratuito su https://app.netlify.com/drop
2. Trascina la cartella `sturcy-home` nel riquadro: ricevi un link pubblico.
3. Per aggiornare il sito, in "Deploys" trascina di nuovo la cartella.
