# shorts-engine
Macchina per video verticali in Blender. `main` contiene solo gli strumenti; ogni video vive nel ramo `progetto/<nome>` e viene cancellato dopo la consegna.

- `motore/base.py` materiali, stanza, luci, camera, comuni a tutti i set
- `motore/plastico.py` set Boston (con `onda.c`, `onda.py`, `pianta.py` per il liquido) · `motore/set_chicago.py` set Chicago
- `motore/render.py` render a blocchi · `motore/istanti.py` un istante per inquadratura
- `motore/voce.py` voce Kokoro · `motore/suoni.py` effetti, musica e missaggio (in locale) · `motore/scritte.py` sottotitoli, dati e montaggio

Un progetto contiene `copione.json`, `tempi.json`, `regia.py` (indica il set con `SET`), `dati.json`, `audio.m4a`, `FONTI.md`.
`ordine.json` avvia GitHub Actions: `bozza`, `finale` (solo dopo approvazione), `pulizia` (cancella i rami del progetto). Il video esce nel ramo `uscita/<nome>`.

Font Lora: licenza OFL (`motore/font/OFL.txt`).
