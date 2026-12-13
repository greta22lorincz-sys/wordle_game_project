# Wordle în limba română

Acesta este un joc în care trebuie să ghicești un cuvânt în limba română, format din cinci litere. Proiectul include verificarea literelor, alegerea unui cuvânt aleatoriu și un mic sistem care te ajută să găsești cuvintele posibile.

## Structura proiectului

- `domain.py` – conține starea jocului și tipurile folosite.
- `wordle.py` – se ocupă de verificarea cuvintelor și de logica jocului.
- `dictionary.py` – încarcă lista de cuvinte și alege cuvântul de ghicit.
- `app.py` – partea de joc care rulează în terminal.
- `data/cuvinte.txt` – lista de cuvinte folosită în joc.
- `tests/` – conține testele pentru verificarea programului.

## Cum se rulează

Mai întâi, instalează librăriile necesare:

`python -m pip install -r requirements.txt`

Apoi pornește jocul:

`python app.py`

## Cum se testează

Pentru a rula testele, folosește comanda:

`python -m pytest -q`

## Verificarea codului

Pentru a verifica dacă există probleme legate de tipurile de date, rulează:

`python -m mypy domain.py wordle.py dictionary.py app.py`

## Diacritice

Programul acceptă diacriticele din limba română și face diferența între litere precum `s` și `ș`, respectiv `a` și `ă`.

## Complexitate

Verificarea unui cuvânt are complexitatea O(L²), unde L este lungimea cuvântului (5 litere).

Filtrarea cuvintelor posibile depinde de numărul de cuvinte din dicționar și de numărul încercărilor făcute. Dicționarul inclus este unul demonstrativ, dar poate fi completat cu mai multe cuvinte.
