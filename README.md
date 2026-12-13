# Wordle în limba română

Joc de ghicire a unui cuvânt românesc de cinci litere, cu stare imutabilă,
reducer pur, tipuri sumă, aleatorism injectat și asistent cu filtrare leneșă.

## Structură
- `domain.py`: starea imutabilă și tipurile sumă.
- `wordle.py`: algoritmul de marcaje, reducerul și filtrarea candidaților.
- `dictionary.py`: încărcarea dicționarului și alegerea secretului.
- `app.py`: interfața în terminal.
- `data/cuvinte.txt`: dicționar demonstrativ.
- `tests/`: teste unitare și teste Hypothesis.

## Rulare
```bash
python -m pip install -r requirements.txt
python app.py
```

## Testare
```bash
python -m pytest -q
```

## Verificare tipuri
```bash
python -m mypy domain.py wordle.py dictionary.py app.py
```

## Diacritice
Se folosește normalizarea Unicode NFC și `casefold()`. Diacriticele sunt
păstrate: `s` și `ș` sunt litere diferite, la fel `a` și `ă`.

## Complexitate
Pentru lungimea fixă L=5, evaluarea marcajelor este O(L²).
Filtrarea este O(W × H × L²), unde W este numărul cuvintelor și H
numărul încercărilor. Dicționarul inclus este demonstrativ și poate fi extins.
