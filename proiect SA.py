import random
import time
import csv
import tracemalloc
from collections import defaultdict

# =======================
# GENERARE LISTE
# =======================

def lista_random(n):
    return [random.randint(0, 10000) for _ in range(n)]

def lista_sortata(n):
    return list(range(n))

def lista_inversa(n):
    return list(range(n, 0, -1))

def lista_aproape_sortata(n):
    v = list(range(n))
    for _ in range(max(1, n // 20)):
        i, j = random.sample(range(n), 2)
        v[i], v[j] = v[j], v[i]
    return v

def lista_plate(n):
    return [random.randint(0, 5) for _ in range(n)]

# =======================
# ALGORITMI
# =======================

def bubble_sort(v):
    n = len(v)
    for i in range(n):
        for j in range(n - i - 1):
            if v[j] > v[j + 1]:
                v[j], v[j + 1] = v[j + 1], v[j]

def insertion_sort(v):
    for i in range(1, len(v)):
        x = v[i]
        j = i - 1
        while j >= 0 and v[j] > x:
            v[j + 1] = v[j]
            j -= 1
        v[j + 1] = x

def selection_sort(v):
    n = len(v)
    for i in range(n):
        min_i = i
        for j in range(i + 1, n):
            if v[j] < v[min_i]:
                min_i = j
        v[i], v[min_i] = v[min_i], v[i]

def merge_sort(v):
    if len(v) <= 1:
        return v
    mid = len(v) // 2
    left = merge_sort(v[:mid])
    right = merge_sort(v[mid:])
    rez = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            rez.append(left[i])
            i += 1
        else:
            rez.append(right[j])
            j += 1
    rez += left[i:]
    rez += right[j:]
    return rez

def quick_sort(v):
    if len(v) <= 1:
        return v

    pivot = random.choice(v) 

    left = [x for x in v if x < pivot]
    mid = [x for x in v if x == pivot]
    right = [x for x in v if x > pivot]

    return quick_sort(left) + mid + quick_sort(right)

algoritmi = {
    "Bubble": bubble_sort,
    "Insertion": insertion_sort,
    "Selection": selection_sort,
    "Merge": merge_sort,
    "Quick": quick_sort
}

# =======================
# BENCHMARK
# =======================

def ruleaza():
    dimensiuni = [10, 50, 100, 1000, 5000, 10000]
    repetari = 20

    generatoare = {
        "random": lista_random,
        "sortata": lista_sortata,
        "inversa": lista_inversa,
        "aproape_sortata": lista_aproape_sortata,
        "plate": lista_plate
    }

    rezultate = [["tip", "dimensiune", "algoritm", "timp_s", "memorie_kb"]]
    liste_salvate = [["tip", "dimensiune", "lista"]]

    for n in dimensiuni:
        for tip, gen in generatoare.items():
            for r in range(repetari):

                lista = gen(n)

                if r == 0:
                    liste_salvate.append([tip, n, str(lista)])
                for nume, alg in algoritmi.items():

                    if n > 5000 and nume in ["Bubble", "Insertion", "Selection"]:
                        continue

                    copie = lista[:]

                    tracemalloc.start()
                    start = time.perf_counter()

                    if nume in ["Merge", "Quick"]:
                        copie = alg(copie)
                    else:
                        alg(copie)

                    stop = time.perf_counter()
                    current, peak = tracemalloc.get_traced_memory()
                    tracemalloc.stop()

                    timp = stop - start
                    memorie = peak / 1024

                    rezultate.append([tip, n, nume, f"{timp:.6f}", f"{memorie:.2f}"])

    with open("rezultate.csv", "w", newline="") as f:
        csv.writer(f).writerows(rezultate)

    with open("liste.csv", "w", newline="") as f:
        csv.writer(f).writerows(liste_salvate)

    medii_dict = defaultdict(lambda: {"timp": [], "mem": []})

    for row in rezultate[1:]:
        tip, n, alg, timp, mem = row
        cheie = (tip, int(n), alg)
        medii_dict[cheie]["timp"].append(float(timp))
        medii_dict[cheie]["mem"].append(float(mem))

    medii = [["tip", "dimensiune", "algoritm", "timp_mediu_s", "memorie_medie_kb"]]

    for (tip, n, alg), valori in sorted(medii_dict.items()):
        media_timp = sum(valori["timp"]) / len(valori["timp"])
        media_mem = sum(valori["mem"]) / len(valori["mem"])
        medii.append([tip, n, alg, f"{media_timp:.6f}", f"{media_mem:.2f}"])

    with open("medii.csv", "w", newline="") as f:
        csv.writer(f).writerows(medii)

    print("✔ rezultate.csv")
    print("✔ medii.csv")
    print("✔ liste.csv")


if __name__ == "__main__":
    ruleaza()