# Daily Physics

**A high-school physics problem every day, in Italian, with hint, answer and worked solution.**

[![Grimoire 2.3.0+](https://img.shields.io/badge/Grimoire-2.3.0%2B-black)](https://github.com/grimoire-notes) ![Rust + WebAssembly](https://img.shields.io/badge/Rust-WebAssembly-black) ![MIT code, CC BY-NC-SA content](https://img.shields.io/badge/licence-MIT%20%2B%20CC%20BY--NC--SA%204.0-black)

[English](#install) · [Italiano](#italiano)

<p align="center">
  <img src="docs/screenshots/problem.png" width="32%" alt="The problem of the day: uniform motion">
  <img src="docs/screenshots/hint.png" width="32%" alt="A hard problem on heat, with its hint">
  <img src="docs/screenshots/solution.png" width="32%" alt="The worked solution">
</p>

<p align="center"><em>The problem, a hint when you are stuck, the worked solution when you are done.</em></p>

A widget for [Grimoire](https://github.com/grimoire-notes), the handwriting notebook for Kindle Scribe. It floats over the page you are writing on and works offline.

## Install

- In Grimoire's **Package Store**, use the repository button (Developer mode) and enter `badruk/grimoire-daily-physics`; or
- in a notebook, open **Widgets → Manage widgets → Install from repository** and enter `badruk/grimoire-daily-physics`.

Requires Grimoire 2.3.0 or later.

## How it works

Choose the topic (mechanics, heat and waves, electricity, modern physics) and the level (easy, medium, hard), work on the notebook, then open the hint, the answer or the worked solution. The widget is entirely in Italian.

- First version: 168 problems, all different, that is 14 days for each topic and level. After 14 days each list starts again. The day changes at midnight UTC.
- **<** and **>** go to the day before and the day after; a tap on the date comes back to today.
- No problem needs a figure.

## Sources and licences

The problems come from Pietro Donatis (*Eserciziario di Fisica 1*), Giovanni Nicco (*Dispense di Fisica*) and OpenStax (*College Physics 2e*), plus some written for this widget. The line under the date says where each one comes from. Texts and solutions are under **CC BY-NC-SA 4.0** (no commercial use): see `LICENSE-CONTENT.md`. The code is MIT, `LICENSE`.

Hints, worked solutions, translations and levels were written with the help of an AI (Claude) and have not yet been reviewed by a teacher. Numerical results are recomputed by `make recheck`.

## Adding problems

Problems live in `data/*.txt`: `#` id and source, `q` text, `h` hint, `a` answer, `s` solution, `c` check (`formula ~ value`). In formulas `\u{m/s^2}` is a unit and `\e{-6}` a power of ten; decimals are written with a point and shown with a comma. Each list must have `DAYS` problems (`src/data.rs`).

## Build from source

You need Rust with the `wasm32-unknown-unknown` target.

```
make package   # builds daily-physics.bin and updates package.yaml
make test      # recomputes the results, then tests and instruction budget for every problem
make headless  # runs the widget in Grimoire's simulator (GRIMOIRE_SRC)
```

## More Grimoire widgets

- [Daily Calculus](https://github.com/badruk/grimoire-daily-calculus): a derivative, an integral and a limit a day
- [Daily Latin](https://github.com/badruk/grimoire-daily-latin): a Latin passage a day to translate
- [Tables](https://github.com/badruk/grimoire-tables): the CODATA physical constants

---

# Italiano

**Un problema di fisica liceale al giorno, con aiuto, risposta e soluzione svolta.** Un widget per [Grimoire](https://github.com/grimoire-notes), il quaderno per Kindle Scribe: sta sopra la pagina su cui scrivi e funziona senza rete.

## Installazione

- Nel **Package Store** di Grimoire usa il pulsante del repository (Developer mode) e inserisci `badruk/grimoire-daily-physics`; oppure
- in un quaderno apri **Widget → Manage widgets → Install from repository** e inserisci `badruk/grimoire-daily-physics`.

Richiede Grimoire 2.3.0 o successivo.

## Come funziona

Scegli argomento (meccanica, calore e onde, elettricità, fisica moderna) e livello (facile, medio, difficile), risolvi sul quaderno, poi apri l'aiuto, la risposta o la soluzione svolta.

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

## Altri widget per Grimoire

- [Daily Calculus](https://github.com/badruk/grimoire-daily-calculus): una derivata, un integrale e un limite al giorno
- [Daily Latin](https://github.com/badruk/grimoire-daily-latin): un brano latino al giorno da tradurre
- [Tables](https://github.com/badruk/grimoire-tables): le costanti fisiche CODATA
