# TD4 Exercice 1 : Algorithmes genetiques - theoreme des schemas

pm = 0.01
pc = 0.1

# population generation 0 : (chaine, adaptation)
population = [
    ("10001", 20),
    ("11100", 10),
    ("00011", 5),
    ("01110", 15),
]


def est_instance(chaine, schema):
    """vrai si la chaine est une instance du schema (* = joker)"""
    return all(s == '*' or s == c for s, c in zip(schema, chaine))


def instances(schema):
    """liste des (chaine, adaptation) qui sont instances du schema"""
    return [(c, f) for c, f in population if est_instance(c, schema)]


def adaptation_moyenne_population():
    return sum(f for _, f in population) / len(population)


def analyser_schema(nom, schema):
    """calcule m, f(H), o(H), delta(H) puis les nombres attendus"""
    l = len(schema)
    inst = instances(schema)
    m = len(inst)
    f_H = sum(f for _, f in inst) / m if m > 0 else 0
    f_moy = adaptation_moyenne_population()

    positions_fixes = [k for k, s in enumerate(schema) if s != '*']
    o = len(positions_fixes)
    delta = positions_fixes[-1] - positions_fixes[0] if o > 1 else 0

    # 1) selection seule
    attendu_sel = m * f_H / f_moy

    # 2) borne inferieure avec croisement et mutation
    facteur = 1 - pc * delta / (l - 1) - pm * o
    borne_inf = attendu_sel * facteur

    print("Schema {} = {}".format(nom, schema))
    print("  instances          : {}".format([c for c, _ in inst]))
    print("  m(H,0)             : {}".format(m))
    print("  f(H)               : {}".format(f_H))
    print("  f moyen population : {}".format(f_moy))
    print("  ordre o(H)         : {}".format(o))
    print("  longueur utile d(H): {}".format(delta))
    print("  attendu (selection): m * f(H)/f_moy = {:.3f}".format(attendu_sel))
    print("  facteur [1 - pc*d/(l-1) - pm*o] = {:.4f}".format(facteur))
    print("  borne inf. (generation 1) = {:.3f}".format(borne_inf))
    print()
    return attendu_sel, borne_inf


if __name__ == "__main__":
    print("=" * 50)
    print("TD4 Exercice 1 : Schemas (theoreme de Holland)")
    print("pm = {}, pc = {}".format(pm, pc))
    print("=" * 50)
    print()

    print("--- a) Schema H1 = 1**** ---")
    analyser_schema("H1", "1****")

    print("--- b) Schema H2 = 0**10 ---")
    analyser_schema("H2", "0**10")
