# Exercice 4 : Ordonnancement de maintenance (cedule) - Algorithme Genetique
# 7 unites generatrices, 4 intervalles de temps
# Objectif : maximiser la reserve minimale de puissance sur l'annee

import random

# donnees du probleme
nb_unites = 7
nb_intervalles = 4

# capacite de chaque unite (MW)
capacite = [20, 15, 35, 40, 15, 15, 10]
capacite_totale = sum(capacite)  # 150 MW

# demande par intervalle
demande = [80, 90, 65, 70]

# configurations valides pour chaque unite (4 bits : 1=maintenance, 0=production)
# unites 1 et 2 : 2 intervalles consecutifs
# unites 3-7 : 1 intervalle
configs_valides = [
    [[1,1,0,0], [0,1,1,0], [0,0,1,1]],           # unite 1
    [[1,1,0,0], [0,1,1,0], [0,0,1,1]],           # unite 2
    [[1,0,0,0], [0,1,0,0], [0,0,1,0], [0,0,0,1]], # unite 3
    [[1,0,0,0], [0,1,0,0], [0,0,1,0], [0,0,0,1]], # unite 4
    [[1,0,0,0], [0,1,0,0], [0,0,1,0], [0,0,0,1]], # unite 5
    [[1,0,0,0], [0,1,0,0], [0,0,1,0], [0,0,0,1]], # unite 6
    [[1,0,0,0], [0,1,0,0], [0,0,1,0], [0,0,0,1]], # unite 7
]


def generer_individu():
    """genere un chromosome aleatoire valide"""
    chromosome = []
    for i in range(nb_unites):
        gene = random.choice(configs_valides[i])
        chromosome.append(gene[:])
    return chromosome


def calculer_fitness(chromosome):
    """fitness = reserve minimale sur les 4 intervalles"""
    reserves = []
    for k in range(nb_intervalles):
        p_perdue = 0
        for i in range(nb_unites):
            p_perdue += chromosome[i][k] * capacite[i]
        reserve = capacite_totale - p_perdue - demande[k]
        reserves.append(reserve)
    fitness = min(reserves)
    # penalite si reserve negative
    if fitness < 0:
        fitness = 0
    return fitness


def selection_roulette(pop, fitnesses):
    """selection par loterie (roue biaisee)"""
    total = sum(fitnesses)
    if total == 0:
        return random.choice(pop)
    # probabilites cumulees
    cumul = []
    s = 0
    for f in fitnesses:
        s += f / total
        cumul.append(s)
    r = random.random()
    for i in range(len(cumul)):
        if r <= cumul[i]:
            return [g[:] for g in pop[i]]
    return [g[:] for g in pop[-1]]


def croisement_1point(p1, p2):
    """croisement en 1 point (entre blocs de genes)"""
    point = random.randint(1, nb_unites - 1)
    enfant1 = [g[:] for g in p1[:point]] + [g[:] for g in p2[point:]]
    enfant2 = [g[:] for g in p2[:point]] + [g[:] for g in p1[point:]]
    return enfant1, enfant2


def mutation_inversion(chromosome, pm):
    """mutation par inversion : remplacer le gene d'une unite par une autre config valide"""
    for i in range(nb_unites):
        if random.random() < pm:
            chromosome[i] = random.choice(configs_valides[i])[:]
    return chromosome


def mutation_swap(chromosome, pm):
    """mutation par echange de 2 genes"""
    if random.random() < pm:
        i, j = random.sample(range(nb_unites), 2)
        # on echange seulement si les configs sont compatibles
        if chromosome[i] in configs_valides[j] and chromosome[j] in configs_valides[i]:
            chromosome[i], chromosome[j] = chromosome[j], chromosome[i]
    return chromosome


def algorithme_genetique(taille_pop=50, nb_gen=100, pc=0.8, pm=0.05):
    """AG pour l'ordonnancement de maintenance"""
    # initialisation
    pop = [generer_individu() for _ in range(taille_pop)]

    meilleur = None
    meilleur_fit = -1

    for gen in range(nb_gen):
        # evaluation
        fitnesses = [calculer_fitness(ind) for ind in pop]

        # maj meilleur
        for i in range(taille_pop):
            if fitnesses[i] > meilleur_fit:
                meilleur_fit = fitnesses[i]
                meilleur = [g[:] for g in pop[i]]

        # nouvelle population
        nouvelle_pop = []

        # elitisme : garder le meilleur
        nouvelle_pop.append([g[:] for g in meilleur])

        while len(nouvelle_pop) < taille_pop:
            # selection par roulette
            parent1 = selection_roulette(pop, fitnesses)
            parent2 = selection_roulette(pop, fitnesses)

            # croisement
            if random.random() < pc:
                enfant1, enfant2 = croisement_1point(parent1, parent2)
            else:
                enfant1 = [g[:] for g in parent1]
                enfant2 = [g[:] for g in parent2]

            # mutation par inversion (remplacement de gene)
            enfant1 = mutation_inversion(enfant1, pm)
            enfant2 = mutation_inversion(enfant2, pm)

            # on peut aussi tester la mutation swap
            # enfant1 = mutation_swap(enfant1, pm)
            # enfant2 = mutation_swap(enfant2, pm)

            nouvelle_pop.append(enfant1)
            if len(nouvelle_pop) < taille_pop:
                nouvelle_pop.append(enfant2)

        pop = nouvelle_pop

    return meilleur, meilleur_fit


def afficher_solution(chromosome, fitness):
    """affiche la cedule et les reserves"""
    print("Cedule de maintenance :")
    print("-" * 50)
    for i in range(nb_unites):
        intervalles_maint = [k+1 for k in range(nb_intervalles) if chromosome[i][k] == 1]
        print("  Unite {} ({}MW) : maintenance intervalle(s) {}".format(
            i+1, capacite[i], intervalles_maint))

    print()
    print("Reserves par intervalle :")
    for k in range(nb_intervalles):
        p_perdue = sum(chromosome[i][k] * capacite[i] for i in range(nb_unites))
        reserve = capacite_totale - p_perdue - demande[k]
        print("  Intervalle {} : capacite_dispo={} MW, demande={} MW, reserve={} MW".format(
            k+1, capacite_totale - p_perdue, demande[k], reserve))

    print()
    print("Fitness (reserve minimale) :", fitness)


if __name__ == "__main__":
    print("=" * 50)
    print("Exercice 4 : Ordonnancement de maintenance")
    print("Methode : Algorithme Genetique")
    print("Selection : Roulette (loterie)")
    print("Mutation : Inversion (remplacement de gene)")
    print("=" * 50)
    print()

    random.seed(42)
    sol, fit = algorithme_genetique(taille_pop=50, nb_gen=100, pc=0.8, pm=0.05)

    afficher_solution(sol, fit)

