<picture>
<source media="(prefers-color-scheme: dark)" srcset="logo/logo-scuro.svg">
<img alt="myTombola" src="logo/logo.svg" height="160">
</picture>

# myTombola

Tombola napoletana di Natale: cartelle e tabellone da stampare, più un'app che estrae i numeri da sola, con il sacchetto che si agita, la suspense e la voce che chiama.

## Per giocare subito

- **App Android:** scarica `Tombola.apk` dall'[ultima release](https://github.com/Nanobuo/myTombola/releases/latest) e installalo (Android 7 o successivo). Funziona senza internet.
- **Nel browser:** scarica la cartella `app/` e apri `app/index.html`.
- **Da stampare:** [`cartelle/Tombola-da-stampare.pdf`](cartelle/Tombola-da-stampare.pdf), 9 pagine A4 a colori: il tabellone e 8 fogli con 48 cartelle da ritagliare. Stampa al 100%, meglio su cartoncino da 160-200 g.

## L'app

- Un tocco su **Via!** e i numeri escono da soli; un altro tocco mette in pausa.
- Il pollice copre la seconda cifra fino all'ultimo momento.
- Nel **Tabellone** vedi i numeri usciti e segni quelli che aspetti. L'estrazione resta casuale.
- Nelle **Impostazioni** scegli l'attesa, la pausa tra i numeri, la voce (Elsa, Nicola, Sara o nessuna), cosa dice dopo il numero (italiano, napoletano, tutti e due o niente) e i rumori del sacchetto.
- La partita resta salvata sul dispositivo.

## Creare altre cartelle

1. Apri il **Tabellone** e premi **Crea cartelle da stampare**.
2. Scegli quanti fogli vuoi (da 1 a 20, 6 cartelle per foglio) e premi **Crea le cartelle**.
3. Premi **Stampa o salva in PDF**: formato A4, scala 100%, grafica di sfondo attiva.

La numerazione parte da 49, dopo le 48 cartelle già pronte, e prosegue da sola. L'app non ripete né le prime 48 né quelle che hai già stampato da quel dispositivo. Se usi più dispositivi, controlla il numero di partenza, perché ognuno tiene il proprio conto.

## Le cartelle

Ogni cartella ha 15 numeri, 5 per riga, con le decine in colonna. Le 6 cartelle di ogni foglio contengono insieme tutti i numeri da 1 a 90, ciascuno una sola volta. Le 48 cartelle sono tutte diverse.

## Cosa c'è nel progetto

| Cartella | Contenuto |
| --- | --- |
| `app/` | L'app in HTML. Si modifica `src.html`; `build.py` inserisce caratteri, icona e logo e crea `index.html`. I file `voce-*.js` contengono le chiamate registrate, `cartelle.js` i temi dei fogli e i numeri delle prime 48 cartelle. |
| `logo/` | Logo e icona in SVG e PNG, e `crea_logo.py` che li genera. |
| `android/` | Il contenitore Android e `build.sh`, che crea l'APK. |
| `cartelle/` | I fogli (`design/`), gli script che generano numeri e pagine (`strumenti/`) e `crea_pdf.py`. |

### Creare l'APK

```sh
python3 app/build.py
KEYSTORE=/percorso/chiave.jks KEYSTORE_PASS=... android/build.sh
```

La chiave di firma non è nel repository. Per aggiornare un'app già installata serve la stessa chiave usata la prima volta.

### Ricreare il PDF

```sh
pip install playwright
python3 cartelle/crea_pdf.py /percorso/di/chrome
```

Gli script in `cartelle/strumenti/` vanno eseguiti da quella cartella.

## Crediti

- Voce Elsa generata con [OpenTTS](https://www.opentexttospeech.com/); voci Nicola e Sara generate con Kokoro. Sono voci sintetiche.
- Caratteri Alfa Slab One, Berkshire Swash e Barlow Semi Condensed: le licenze sono in `app/fonts/`.
- I significati seguono la Smorfia napoletana, che ha diverse varianti. Alcune voci tradizionali sono colorite.
