# TD4 Exercice 3 : Optimisation par essaim de particules (PSO)

import random

W = 0.8        # inertie
C_COG = 2      # acceleration cognitive (c2 dans le sujet)
C_SOC = 2      # acceleration sociale   (c3 dans le sujet)
BORNE_MIN = -5
BORNE_MAX = 5


def f(x):
    """fonction objectif a MAXIMISER"""
    return -x * x + 4 * x


def borner(x):
    """ramene la position dans l'intervalle [-5, 5]"""
    return max(BORNE_MIN, min(BORNE_MAX, x))


# ---------------------------------------------------------------
# Question 1 : premiere iteration avec les 3 particules donnees
# ---------------------------------------------------------------
def question_1(r1=0.5, r2=0.5):
    """
    x1=2, x2=4, x3=-1 ; v1=v2=v3=0
    r1, r2 : nombres aleatoires U[0,1] (fixes ici pour avoir un resultat
             reproductible ; prendre 0.5 = esperance de U[0,1])
    """
    x = [2.0, 4.0, -1.0]
    v = [0.0, 0.0, 0.0]

    # a) meilleure position de chaque particule (a l'initialisation : pbest_i = x_i)
    pbest = x[:]
    print("a) pbest initiaux :")
    for i in range(3):
        print("   pbest{} = {}   f = {}".format(i + 1, pbest[i], f(pbest[i])))

    # b) meilleure position globale
    idx = max(range(3), key=lambda i: f(pbest[i]))
    gbest = pbest[idx]
    print("b) gbest = {}  (f = {})  trouve par la particule {}".format(
        gbest, f(gbest), idx + 1))
    print()

    # c) premiere iteration
    print("c) premiere iteration (r1 = {}, r2 = {}) :".format(r1, r2))
    v_new = []
    x_new = []
    for i in range(3):
        vi = (W * v[i]
              + C_COG * r1 * (pbest[i] - x[i])
              + C_SOC * r2 * (gbest - x[i]))
        xi = borner(x[i] + vi)
        v_new.append(vi)
        x_new.append(xi)

    pbest_new = pbest[:]
    for i in range(3):
        if f(x_new[i]) > f(pbest_new[i]):
            pbest_new[i] = x_new[i]
    idx = max(range(3), key=lambda i: f(pbest_new[i]))
    gbest_new = pbest_new[idx]

    for i in range(3):
        print("   particule {} : v{}(1) = {:.4f}   x{}(1) = {:.4f}   f = {:.4f}".format(
            i + 1, i + 1, v_new[i], i + 1, x_new[i], f(x_new[i])))
    for i in range(3):
        print("   pbest{}(1) = {}   f = {}".format(i + 1, pbest_new[i], f(pbest_new[i])))
    print("   gbest(1) = {}   f = {}".format(gbest_new, f(gbest_new)))
    print()
    return x_new, v_new, pbest_new, gbest_new


# ---------------------------------------------------------------
# Question 2 : algorithme general
# ---------------------------------------------------------------
def initialiser_essaim(n):
    """
    a) genere n particules aleatoires (positions et vitesses) et calcule
       pbest_i et gbest.
    Complexite : O(n) (n tirages + n evaluations + 1 recherche du max).
    """
    vmax = (BORNE_MAX - BORNE_MIN) * 0.2
    x = [random.uniform(BORNE_MIN, BORNE_MAX) for _ in range(n)]
    v = [random.uniform(-vmax, vmax) for _ in range(n)]
    pbest = x[:]
    idx = max(range(n), key=lambda i: f(pbest[i]))
    gbest = pbest[idx]
    return x, v, pbest, gbest


def pso(n=20, nb_iter=100, seed=None):
    """c) algorithme PSO integral pour max f(x) sur [-5, 5]"""
    if seed is not None:
        random.seed(seed)

    x, v, pbest, gbest = initialiser_essaim(n)

    for t in range(nb_iter):
        for i in range(n):
            r1 = random.random()
            r2 = random.random()
            v[i] = (W * v[i]
                    + C_COG * r1 * (pbest[i] - x[i])
                    + C_SOC * r2 * (gbest - x[i]))
            x[i] = borner(x[i] + v[i])

            # mise a jour de la memoire personnelle
            if f(x[i]) > f(pbest[i]):
                pbest[i] = x[i]

        # mise a jour de la memoire de l'essaim
        meilleur = max(range(n), key=lambda i: f(pbest[i]))
        if f(pbest[meilleur]) > f(gbest):
            gbest = pbest[meilleur]

        if (t + 1) % 10 == 0:
            print("  iteration {:3d} : gbest = {:.6f}  f(gbest) = {:.6f}".format(
                t + 1, gbest, f(gbest)))

    return gbest, f(gbest)


if __name__ == "__main__":
    print("=" * 60)
    print("TD4 Exercice 3 : PSO - maximiser f(x) = -x^2 + 4x sur [-5, 5]")
    print("w = {}, c2 = c3 = {}".format(W, C_COG))
    print("=" * 60)
    print()

    print("--- Question 1 : 3 particules ---")
    question_1(r1=0.5, r2=0.5)

    print("--- Question 2 : PSO avec n particules ---")
    print("Essaim de 20 particules, 100 iterations")
    best_x, best_f = pso(n=20, nb_iter=100, seed=42)
    print()
    print("Solution trouvee : x = {:.6f}  f(x) = {:.6f}".format(best_x, best_f))
    print("Optimum theorique : x = 2, f(x) = 4")
