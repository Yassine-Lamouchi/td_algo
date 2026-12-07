# TD4 Exercice 4 : Probleme du sac a dos par Colonie de Fourmis (ACO)

import random

# ---------------------------------------------------------------
# Donnees (instance d'exemple : a remplacer par les donnees du TD si besoin)
# ---------------------------------------------------------------
valeurs = [60, 100, 120, 80, 110, 40, 70, 90, 50, 30]   # vi
poids   = [10, 20, 30, 15, 25, 12, 8, 18, 9, 7]          # pi
C = 80                                                   # capacite du sac
n = len(valeurs)

# ---------------------------------------------------------------
# Parametres ACO
# ---------------------------------------------------------------
M = 20          # nombre de fourmis
T_MAX = 100     # nombre d'iterations (critere d'arret)
ALPHA = 1.0     # importance de la pheromone
BETA = 2.0      # importance de la visibilite
RHO = 0.1       # taux d'evaporation
Q = 1.0         # quantite de pheromone deposee
EPS = 0.01      # evite la division par zero si ri = rj


def ratio(i):
    return valeurs[i] / poids[i]


# distance et visibilite entre objets
distance = [[abs(ratio(i) - ratio(j)) + EPS for j in range(n)] for i in range(n)]
visibilite = [[1.0 / distance[i][j] if i != j else 0.0 for j in range(n)] for i in range(n)]


def valeur(sac):
    return sum(valeurs[i] for i in sac)


def poids_total(sac):
    return sum(poids[i] for i in sac)


def construire_solution(tau):
    """
    Une fourmi part d'un objet au hasard et ajoute successivement un objet
    j (non encore choisi, et qui tient dans le sac) avec la probabilite
        p_ij = tau_ij^alpha * eta_ij^beta / somme
    Elle s'arrete quand plus aucun objet ne tient.
    """
    candidats_depart = [i for i in range(n) if poids[i] <= C]
    if not candidats_depart:
        return []
    i = random.choice(candidats_depart)
    sac = [i]
    poids_courant = poids[i]

    while True:
        possibles = [j for j in range(n)
                     if j not in sac and poids_courant + poids[j] <= C]
        if not possibles:
            break
        poids_proba = [(tau[i][j] ** ALPHA) * (visibilite[i][j] ** BETA) for j in possibles]
        total = sum(poids_proba)
        r = random.random() * total
        cumul = 0.0
        choix = possibles[-1]
        for j, w in zip(possibles, poids_proba):
            cumul += w
            if r <= cumul:
                choix = j
                break
        sac.append(choix)
        poids_courant += poids[choix]
        i = choix
    return sac


def aco_sac_a_dos(m=M, t_max=T_MAX, verbose=True):
    # initialisation de la pheromone
    tau = [[1.0 for _ in range(n)] for _ in range(n)]

    meilleur_sac = []
    meilleure_val = 0

    for t in range(t_max):
        solutions = []
        # chaque fourmi construit une solution
        for _ in range(m):
            sac = construire_solution(tau)
            solutions.append(sac)
            if valeur(sac) > meilleure_val:
                meilleure_val = valeur(sac)
                meilleur_sac = sac[:]

        # evaporation
        for i in range(n):
            for j in range(n):
                tau[i][j] *= (1 - RHO)

        # depot de pheromone par chaque fourmi (sur les arcs de son trajet)
        somme_val = sum(valeurs)
        for sac in solutions:
            if len(sac) < 2:
                continue
            delta = Q * valeur(sac) / somme_val
            for a in range(len(sac) - 1):
                i, j = sac[a], sac[a + 1]
                tau[i][j] += delta
                tau[j][i] += delta

        if verbose and (t + 1) % 20 == 0:
            print("  iteration {:3d} : meilleure valeur = {}".format(t + 1, meilleure_val))

    return sorted(meilleur_sac), meilleure_val


def solution_optimale_dp():
    """programmation dynamique : reference exacte pour verifier ACO"""
    best = [0] * (C + 1)
    for k in range(n):
        for c in range(C, poids[k] - 1, -1):
            best[c] = max(best[c], best[c - poids[k]] + valeurs[k])
    return best[C]


def solution_brute_force():
    """teste les 2^n solutions binaires (question 1) : utilisable seulement pour petit n"""
    meilleure = 0
    for masque in range(1 << n):
        sac = [i for i in range(n) if (masque >> i) & 1]
        if poids_total(sac) <= C:
            meilleure = max(meilleure, valeur(sac))
    return meilleure


if __name__ == "__main__":
    print("=" * 60)
    print("TD4 Exercice 4 : Sac a dos - Colonie de fourmis (ACO)")
    print("n = {} objets, capacite C = {}".format(n, C))
    print("fourmis m = {}, iterations = {}, alpha = {}, beta = {}, rho = {}".format(
        M, T_MAX, ALPHA, BETA, RHO))
    print("=" * 60)
    print()

    print("Question 1 : nombre de solutions binaires candidates = 2^{} = {}".format(n, 2 ** n))
    print()

    random.seed(42)
    sac, val = aco_sac_a_dos()

    print()
    print("Meilleure solution ACO : objets {}".format([i + 1 for i in sac]))
    print("  poids total = {} / {}".format(poids_total(sac), C))
    print("  valeur totale = {}".format(val))

    opt_dp = solution_optimale_dp()
    opt_bf = solution_brute_force()
    print()
    print("Verification : optimum (programmation dynamique) = {}".format(opt_dp))
    print("Verification : optimum (force brute 2^n)        = {}".format(opt_bf))
    print("Ecart ACO / optimum = {:.2f} %".format(100 * (opt_dp - val) / opt_dp))
