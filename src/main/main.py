from Fonctions.prix import calculer_prix_pour_N
from Fonctions.convergence import convergence

from Fonctions.Greeks import sensibilite
from Produit_Struct.phoenix import PhoenixParams

p = PhoenixParams

nb_traj = 10000
def main():

    nb_traj = 10000
    seed = 42

    # Pricing classique
    Prix, SE, IC_min, IC_max = calculer_prix_pour_N(p, nb_traj, seed)

    print(f"Prix Phoenix : {Prix:.4f} €")
    print(f"SE : {SE:.4f} €")
    print(f"IC 95 % : [{IC_min:.4f} ; {IC_max:.4f}]")

    # Convergence
    liste_N = [1000, 5000, 10000, 25000,50000, 100000, 200000, 500000, 1000000]

    convergence(p, calculer_prix_pour_N, liste_N, seed)
    sensibilite(p, nb_traj, seed)

if __name__ == "__main__":
    main()