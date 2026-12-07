# TDACO Exercice 2 : Choix des modules (50 heures) par colonie de fourmis
#
# Ecole d'informatique : 5 modules, chacun avec un nombre de credits c_i et un volume
# horaire h_i. Un visiteur recoit une formation gratuite de 50 heures : il doit choisir
# des modules (non fractionnables) pour maximiser le nombre de credits.
#
# 1) Type : optimisation combinatoire, probleme du sac a dos 0/1 (maximisation).
# 2) Espace de recherche : 2^5 = 32 sous-ensembles de modules (x_i dans {0,1}).
# 3) Formulation :
#        max  sum_i c_i * x_i
#        s.c. sum_i h_i * x_i <= 50,   x_i dans {0, 1}
#
# 4) ACO :
#   a) composantes d'une solution : les modules (chaque module i est une composante)
#   b) distance entre modules i et j :  d(i,j) = | h_i/c_i - h_j/c_j | + 1
#      visibilite eta_ij = 1 / d(i,j)
#      probabilite (1re iteration, fourmi ayant deja le module 1), avec
#      alpha = beta = z0 = 2 :  p_j = tau_1j^alpha * eta_1j^beta / somme
#      Contrainte : la fourmi ne peut ajouter j que si la somme des heures reste <= 50.
#   c) depot : hypothese Q = 20 (valeur de l'exercice 1, non precisee ici) et probleme de
#      MAXIMISATION : delta_tau = Q * V_k, V_k = credits de la solution de la fourmi.

import random

CREDITS = [8, 5, 2, 7, 4]          # c_i (modules 1..5)
HEURES = [24, 20, 30, 40, 12]      # h_i (modules 1..5)
H_MAX = 50                         # volume horaire maximal (formation gratuite)
N = len(CREDITS)
NOMS = ['M{}'.format(i + 1) for i in range(N)]


def distance(i, j):
    """distance entre modules i et j (indices 0-based)"""
    return abs(HEURES[i] / CREDITS[i] - HEURES[j] / CREDITS[j]) + 1


def visibilite(i, j):
    return 1.0 / distance(i, j)


def heures(sol):
    return sum(HEURES[i] for i in sol)


def credits(sol):
    return sum(CREDITS[i] for i in sol)


def solution_faisable(sol):
    return heures(sol) <= H_MAX


# ---------------------------------------------------------------
# Question 4 b) : probabilites apres le module 1
# ---------------------------------------------------------------
def probabilites_apres(depart, tau, alpha, beta):
    """
    Probabilites de choisir chaque module j (j != depart) juste apres 'depart'.
    Renvoie deux versions :
      - sans contrainte (formule seule)
      - avec contrainte d'heures (seuls les modules qui tiennent sont possibles)
    """
    poids = {}
    for j in range(N):
        if j == depart:
            continue
        poids[j] = (tau[depart][j] ** alpha) * (visibilite(depart, j) ** beta)
    total = sum(poids.values())
    sans_contrainte = {j: poids[j] / total for j in poids}

    faisables = {j: w for j, w in poids.items()
                 if solution_faisable([depart, j])}
    total_f = sum(faisables.values())
    avec_contrainte = {j: (faisables[j] / total_f if j in faisables else 0.0)
                       for j in poids}
    return sans_contrainte, avec_contrainte


# ---------------------------------------------------------------
# ACO complete
# ---------------------------------------------------------------
def construire_solution(tau, alpha, beta, rng):
    """une fourmi part d'un module au hasard puis ajoute des modules faisables"""
    depart = rng.randrange(N)
    sol = [depart]
    while True:
        candidats = [j for j in range(N) if j not in sol and solution_faisable(sol + [j])]
        if not candidats:
            break
        poids = {}
        for j in candidats:
            i = sol[-1]
            poids[j] = (tau[i][j] ** alpha) * (visibilite(i, j) ** beta)
        total = sum(poids.values())
        r = rng.random() * total
        cumul = 0.0
        choisi = candidats[-1]
        for j in candidats:
            cumul += poids[j]
            if r <= cumul:
                choisi = j
                break
        sol.append(choisi)
    return sol  # parcours dans l'ordre de choix (utile pour les arcs)


def aco(m=10, t_max=50, alpha=1.0, beta=2.0, rho=0.1, Q=20.0, tau0=1.0, seed=0):
    rng = random.Random(seed)
    tau = [[tau0] * N for _ in range(N)]
    meilleur_sol, meilleure_v = [], 0
    for _ in range(t_max):
        parcours = []
        for _ in range(m):
            p = construire_solution(tau, alpha, beta, rng)
            parcours.append(p)
            if credits(p) > meilleure_v:
                meilleure_v = credits(p)
                meilleur_sol = sorted(p)
        # evaporation
        for i in range(N):
            for j in range(N):
                tau[i][j] *= (1 - rho)
        # depot : delta = Q * credits sur chaque arc consecutif du parcours
        for p in parcours:
            delta = Q * credits(p)
            for a in range(len(p) - 1):
                tau[p[a]][p[a + 1]] += delta
    return meilleur_sol, meilleure_v


def dp_optimum():
    """reference exacte : programmation dynamique"""
    best = [0] * (H_MAX + 1)
    for c, h in zip(CREDITS, HEURES):
        for cap in range(H_MAX, h - 1, -1):
            best[cap] = max(best[cap], best[cap - h] + c)
    return best[H_MAX]


def brute_force():
    meilleur = (0, [])
    for masque in range(1 << N):
        sol = [i for i in range(N) if (masque >> i) & 1]
        if solution_faisable(sol) and credits(sol) > meilleur[0]:
            meilleur = (credits(sol), sol)
    return meilleur


def formater(sol):
    return "{" + ", ".join(NOMS[i] for i in sol) + "}"


if __name__ == "__main__":
    print("=" * 66)
    print("TDACO Exercice 2 : modules de formation (50 h) - ACO")
    print("=" * 66)
    print()

    print("Question 1 : probleme d'optimisation combinatoire, sac a dos 0/1 (maximisation)")
    print("Question 2 : taille de l'espace de recherche = 2^{} = {} sous-ensembles".format(
        N, 2 ** N))
    print("Question 3 : max sum(c_i x_i)  s.c.  sum(h_i x_i) <= {},  x_i dans {{0,1}}".format(H_MAX))
    print()

    print("Modules : credits c = {}, heures h = {}".format(CREDITS, HEURES))
    print()

    print("Distances d(i,j) = |h_i/c_i - h_j/c_j| + 1 depuis M1 :")
    for j in range(1, N):
        print("   d(M1,M{}) = {:.4f}   eta = {:.4f}".format(
            j + 1, distance(0, j), visibilite(0, j)))
    print()

    print("Question 4 b) : fourmi ayant deja M1, alpha = beta = z0 = 2 (tau = 2 partout)")
    sans, avec = probabilites_apres(0, [[2.0] * N for _ in range(N)], 2, 2)
    print("   {:>4} {:>22} {:>26}".format("Module", "sans contrainte", "avec contrainte (<= 50 h)"))
    for j in range(1, N):
        print("   M{:<3} {:>22.4f} {:>26.4f}".format(j + 1, sans[j], avec[j]))
    print("   (M3 : 24 + 30 = 54 h > 50 ; M4 : 24 + 40 = 64 h > 50 : impossibles)")
    print()

    print("Question 4 c) : fourmi prenant M1 puis M2 (solution {M1, M2}) :")
    Q = 20.0
    V = credits([0, 1])
    print("   credits = {} + {} = {}, heures = {} + {} = {} <= 50".format(
        CREDITS[0], CREDITS[1], V, HEURES[0], HEURES[1], heures([0, 1])))
    print("   delta_tau(M1,M2) = Q * V = {} * {} = {}".format(Q, V, Q * V))
    print()

    print("ACO complete (m = 10 fourmis, 50 iterations, alpha = 1, beta = 2, rho = 0.1, Q = 20) :")
    sol, val = aco()
    print("   meilleure solution : {}  credits = {}  heures = {}".format(
        formater(sol), val, heures(sol)))
    print()
    print("Verification : optimum (programmation dynamique) = {} credits".format(dp_optimum()))
    print("Verification : optimum (force brute)            = {} credits {}".format(
        brute_force()[0], formater(brute_force()[1])))
    print()

    # fiabilite de l'ACO : 200 graines
    reussites = sum(1 for s in range(200) if aco(seed=s)[1] == dp_optimum())
    print("Fiabilite de l'ACO : optimum trouve dans {}/200 executions".format(reussites))
