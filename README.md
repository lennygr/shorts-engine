# shorts-engine
Macchina per video verticali in Blender. `main` contiene solo gli strumenti; ogni video vive nel ramo `progetto/<nome>` e viene cancellato dopo la consegna.

- `motore/plastico.py` set riutilizzabile: scrivania, città in miniatura, serbatoio, oggetti, luci
- `motore/onda.c`, `onda.py` simulazione del liquido · `motore/render.py` render a blocchi
- `motore/voce.py` voce Kokoro (in locale) · `motore/scritte.py` sottotitoli, dati e montaggio

Un progetto contiene `copione.json`, `tempi.json`, `regia.py`, `dati.json`, `audio.m4a`, `FONTI.md`.
`ordine.json` avvia GitHub Actions: `bozza`, `finale` (solo dopo approvazione), `pulizia` (cancella i rami del progetto). Il video esce nel ramo `uscita/<nome>`.

Font Lora: licenza OFL (`motore/font/OFL.txt`).
