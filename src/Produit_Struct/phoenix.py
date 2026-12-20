from dataclasses import dataclass
from Fonctions.simulation import generer_vecteur_date
import numpy as np

@dataclass
class PhoenixParams:
    # Marché
    S0: float = 100.0
    S_ref: float = 100.0
    r: float = 0.03
    q: float = 0.0
    sigma: float = 0.20

    # Produit
    nominal: float = 100.0
    coupon: float = 0.02
    barriere_rappel: float = 1.00
    barriere_coupon: float = 0.70
    barriere_protection: float = 0.60

    # Calendrier
    maturite: float = 5.0
    frequence: int = 4


def calculer_flux_phoenix(p, S, nb_traj):
    t, dt, nb_obs = generer_vecteur_date(p)
    matrice_flux = np.zeros((nb_traj, nb_obs))
    for j in range(nb_traj):       # Parcours des trajectoires
        memoire_coupon = 0
        for i in range(nb_obs):    # Parcours des dates
            niveau_SJ = S[j, i] / p.S_ref

            if(i<nb_obs -1):
                if(niveau_SJ >= p.barriere_rappel):
                    matrice_flux[j, i] =  p.nominal + p.coupon*p.nominal + p.coupon *p.nominal *memoire_coupon
                    break

                else :
                    if(niveau_SJ >= p.barriere_coupon):
                        matrice_flux[j, i] = p.coupon*p.nominal + p.coupon*memoire_coupon*p.nominal
                        memoire_coupon = 0
                    else:
                        memoire_coupon += 1
            else:
                if(niveau_SJ >= p.barriere_rappel):
                    matrice_flux[j, i] = p.nominal + p.coupon*p.nominal + p.coupon *p.nominal *memoire_coupon


                else :
                    if(niveau_SJ >= p.barriere_coupon):
                        matrice_flux[j, i] = p.nominal + p.coupon*p.nominal + p.coupon *p.nominal *memoire_coupon


                    elif(niveau_SJ >= p.barriere_protection):
                        matrice_flux[j, i] = p.nominal

                    else:
                        matrice_flux[j, i] = p.nominal*niveau_SJ

    return matrice_flux

