# PSO-function : optimisation de la fonction de Rastrigin (n = 5) par PSO
#
# Base : pso_function.py fourni par l'enseignante.
# Corrections apportees :
#   1) personal_best_values n'etait jamais mis a jour : le meilleur global restait
#      celui de l'initialisation. Le meilleur personnel est maintenant mis a jour
#      avec sa valeur (personal_best_values[i]).
#   2) global_best_position etait une vue numpy sur personal_best_positions : il
#      est maintenant copie, pour ne pas changer en cours de route.
#   3) graine fixee (np.random.seed) pour rendre les resultats reproductibles.
#
# Equations PSO (cours) :
#   v_i <- w * v_i + c1 * r1 * (pbest_i - x_i) + c2 * r2 * (gbest - x_i)
#   x_i <- x_i + v_i
#   w decroit lineairement de w_max a w_min au fil des iterations.

import numpy as np


def objective_function(x):
    """fonction de Rastrigin : minimum global 0 en x = (0, ..., 0)"""
    n = len(x)
    return np.sum(x ** 2 - 10 * np.cos(2 * np.pi * x)) + 10 * n


def pso(num_particles, num_iterations, inertia_weight_min, inertia_weight_max,
        cognitive_coeff, social_coeff, position_min, position_max,
        velocity_min, velocity_max, n):
    # initialisation aleatoire des positions et vitesses dans les bornes
    particles_position = np.random.uniform(position_min, position_max, size=(num_particles, n))
    particles_velocity = np.random.uniform(velocity_min, velocity_max, size=(num_particles, n))

    # meilleurs personnels : positions et valeurs
    personal_best_positions = particles_position.copy()
    personal_best_values = np.array([objective_function(p) for p in particles_position])

    # meilleur global (copie, et non vue)
    global_best_index = np.argmin(personal_best_values)
    global_best_position = personal_best_positions[global_best_index, :].copy()

    for iteration in range(num_iterations):
        # inertie decroissante
        inertia_weight = inertia_weight_min + (inertia_weight_max - inertia_weight_min) * (iteration / num_iterations)

        for i in range(num_particles):
            r1, r2 = np.random.rand(), np.random.rand()

            # mise a jour de la vitesse
            new_velocity = (inertia_weight * particles_velocity[i, :]
                            + cognitive_coeff * r1 * (personal_best_positions[i, :] - particles_position[i, :])
                            + social_coeff * r2 * (global_best_position - particles_position[i, :]))
            particles_velocity[i, :] = np.clip(new_velocity, velocity_min, velocity_max)

            # mise a jour de la position
            particles_position[i, :] = np.clip(particles_position[i, :] + particles_velocity[i, :],
                                               position_min, position_max)

            # mise a jour du meilleur personnel (position ET valeur)
            current_value = objective_function(particles_position[i, :])
            if current_value < personal_best_values[i]:
                personal_best_values[i] = current_value
                personal_best_positions[i, :] = particles_position[i, :]

        # mise a jour du meilleur global
        global_best_index = np.argmin(personal_best_values)
        global_best_position = personal_best_positions[global_best_index, :].copy()

    best_solution = global_best_position
    best_value = objective_function(best_solution)
    return best_solution, best_value


if __name__ == "__main__":
    # parametres de l'algorithme PSO
    num_particles = 50
    num_iterations = 100
    inertia_weight_min = 0.4
    inertia_weight_max = 0.9
    position_min, position_max = -5.12, 5.12
    velocity_min, velocity_max = -1.0, 1.0
    n = 5

    np.random.seed(0)
    # coefficients d'acceleration tires au hasard dans [0, 3] (comme dans le fichier fourni)
    cognitive_coeff = np.random.uniform(0, 3)
    social_coeff = np.random.uniform(0, 3)

    best_solution, best_value = pso(num_particles, num_iterations, inertia_weight_min, inertia_weight_max,
                                    cognitive_coeff, social_coeff, position_min, position_max,
                                    velocity_min, velocity_max, n)

    print("c1 (cognitive) = {:.4f}, c2 (sociale) = {:.4f}".format(cognitive_coeff, social_coeff))
    print("Meilleure solution trouvee :", best_solution)
    print("Meilleure valeur trouvee :", best_value)

    # etude sur 30 executions (graines differentes, memes coefficients)
    valeurs = []
    for s in range(30):
        np.random.seed(s)
        _, v = pso(num_particles, num_iterations, inertia_weight_min, inertia_weight_max,
                   cognitive_coeff, social_coeff, position_min, position_max,
                   velocity_min, velocity_max, n)
        valeurs.append(v)
    print()
    print("Etude sur 30 executions : min = {:.4f}, moyenne = {:.4f}, max = {:.4f}".format(
        min(valeurs), np.mean(valeurs), max(valeurs)))
    print("(optimum theorique : f = 0 en x = (0, 0, 0, 0, 0))")
