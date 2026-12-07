# TDACO Exercice 1 : Voyageur de commerce a 4 villes par colonie de fourmis
#
# Graphe complet A, B, C, D :
#   AB=6, AC=5, AD=8, BC=4, BD=4, CD=5
#
# Regles (cours, Ant Colony System / application au PTS) :
#   - visibilite eta_ij = 1 / d_ij
#   - transition : p_ij = tau_ij^alpha * eta_ij^beta / somme sur les villes non visitees
#   - evaporation : tau_ij <- (1 - rho) * tau_ij
#   - depot : chaque fourmi k ajoute delta = q / L_k sur les arcs de son circuit
#
# Hypotheses (non precisees dans l'enonce) :
#   - m = 4 fourmis, une par ville de depart (A, B, C, D)
#   - rho lu sur la photo : 10^-3, 10^-2, 10^-1
#   - tirages aleatoires avec graine fixe (seed = 0) pour l'affichage des deux iterations

import random
from itertools import permutations

VILLES = ['A', 'B', 'C', 'D']
N = len(VILLES)

# matrice des distances
D = [[0] * N for _ in range(N)]
for a, b, dist in [('A', 'B', 6), ('A', 'C', 5), ('A', 'D', 8),
                   ('B', 'C', 4), ('B', 'D', 4), ('C', 'D', 5)]:
    i, j = VILLES.index(a), VILLES.index(b)
    D[i][j] = D[j][i] = dist

# les 3 configurations de l'enonce
CONFIGS = [
    {'nom': '(a)', 'q': 20, 'alpha': 1, 'beta': 1, 'tau0': 1},
    {'nom': '(b)', 'q': 20, 'alpha': 1, 'beta': 5, 'tau0': 1},
    {'nom': '(c)', 'q': 20, 'alpha': 5, 'beta': 1, 'tau0': 1},
]
RHOS = [1e-3, 1e-2, 1e-1]


def probabilites(i, non_visitees, tau, alpha, beta):
    """probabilite de passer de la ville i a chaque ville non visitee j"""
    poids = {j: (tau[i][j] ** alpha) * ((1.0 / D[i][j]) ** beta) for j in non_visitees}
    total = sum(poids.values())
    return {j: poids[j] / total for j in non_visitees}


def construire_circuit(depart, tau, alpha, beta, rng, trace=None):
    """une fourmi construit un circuit complet, en revenant a la ville de depart"""
    circuit = [depart]
    non_visitees = set(range(N)) - {depart}
    while non_visitees:
        i = circuit[-1]
        p = probabilites(i, sorted(non_visitees), tau, alpha, beta)
        if trace is not None:
            trace.append((VILLES[i], {VILLES[j]: p[j] for j in p}))
        r = rng.random()
        cumul = 0.0
        choisi = max(p)  # securite contre les erreurs d'arrondi
        for j in sorted(p):
            cumul += p[j]
            if r <= cumul:
                choisi = j
                break
        circuit.append(choisi)
        non_visitees.remove(choisi)
    circuit.append(depart)
    return circuit


def longueur(circuit):
    return sum(D[circuit[k]][circuit[k + 1]] for k in range(len(circuit) - 1))


def chaine(circuit):
    return '-'.join(VILLES[v] for v in circuit)


def executer(config, rho, nb_iter=2, seed=0, verbose=False):
    rng = random.Random(seed)
    tau = [[config['tau0']] * N for _ in range(N)]
    meilleur = None
    meilleure_L = float('inf')

    for it in range(1, nb_iter + 1):
        circuits = []
        if verbose:
            print("  Iteration {} :".format(it))
        for k in range(N):  # une fourmi par ville de depart
            trace = [] if verbose else None
            c = construire_circuit(k, tau, config['alpha'], config['beta'], rng, trace)
            circuits.append(c)
            L = longueur(c)
            if verbose:
                print("    fourmi {} : {}  L = {}".format(VILLES[k], chaine(c), L))
                for ville, p in trace:
                    detail = ", ".join("{}: {:.4f}".format(v, pr) for v, pr in sorted(p.items()))
                    print("       depuis {} -> {}".format(ville, detail))
            if L < meilleure_L:
                meilleure_L = L
                meilleur = c

        # evaporation puis depot
        for i in range(N):
            for j in range(N):
                tau[i][j] *= (1 - rho)
        for c in circuits:
            delta = config['q'] / longueur(c)
            for k in range(len(c) - 1):
                i, j = c[k], c[k + 1]
                tau[i][j] += delta
                tau[j][i] += delta

        if verbose:
            print("    tau apres iteration {} :".format(it))
            for i in range(N):
                print("      " + "  ".join("{:10.6f}".format(tau[i][j]) for j in range(N)))
    return meilleur, meilleure_L, tau


def tous_les_circuits():
    """reference : les circuits distincts (3 pour 4 villes)"""
    resultats = {}
    for perm in permutations(range(1, N)):
        c = [0] + list(perm) + [0]
        if perm[0] < perm[-1]:  # un circuit et son inverse sont equivalents
            resultats[chaine(c)] = longueur(c)
    return resultats


if __name__ == "__main__":
    print("=" * 66)
    print("TDACO Exercice 1 : ACO sur 4 villes (A, B, C, D)")
    print("q = 20, tau0 = 1, graine = 0, 2 iterations, m = 4 fourmis")
    print("=" * 66)
    print()

    print("Tous les circuits possibles (reference) :")
    for nom, L in sorted(tous_les_circuits().items(), key=lambda x: x[1]):
        print("   {}  L = {}".format(nom, L))
    print()

    for config in CONFIGS:
        print("-" * 66)
        print("Configuration {} : alpha = {}, beta = {}".format(
            config['nom'], config['alpha'], config['beta']))
        print("-" * 66)
        for rho in RHOS:
            print("  rho = {}".format(rho))
            meilleur, L, _ = executer(config, rho, verbose=True)
            print("    meilleur circuit apres 2 iterations : {}  L = {}".format(
                chaine(meilleur), L))
            print()

    # ---------------------------------------------------------------
    # Conclusions : etude sur 1000 graines pour voir les tendances
    # ---------------------------------------------------------------
    print("=" * 66)
    print("Etude statistique (1000 graines, 2 iterations) :")
    print("  p(opt) = part des essais ou le circuit optimal (L = 20) est trouve")
    print("=" * 66)
    print("{:>6} {:>8} {:>8} {:>8} {:>8}".format("config", "rho", "p(opt)", "L moyen", "tau max"))
    for config in CONFIGS:
        for rho in RHOS:
            succes = 0
            somme_L = 0
            tau_max = 0
            for s in range(1000):
                _, L, tau = executer(config, rho, seed=s)
                somme_L += L
                succes += (L == 20)
                tau_max = max(tau_max, max(max(r) for r in tau))
            print("{:>6} {:>8} {:>8.3f} {:>8.2f} {:>8.4f}".format(
                config['nom'], rho, succes / 1000, somme_L / 1000, tau_max))
