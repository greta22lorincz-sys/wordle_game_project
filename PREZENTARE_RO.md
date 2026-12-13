# Prezentare: Joc Wordle în limba română

## 1. Scop
Jocul cere ghicirea unui cuvânt românesc de cinci litere în cel mult șase
încercări. După fiecare încercare, jucătorul primește un marcaj pentru fiecare literă.

## 2. Tipuri sumă
`LetterMark` are trei variante: `CORRECT` (literă corectă și poziție corectă),
`PRESENT` (literă existentă în altă poziție) și `ABSENT` (literă absentă).

## 3. Stare imutabilă
`GameState` și `Attempt` sunt dataclasses cu `frozen=True`. Încercările sunt
păstrate într-un tuplu. O tranziție construiește o stare nouă.

## 4. Reducer pur
`transition(state, guess, secret)` primește toate datele necesare și întoarce
starea nouă împreună cu marcajele. Nu citește input și nu afișează rezultate.

## 5. Algoritmul de marcaje
Algoritmul folosește două treceri: întâi identifică literele aflate pe poziția
corectă, apoi caută literele prezente în poziții greșite. Astfel, duplicatele
nu sunt numărate de mai multe ori decât apar în secret.

## 6. Aleatorism injectat
`choose_secret(words, rng)` primește sursa aleatorie ca parametru. În teste,
un generator cu seed fix face alegerea reproductibilă.

## 7. Diacritice
Cuvintele sunt normalizate cu Unicode NFC și `casefold()`. Diacriticele sunt
păstrate, deci `s` și `ș` sunt considerate litere diferite. Aceeași regulă
este aplicată dicționarului și încercărilor.

## 8. Asistentul
`compatible_candidates` este un generator care filtrează leneș dicționarul.
Păstrează numai cuvintele care ar produce aceleași marcaje pentru toate
încercările anterioare. Cuvântul secret rămâne compatibil cu feedback-ul real.

## 9. Testare și concluzie
Testele verifică ghicirea corectă, literele absente, duplicatele, păstrarea
stării vechi, reproducibilitatea aleatorismului și păstrarea secretului
printre candidați. Proiectul combină algoritmi de comparare cu programare
funcțională: imutabilitate, reducer pur, tipuri sumă și generatoare.
