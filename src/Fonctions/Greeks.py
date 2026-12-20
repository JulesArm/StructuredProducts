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




def delta(p, nb_traj, seed):
    h=1
    Prix_S0, SE, IC_min, IC_max = calculer_prix_pour_N(p, nb_traj, seed)
    p_haut = replace(p, S0=p.S0 + h)
    Prix_S1, SE, IC_min, IC_max = calculer_prix_pour_N(p_haut, nb_traj, seed)
    delta = (Prix_S1 - Prix_S0)/h
    print(delta)

def courbe_delta(p, nb_traj, seed):
    h = 1
    h1 = 5
    h2 = 8

    def list_delta(h):
        deltas = []
        spots = []
        for i in range(int(p.S0-50), int(p.S0+50)):
            p_bas = replace(p, S0=i)
            Prix_S0, SE, IC_min, IC_max = calculer_prix_pour_N(p_bas, nb_traj, seed)
            p_haut = replace(p_bas, S0=p_bas.S0 + h)
            Prix_S1, SE, IC_min, IC_max = calculer_prix_pour_N(p_haut, nb_traj, seed)
            delta = (Prix_S1 - Prix_S0)/h
            deltas.append(delta)
            spots.append(i)
        return deltas, spots

    deltas, spots = list_delta(h)
    deltas1, spots1 = list_delta(h1)
    deltas2, spots2 = list_delta(h2)

    plt.plot(spots, deltas, label="h=1")
    plt.plot(spots1, deltas1, label="h=5")
    plt.plot(spots2, deltas2, label="h=8")
    plt.xlabel("Spot")
    plt.ylabel("Delta")
    plt.legend()
    plt.show()
    return deltas, spots, h


def gamma_S0(p, nb_traj, seed, h=8):
    def delta_en(S):
        P0 = calculer_prix_pour_N(replace(p, S0=S), nb_traj, seed)[0]
        P1 = calculer_prix_pour_N(replace(p, S0=S + h), nb_traj, seed)[0]
        return (P1 - P0) / h

    d_bas = delta_en(p.S0 - h)    # delta centré en S0 - h/2
    d_haut = delta_en(p.S0)       # delta centré en S0 + h/2
    return (d_haut - d_bas) / h


def courbe_gamma(spots, deltas, pas=20):
    spots = np.array(spots)
    deltas = np.array(deltas)
    gammas = (deltas[pas:] - deltas[:-pas]) / (spots[pas:] - spots[:-pas])
    spots_gamma = (spots[pas:] + spots[:-pas]) / 2
    plt.plot(spots_gamma, gammas)
    plt.xlabel("Spot")
    plt.ylabel("Gamma")
    plt.show()
    return gammas



def main():
    sensibilite(p,nb_traj=10000, seed=1)
    print(gamma_S0(p, nb_traj=10000, seed=1))

if __name__ == '__main__':
    main()