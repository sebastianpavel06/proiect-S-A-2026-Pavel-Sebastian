# 📊 Benchmarking Sorting Algorithms (Python)

## 📌 Descriere

Acest proiect analizează performanța mai multor algoritmi de sortare, folosind atât **timpul de execuție**, cât și **consumul de memorie**. Scopul este de a compara comportamentul algoritmilor pe diferite tipuri de date și dimensiuni ale listelor.

Proiect realizat în cadrul disciplinei **Scriere Academică**.

---

## 🎯 Obiective

* Compararea algoritmilor de sortare clasici și eficienți
* Analiza performanței în funcție de:

  * dimensiunea listei
  * tipul datelor de intrare
* Măsurarea:

  * timpului de execuție
  * memoriei utilizate
* Generarea de rezultate reproductibile (CSV)

---

## 🧠 Algoritmi implementați

* Bubble Sort
* Insertion Sort
* Selection Sort
* Merge Sort
* Quick Sort

---

## 🧪 Tipuri de liste testate

* listă random
* listă sortată
* listă inversă
* listă aproape sortată
* listă cu valori repetitive ("plate")

---

## ⚙️ Metodologie

* Pentru fiecare combinație (algoritm, tip listă, dimensiune):

  * se rulează de mai multe ori (repetări)
  * se calculează timpul mediu
* Memoria este măsurată folosind `tracemalloc`
* Se evită rularea algoritmilor ineficienți pe liste foarte mari

---

## 📁 Fișiere generate

* `rezultate.csv` → toate rulările individuale
* `medii.csv` → valorile medii (timp + memorie)
* `liste.csv` → listele generate

---

## 📈 Interpretare (pe scurt)

* Algoritmii simpli (Bubble, Insertion, Selection):

  * consum mic de memorie
  * timp mare pentru liste mari
* Merge Sort:

  * timp eficient
  * consum mai mare de memorie
* Quick Sort:

  * performant în medie
  * sensibil la alegerea pivotului

---

## 🏁 Concluzie

Proiectul evidențiază compromisurile dintre **timp** și **memorie** în alegerea unui algoritm de sortare și oferă o bază experimentală pentru înțelegerea complexității algoritmilor.
