# Travaux Dirigés & Rendu - Optimisation

**Yassine Lamouchi** — Groupe LSI3 2.1

---

## Structure des fichiers

```
├── ex2.py              # Exercice 2 : Problème de transport (Recherche Tabou)
├── ex3.py              # Exercice 3 : TSP 8 villes (Recuit Simulé + Tabou)
├── ex4.py              # Exercice 4 : Ordonnancement de maintenance (Algorithme Génétique)
├── TD4/
│   ├── td4_ex1.py      # TD4 Exercice 1 : Schémas (théorème des schémas de Holland)
│   ├── td4_ex3.py      # TD4 Exercice 3 : PSO, maximiser -x² + 4x sur [-5, 5]
│   └── td4_ex4.py      # TD4 Exercice 4 : Sac à dos par colonie de fourmis (ACO)
├── TDACO/
│   ├── tdaco_ex1.py    # TDACO Exercice 1 : TSP 4 villes par ACO (3 configurations, 3 valeurs de ρ)
│   └── tdaco_ex2.py    # TDACO Exercice 2 : Choix de modules (50 h) par ACO (sac à dos)
├── PSO-function/
│   ├── pso_function.py   # PSO sur la fonction de Rastrigin (n = 5), version corrigée
│   └── ACO_sac_a_dos.py  # ACO pour le sac à dos 0/1, inspiré de ACO_TSP.py
└── README.md       # Ce fichier
```

---

## Exercice 2 : Problème de transport

### Enoncé

Une entreprise dispose de 2 dépôts (D1, D2) contenant respectivement 8 et 9 containers.
3 magasins (M1, M2, M3) commandent respectivement 4, 5 et 8 containers.

**Coûts de transport :**

|      | M1  | M2  | M3  | Capacité |
| ---- | --- | --- | --- | -------- |
| D1   | 5   | 3   | 4   | 8        |
| D2   | 6   | 7   | 2   | 9        |
| Dem. | 4   | 5   | 8   |          |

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
| ----- | ------------- | -------------------------- |
| 1     | 20            | 2 (consécutifs)            |
| 2     | 15            | 2 (consécutifs)            |
| 3     | 35            | 1                          |
| 4     | 40            | 1                          |
| 5     | 15            | 1                          |
| 6     | 15            | 1                          |
| 7     | 10            | 1                          |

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

## TD4

Exercices 1, 3 et 4 du TD (l'exercice 2 n'est pas demandé). Plus le programme Python du sac à dos.

### Exercice 1 : Schémas (théorème de Holland)

Population : 10001 (20), 11100 (10), 00011 (5), 01110 (15). pm = 0.01, pc = 0.1. Adaptation moyenne f̄ = 12.5.

- **a) H1 = 1\*\*\*\*** : instances 10001 et 11100, f(H1) = 15, m = 2.
  - Attendu (sélection seule) : m · f(H)/f̄ = 2 · 15 / 12.5 = **2.4**
  - Borne inférieure avec croisement et mutation : 2.4 · (1 − 0 − 0.01 · 1) = **2.376**
- **b) H2 = 0\*\*10** : seule instance 01110, f(H2) = 15, m = 1, o(H2) = 3, δ(H2) = 4.
  - Attendu (sélection seule) : 1 · 15 / 12.5 = **1.2**
  - Borne inférieure : 1.2 · (1 − 0.1 · 4/4 − 0.01 · 3) = **1.044**

Formule utilisée : m(H, t+1) ≥ m(H, t) · f(H)/f̄ · [1 − pc · δ(H)/(l−1) − pm · o(H)].

### Exercice 3 : PSO

Maximiser f(x) = −x² + 4x sur [−5, 5]. Optimum : x = 2, f = 4.
Paramètres : inertie w = 0.8, accélérations c2 = c3 = 2.

Équations (cours) : v(t+1) = w·v(t) + c·r1·(pbest − x) + c·r2·(gbest − x) ; x(t+1) = x(t) + v(t+1).

- **1 a)** pbest : p1 = 2, p2 = 4, p3 = −1.
- **1 b)** gbest = 2 (particule 1, f = 4).
- **1 c)** Première itération avec r1 = r2 = 0.5 (espérance de U[0,1]) :
  - x1(1) = 2, v1(1) = 0
  - x2(1) = 2, v2(1) = −2
  - x3(1) = 2, v3(1) = 3
  - pbest(1) = (2, 2, 2), gbest(1) = 2

  Les valeurs de r1, r2 sont aléatoires : d'autres tirages donnent d'autres positions intermédiaires.

- **2)** Initialisation : n particules aléatoires, complexité O(n). Algorithme PSO complet dans `TD4/td4_ex3.py`.

### Exercice 4 : Sac à dos par colonie de fourmis

1. Représentation binaire x = (x1, …, xn), xi ∈ {0, 1} : **2^n** solutions candidates.
2. Formulation : max Σ vi·xi sous Σ pi·xi ≤ C, xi ∈ {0, 1}.
3. m fourmis (20 dans le code). Chaque fourmi part d'un objet et ajoute des objets qui tiennent dans le sac, avec une probabilité proportionnelle à τ^α · η^β.
4. Distance entre objets : d(i, j) = |ri − rj| + ε, avec ri = vi / pi. La visibilité est η_ij = 1/d(i, j), comme dans le cours.
5. Algorithme ACO (cours, algorithme 16) : initialisation de τ, construction, évaporation (1 − ρ), dépôt proportionnel à la valeur de la solution.

Le programme vérifie le résultat par programmation dynamique et par force brute (instance d'exemple à 10 objets, C = 80, optimum 450).

## TDACO

Deux exercices résolus par ACO (colonie de fourmis), avec code Python.

### Exercice 1 : Voyageur de commerce à 4 villes

Graphe complet : AB = 6, AC = 5, AD = 8, BC = 4, BD = 4, CD = 5.

Trois circuits distincts existent. L'optimum est **A-B-D-C-A, L = 20**.

Paramètres : q = 20, τ0 = 1, m = 4 fourmis (une par ville de départ), 2 itérations. Règles du cours : η = 1/d, p_ij ∝ τ^α · η^β, évaporation (1 − ρ), dépôt q/L sur chaque arc du circuit.

Hypothèses : ρ lu sur la photo comme 10⁻³, 10⁻², 10⁻¹. Tirages aléatoires avec graine fixe (0) pour l'affichage.

Probabilités de la première transition depuis A (itération 1, τ = 1 partout) :

| Configuration | α   | β   | B     | C     | D     |
| ------------- | --- | --- | ----- | ----- | ----- |
| (a)           | 1   | 1   | 0.339 | 0.407 | 0.254 |
| (b)           | 1   | 5   | 0.268 | 0.668 | 0.064 |
| (c)           | 5   | 1   | 0.339 | 0.407 | 0.254 |

Étude sur 1000 graines (fraction des essais où l'optimum 20 est trouvé en 2 itérations) :

| Config       | ρ = 10⁻³ | ρ = 10⁻² | ρ = 10⁻¹ |
| ------------ | -------- | -------- | -------- |
| (a) α=1, β=1 | 0.940    | 0.940    | 0.940    |
| (b) α=1, β=5 | 0.909    | 0.909    | 0.906    |
| (c) α=5, β=1 | 0.852    | 0.852    | 0.851    |

**Conclusions :**

- **β** (configuration b) renforce la préférence pour les villes proches : la probabilité de choisir C depuis A passe de 0.41 à 0.67, et D tombe à 0.06. La recherche devient plus gloutonne.
- **α** (configuration c) donne plus de poids à la phéromone. Dès la première itération, les circuits déposés guident les suivants, et l'optimum est trouvé moins souvent (0.85 contre 0.94). Un α élevé favorise l'exploitation au détriment de l'exploration.
- **ρ** entre 10⁻³ et 10⁻¹ change peu les résultats sur 2 itérations. L'évaporation ne retire que ρ · τ par itération, alors que le dépôt (≈ 1 par arc) domine. Son effet n'apparaîtrait que sur un plus grand nombre d'itérations.

### Exercice 2 : Choix de modules (formation de 50 heures)

| Module             | M1  | M2  | M3  | M4  | M5  |
| ------------------ | --- | --- | --- | --- | --- |
| Crédits c_i        | 8   | 5   | 2   | 7   | 4   |
| Volume horaire h_i | 24  | 20  | 30  | 40  | 12  |

1. **Type :** optimisation combinatoire, sac à dos 0/1 (maximisation).
2. **Espace de recherche :** 2⁵ = 32 sous-ensembles.
3. **Formulation :** max Σ c_i·x_i sous Σ h_i·x_i ≤ 50, x_i ∈ {0, 1}.
4. **ACO :**
   - a) Composantes d'une solution : les modules.
   - b) Distance d(i, j) = |h_i/c_i − h_j/c_j| + 1, visibilité η = 1/d. Une fourmi ayant déjà M1, avec α = β = z0 = 2 :

     | Module | sans contrainte | avec contrainte (≤ 50 h) |
     | ------ | --------------- | ------------------------ |
     | M2     | 0.1882          | 0.2000                   |
     | M3     | 0.0045          | 0 (54 h)                 |
     | M4     | 0.0546          | 0 (64 h)                 |
     | M5     | 0.7528          | 0.8000                   |

     La contrainte d'heures rend M3 et M4 impossibles : la fourmi ne choisit que parmi les modules qui tiennent dans les 50 heures.

   - c) Solution {M1, M2} : 13 crédits, 44 heures. Dépôt Δτ(M1, M2) = Q · V = 20 · 13 = **260**.

     Hypothèse : Q n'est pas précisé dans l'énoncé de cet exercice, on reprend Q = 20 de l'exercice 1. Pour un problème de maximisation, le dépôt est proportionnel aux crédits, au lieu de q/L du TSP.

Résultats : optimum = 13 crédits, obtenu par {M1, M2} (vérifié par programmation dynamique et force brute). L'ACO (10 fourmis, 50 itérations) le trouve dans 169 exécutions sur 200. Avec la graine 0 utilisée pour l'affichage, elle s'arrête à {M1, M5} = 12 crédits.

## PSO-function

Deux fichiers fournis par l'enseignante (`pso_function.py` et `ACO_TSP.py`), et le travail demandé : coder en Python le même type de solution pour le sac à dos.

### PSO : fonction de Rastrigin (n = 5)

Fonction à minimiser : f(x) = Σ (xᵢ² − 10·cos(2π·xᵢ)) + 10·n. Minimum global : f = 0 en x = (0, …, 0). Bornes : [−5.12, 5.12].

Paramètres : 50 particules, 100 itérations, inertie w décroissant de 0.9 à 0.4, vitesses bornées à [−1, 1], c1 et c2 tirés dans [0, 3].

**Bugs corrigés dans le fichier fourni :**

1. `personal_best_values` n'était jamais mis à jour. Le meilleur global restait celui de l'initialisation. Les valeurs obtenues avec le fichier d'origine étaient 61.14, 38.35 et 31.20 pour trois exécutions.
2. `global_best_position` était une vue numpy sur le tableau des meilleures positions, donc il changeait en cours de route. Il est maintenant copié.
3. Une graine (`np.random.seed`) est fixée pour la reproductibilité.

**Résultats après correction :**

- Exécution de référence (graine 0) : f = 1.9899, avec x ≈ (0, 0, 1, −1, 0). C'est un minimum local : chaque coordonnée entière non nulle ajoute 1.
- Étude sur 30 exécutions : minimum 0.9950, moyenne 4.1125, maximum 7.9597.

Rastrigin est très multimodale, donc le PSO se bloque souvent dans des minima locaux entiers. Un essaim plus grand ou plus d'itérations améliorerait la probabilité d'atteindre 0.

### ACO : sac à dos 0/1

Fichier `ACO_sac_a_dos.py`, organisé comme `ACO_TSP.py` :

| ACO_TSP.py (TSP)                         | ACO_sac_a_dos.py (sac à dos)                                     |
| ---------------------------------------- | ---------------------------------------------------------------- |
| `distance_matrix` (villes)               | `distance_matrix` entre objets : d(i,j) = \|vᵢ/pᵢ − vⱼ/pⱼ\| + 1  |
| `calculer_distance_totale` (à minimiser) | `calculer_valeur_totale` (à maximiser)                           |
| `tour_de_fourmi` (circuit complet)       | `tour_de_fourmi` (objets qui tiennent dans la capacité restante) |
| `calculer_probabilites`                  | idem, avec exclusion des objets trop lourds                      |
| dépôt = 1 / distance                     | dépôt = valeur du sac / somme des valeurs                        |

Instance : 10 objets (comme les 10 villes du TSP), capacité 80. Paramètres : 20 fourmis, 100 itérations, α = 1, β = 2, évaporation 0.5.

**Correction par rapport à `ACO_TSP.py` :** le fichier fourni peut planter. La matrice contient des arêtes `inf` et une fourmi peut se retrouver sans candidat de probabilité non nulle. La somme vaut alors 0, ce qui produit un NaN puis un `None`. Dans la version sac à dos, les candidats trop lourds sont exclus avant le tirage.

**Résultats :**

- Solution : objets {1, 2, 4, 7, 8, 9}, poids 80/80, valeur 450.
- Optimum (programmation dynamique) : 450.
- Optimum trouvé dans 50 exécutions sur 50.

## Exécution

```bash
python ex2.py
python ex3.py
python ex4.py
python TD4/td4_ex1.py
python TD4/td4_ex3.py
python TD4/td4_ex4.py
python TDACO/tdaco_ex1.py
python TDACO/tdaco_ex2.py
python PSO-function/pso_function.py
python PSO-function/ACO_sac_a_dos.py
```

> **Note :** Le recuit simulé et l'algorithme génétique sont stochastiques, les résultats peuvent varier légèrement à chaque exécution.
