# Travaux Dirigés & Rendu - Optimisation

**Yassine Lamouchi** — Groupe LSI3 2.1

---

## Structure des fichiers

```
├── ex2.py          # Exercice 2 : Problème de transport (Recherche Tabou)
├── ex3.py          # Exercice 3 : TSP 8 villes (Recuit Simulé + Tabou)
├── ex4.py          # Exercice 4 : Ordonnancement de maintenance (Algorithme Génétique)
└── README.md       # Ce fichier
```

---

## Exercice 2 : Problème de transport

### Enoncé

Une entreprise dispose de 2 dépôts (D1, D2) contenant respectivement 8 et 9 containers.
3 magasins (M1, M2, M3) commandent respectivement 4, 5 et 8 containers.

**Coûts de transport :**

|      | M1 | M2 | M3 | Capacité |
|------|----|----|----|----------|
| D1   | 5  | 3  | 4  | 8        |
| D2   | 6  | 7  | 2  | 9        |
| Dem. | 4  | 5  | 8  |          |

### Méthode

- **Recherche Tabou** avec solution initiale gloutonne (remplissage par coût croissant)
- Voisinage par mouvement 2×2 (déplacement d'1 conteneur entre colonnes)
- Liste tabou de taille 3, 50 itérations max

### Résultat

```
Solution : D1 -> M1=3, M2=5, M3=0
           D2 -> M1=1, M2=0, M3=8
Coût total : 52
```

---

## Exercice 3 : Voyageur de commerce (TSP - 8 villes)

### Enoncé

Problème du voyageur de commerce avec 8 villes. Les distances manquantes (`-` dans le tableau) sont considérées comme très grandes (999).

### Question 1 : Recherche Tabou

- Solution initiale : 1-2-3-4-5-6-7-8-1 (comme demandé dans l'énoncé)
- Voisinage par échange de 2 villes
- Liste tabou de taille 5, 100 itérations

### Question 2 : Recuit Simulé

- 5 paliers de température (T0 = 100)
- Variation empirique de T : refroidissement géométrique (α = 0.5)
- 50 itérations par palier
- Acceptation probabiliste : p = exp(-Δf / T)

### Résultats typiques

Les deux méthodes convergent vers un coût autour de **98**.

---

## Exercice 4 : Ordonnancement de maintenance (Algorithme Génétique)

### Enoncé

On dispose de 7 unités génératrices de puissance électrique. L'année est divisée en 4 intervalles. Chaque unité doit subir une maintenance préventive d'une durée donnée (1 ou 2 intervalles consécutifs).

**Caractéristiques des unités :**

| Unité | Capacité (MW) | Intervalles de maintenance |
|-------|---------------|---------------------------|
| 1     | 20            | 2 (consécutifs)           |
| 2     | 15            | 2 (consécutifs)           |
| 3     | 35            | 1                         |
| 4     | 40            | 1                         |
| 5     | 15            | 1                         |
| 6     | 15            | 1                         |
| 7     | 10            | 1                         |

Capacité totale : 150 MW

**Demande par intervalle :** 80, 90, 65, 70 MW

### Formulation mathématique

**Variables de décision :** Pour chaque unité $i$, un vecteur binaire de 4 bits $g_i = [b_1, b_2, b_3, b_4]$ indiquant les intervalles de maintenance ($b_k = 1$) ou de production ($b_k = 0$).

**Fonction objectif (maximisation) :**

$$\text{Fitness} = \min_{k \in \{1..4\}} \left( \text{Capacité Totale} - \sum_{i=1}^{7} g_i[k] \times C_i - D_k \right)$$

On cherche à **maximiser la réserve minimale** sur l'ensemble des 4 intervalles.

**Contraintes :**
- Chaque unité doit être en maintenance exactement le nombre d'intervalles requis
- Pour les unités 1 et 2, les intervalles de maintenance doivent être consécutifs
- La réserve doit rester positive à chaque intervalle (sinon fitness = 0)

### Méthode

- **Algorithme Génétique** avec codage binaire structuré (blocs de 4 bits par unité)
- **Sélection** : Roulette de loterie (roue biaisée proportionnelle à la fitness)
- **Croisement** : 1-point entre blocs de gènes (Pc = 0.8)
- **Mutation** : Inversion — remplacement du gène d'une unité par une autre configuration valide (Pm = 0.05)
- **Élitisme** : Conservation du meilleur individu
- Population de 50 individus, 100 générations

### Résultat typique

```
Cedule de maintenance :
  Unite 1 (20MW) : maintenance intervalle(s) [1, 2]
  Unite 2 (15MW) : maintenance intervalle(s) [3, 4]
  Unite 3 (35MW) : maintenance intervalle(s) [4]
  Unite 4 (40MW) : maintenance intervalle(s) [3]
  Unite 5 (15MW) : maintenance intervalle(s) [2]
  Unite 6 (15MW) : maintenance intervalle(s) [1]
  Unite 7 (10MW) : maintenance intervalle(s) [1]

Reserves par intervalle :
  Intervalle 1 : 25 MW
  Intervalle 2 : 25 MW
  Intervalle 3 : 30 MW
  Intervalle 4 : 30 MW

Fitness (reserve minimale) : 25
```

---

## Exécution

```bash
python ex2.py
python ex3.py
python ex4.py
```

> **Note :** Le recuit simulé et l'algorithme génétique sont stochastiques, les résultats peuvent varier légèrement à chaque exécution.
