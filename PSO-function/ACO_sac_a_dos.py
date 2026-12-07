# ACO sac a dos : colonie de fourmis pour le probleme du sac a dos 0/1
#
# Inspire de ACO_TSP.py (meme organisation des fonctions) :
#   distance_matrix  -> distance entre objets d(i,j) = |v_i/p_i - v_j/p_j| + 1
#   calculer_distance_totale -> valeur totale du sac (maximisation)
#   tour_de_fourmi   -> une fourmi choisit des objets qui tiennent dans le sac
#   calculer_probabilites -> p_ij ~ tau_ij^alpha * (1/d_ij)^beta
#   mettre_a_jour_pheromones -> evaporation puis depot proportionnel a la valeur
#
# Differences avec le TSP (a noter) :
#   - un objet n'est pas une ville : une fourmi s'arrete quand plus aucun objet ne tient
#     dans la capacite restante (pas de retour au depart, pas de "circuit")
#   - probleme de MAXIMISATION : le depot est proportionnel a la valeur, pas a 1/distance
#   - les candidats infaisables sont exclus AVANT le tirage. Dans ACO_TSP.py, une arete
#     "inf" peut donner une probabilite nulle partout et provoquer un NaN : ici ce cas
#     ne peut pas arriver, car il y a toujours au moins un candidat ou une fin de parcours.
#
# Instance : 10 objets (comme les 10 villes de ACO_TSP.py), capacite 80.
# Verification : programmation dynamique (optimum exact).

import random
import numpy as np

# ---------------------------------------------------------------
# Donnees du probleme
# ---------------------------------------------------------------
valeurs = [60, 100, 120, 80, 110, 40, 70, 90, 50, 30]   # v_i
poids = [10, 20, 30, 15, 25, 12, 8, 18, 9, 7]           # p_i
capacite = 80                                            # C
n = len(valeurs)

# matrice des distances entre objets : d(i,j) = |v_i/p_i - v_j/p_j| + 1
rapports = [valeurs[i] / poids[i] for i in range(n)]
distance_matrix = [[abs(rapports[i] - rapports[j]) + 1 for j in range(n)] for i in range(n)]

# matrice des pheromones sur les aretes entre objets (meme initialisation que ACO_TSP.py)
pheromone_matrix = np.ones((n, n)) / 10

# parametres de l'ACO
num_ants = 20
taux_evaporation = 0.5     # fraction de phéromone conservee a chaque iteration (cf. ACO_TSP.py)
depot_pheromones = 1.0
alpha = 1.0
beta = 2.0


def calculer_valeur_totale(chemin):
    """valeur totale des objets du sac (a maximiser)"""
    return sum(valeurs[i] for i in chemin)


def calculer_poids_total(chemin):
    return sum(poids[i] for i in chemin)


def calculer_probabilites(ville_actuelle, visite, poids_restant):
    """
    probabilites de choisir le prochain objet, parmi ceux qui :
      - ne sont pas encore dans le sac
      - tiennent dans la capacite restante
    """
    candidats = [j for j in range(n) if j not in visite and poids[j] <= poids_restant]
    if not candidats:
        return []

    probabilites = []
    for j in candidats:
        pheromone = pheromone_matrix[ville_actuelle][j]
        probabilite = (pheromone ** alpha) * ((1 / distance_matrix[ville_actuelle][j]) ** beta)
        probabilites.append((j, probabilite))

    total_prob = sum(prob for _, prob in probabilites)
    return [(j, prob / total_prob) for j, prob in probabilites]


def choisir_prochaine_ville(probabilites):
    """tirage par roulette ; renvoie le dernier candidat en cas d'erreur d'arrondi"""
    rand = random.random()
    prob_cumulative = 0.0
    for j, prob in probabilites:
        prob_cumulative += prob
        if rand <= prob_cumulative:
            return j
    return probabilites[-1][0]


def tour_de_fourmi():
    """une fourmi construit un sac : premier objet au hasard, puis objets qui tiennent"""
    candidats_depart = [i for i in range(n) if poids[i] <= capacite]
    if not candidats_depart:
        return []
    ville_depart = random.choice(candidats_depart)
    visite = {ville_depart}
    chemin = [ville_depart]
    poids_restant = capacite - poids[ville_depart]

    while True:
        probabilites = calculer_probabilites(chemin[-1], visite, poids_restant)
        if not probabilites:
            break
        prochain = choisir_prochaine_ville(probabilites)
        visite.add(prochain)
        chemin.append(prochain)
        poids_restant -= poids[prochain]

    return chemin


def mettre_a_jour_pheromones(chemins):
    """evaporation, puis depot de phéromone proportionnel a la valeur du sac"""
    global pheromone_matrix
    pheromone_matrix *= taux_evaporation

    somme_valeurs = sum(valeurs)
    for chemin in chemins:
        if len(chemin) < 2:
            continue
        depot = depot_pheromones * calculer_valeur_totale(chemin) / somme_valeurs
        for i in range(len(chemin) - 1):
            pheromone_matrix[chemin[i]][chemin[i + 1]] += depot


def colonie_de_fourmis(nb_fourmis, nb_iterations):
    """boucle principale de l'ACO : retourne le meilleur sac trouve"""
    global pheromone_matrix
    meilleur_chemin = []
    meilleure_valeur = 0

    for iteration in range(nb_iterations):
        chemins_fourmis = [tour_de_fourmi() for _ in range(nb_fourmis)]
        mettre_a_jour_pheromones(chemins_fourmis)

        meilleur_chemin_actuel = max(chemins_fourmis, key=calculer_valeur_totale)
        valeur_actuelle = calculer_valeur_totale(meilleur_chemin_actuel)
        if valeur_actuelle > meilleure_valeur:
            meilleur_chemin = meilleur_chemin_actuel
            meilleure_valeur = valeur_actuelle

    return meilleur_chemin


def solution_optimale_dp():
    """reference exacte par programmation dynamique"""
    best = [0] * (capacite + 1)
    for k in range(n):
        for c in range(capacite, poids[k] - 1, -1):
            best[c] = max(best[c], best[c - poids[k]] + valeurs[k])
    return best[capacite]


if __name__ == "__main__":
    nb_iterations_aco = 100

    random.seed(0)
    np.random.seed(0)
    pheromone_matrix = np.ones((n, n)) / 10  # reinitialisation avant l'execution
    chemin_final = colonie_de_fourmis(num_ants, nb_iterations_aco)

    print("Objets choisis (indices 1..{}) :".format(n), sorted(i + 1 for i in chemin_final))
    print("Poids total :", calculer_poids_total(chemin_final), "/", capacite)
    print("Valeur totale :", calculer_valeur_totale(chemin_final))
    print("Optimum (programmation dynamique) :", solution_optimale_dp())

    # fiabilite : 50 executions avec graines differentes
    succes = 0
    optimum = solution_optimale_dp()
    for s in range(50):
        random.seed(s)
        np.random.seed(s)
        pheromone_matrix = np.ones((n, n)) / 10
        if calculer_valeur_totale(colonie_de_fourmis(num_ants, nb_iterations_aco)) == optimum:
            succes += 1
    print("Optimum trouve dans {}/50 executions".format(succes))
