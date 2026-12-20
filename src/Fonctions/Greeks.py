from Produit_Struct.phoenix import PhoenixParams, calculer_flux_phoenix
from dataclasses import replace
from Fonctions.prix import calculer_prix_pour_N
import matplotlib.pyplot as plt
import numpy as np


p=PhoenixParams()

def sensibilite(p, nb_traj, seed):
    Prix, SE, IC_min, IC_max = calculer_prix_pour_N(p, nb_traj, seed)
    print(Prix)
    delta(p,nb_traj, seed)
    deltas, spots, h = courbe_delta(p, nb_traj, seed)
    gamma(spots, deltas)



def delta(p, nb_traj, seed):
    h=1
    Prix_S0, SE, IC_min, IC_max = calculer_prix_pour_N(p, nb_traj, seed)
    p_haut = replace(p, S0=p.S0 + h)
    Prix_S1, SE, IC_min, IC_max = calculer_prix_pour_N(p_haut, nb_traj, seed)
    delta = (Prix_S1 - Prix_S0)/h
    print(delta)

def courbe_delta(p, nb_traj, seed):
    h=5
    deltas=[]
    spots = []
    for i in range(int(p.S0-50),int(p.S0+50)):
        p_bas = replace(p, S0=i)
        Prix_S0, SE, IC_min, IC_max = calculer_prix_pour_N(p_bas, nb_traj, seed)
        p_haut = replace(p_bas, S0=p_bas.S0 + h)
        Prix_S1, SE, IC_min, IC_max = calculer_prix_pour_N(p_haut, nb_traj, seed)
        delta = (Prix_S1 - Prix_S0)/h
        deltas.append(delta)
        spots.append(i)
    plt.plot(spots, deltas)
    plt.xlabel("Spot")
    plt.ylabel("Delta")
    plt.show()
    return deltas, spots, h

def gamma(spots, deltas):
    gammas = np.gradient(deltas, spots)
    plt.plot(spots, gammas)
    plt.xlabel("Spot")
    plt.ylabel("Gamma")
    plt.show()
    return gammas



def main():
    sensibilite(p,nb_traj=10000, seed=1)

if __name__ == '__main__':
    main()