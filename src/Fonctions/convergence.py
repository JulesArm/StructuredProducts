import numpy as np
import matplotlib.pyplot as plt


def convergence(p, calculer_prix_pour_N, liste_N,seed):

    liste_prix = []
    liste_SE = []

    for N in liste_N:

        Prix, SE, IC_min, IC_max = calculer_prix_pour_N(p, N, seed)

        liste_prix.append(Prix)
        liste_SE.append(SE)

        print(
            f"N = {N:>7} | Prix = {Prix:.4f} € | "
            f"SE = {SE:.4f} € | "
            f"IC 95 % = [{IC_min:.4f} ; {IC_max:.4f}]"
        )

    plt.figure(figsize=(10, 6))

    plt.errorbar(
        liste_N,
        liste_prix,
        yerr=1.96 * np.array(liste_SE),
        fmt='o-',
        capsize=4
    )

    plt.xscale('log')
    plt.xlabel("Nombre de simulations")
    plt.ylabel("Prix (€)")
    plt.title("Convergence Monte-Carlo")
    plt.grid(True)

    plt.show()

    return liste_N, liste_prix, liste_SE