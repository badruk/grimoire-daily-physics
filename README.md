# Daily Physics

Un widget per [Grimoire](https://github.com/grimoire-notes) (quaderni di Kindle Scribe) con un problema di fisica liceale al giorno, sopra la pagina su cui scrivi. Scegli argomento (meccanica, calore e onde, elettricità, fisica moderna) e livello (facile, medio, difficile), risolvi sul quaderno, poi apri l'aiuto, la risposta o la soluzione svolta. Funziona senza rete. Richiede Grimoire 2.3.0 o successivo.

*A [Grimoire](https://github.com/grimoire-notes) widget with a high-school physics problem a day, in Italian, with hint, answer and worked solution.*

## Installazione

- Nel Package Store di Grimoire usa il pulsante del repository (Developer mode) e inserisci `badruk/grimoire-daily-physics`; oppure
- in un quaderno apri Widget, poi Manage widgets, poi Install from repository, e inserisci `badruk/grimoire-daily-physics`.

## Come funziona

- Prima versione: 168 problemi, tutti diversi, cioè 14 giorni per ogni argomento e livello. Finiti i 14 giorni, ogni elenco ricomincia. Il giorno cambia a mezzanotte UTC.
- **<** e **>** passano al giorno prima e al giorno dopo; un tocco sulla data torna a oggi.
- Nessun problema richiede una figura.

## Fonti e licenze

I problemi vengono da Pietro Donatis (*Eserciziario di Fisica 1*), Giovanni Nicco (*Dispense di Fisica*) e OpenStax (*College Physics 2e*), più alcuni scritti per questo widget. La riga sotto la data dice da dove viene ciascuno. Testi e soluzioni hanno licenza **CC BY-NC-SA 4.0** (niente uso commerciale): vedi `LICENSE-CONTENT.md`. Il codice è MIT, `LICENSE`.

Aiuti, soluzioni svolte, traduzioni e livelli sono stati scritti con l'assistenza di un'IA (Claude) e non sono ancora stati rivisti da un docente. I risultati numerici sono ricalcolati da `make recheck`.

## Aggiungere problemi

I problemi stanno in `data/*.txt`: `#` id e fonte, `q` testo, `h` aiuto, `a` risposta, `s` soluzione, `c` controllo (`formula ~ valore`). Nelle formule `\u{m/s^2}` è un'unità di misura e `\e{-6}` una potenza di dieci; i decimali si scrivono col punto e appaiono con la virgola. Ogni elenco deve avere `DAYS` problemi (`src/data.rs`).

## Compilare

Serve Rust con il target `wasm32-unknown-unknown`.

```
make package   # compila daily-physics.bin e aggiorna package.yaml
make test      # ricalcola i risultati, poi test e limite di istruzioni su ogni problema
make headless  # prova il widget nel simulatore di Grimoire (GRIMOIRE_SRC)
```
