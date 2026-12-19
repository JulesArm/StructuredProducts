from dataclasses import dataclass
from Fonctions.black_scholes import calculVcall
import numpy as np
import matplotlib.pyplot as plt


@dataclass
class PhoenixParams:
    # Marché
    S0: float = 100.0
    r: float = 0.03
    q: float = 0.0
    sigma: float = 0.20

    # Produit
    nominal: float = 100.0
    coupon: float = 0.02            # 2 % par trimestre
    barriere_rappel: float = 1.00   # 100 % de S0
    barriere_coupon: float = 0.70
    barriere_protection: float = 0.60

    # Calendrier
    maturite: float = 5.0           # en années
    frequence: int = 4              # observations par an


p = PhoenixParams()


def Generer_vecteur_date(p : PhoenixParams):
    f = p.frequence
    T = p.maturite
    nombre_obs = int(T * f)
    dt = 1/f
    t=[dt + dt*i for i in range(nombre_obs)]
    return t, dt, nombre_obs


def simuler_trajectoire(p : PhoenixParams, nb_traj : int, seed = 42):
    t, dt, nb_obs = Generer_vecteur_date(p)
    np.random.seed(seed)
    Z = np.random.normal(0,1, (nb_traj , nb_obs))

    #dS = (r − q) · S · dt + σ · S · dW
    #S(t+Δt) = S(t) · exp[(r − q − σ²/2)Δt + σ√Δt · Z]      Resolu

    drift = ( p.r - p.q - ( (p.sigma**2) / 2 ) ) * dt
    diffusion = p.sigma * np.sqrt(dt) * Z
    log_rendements = drift + diffusion
    log_S = np.log(p.S0) + np.cumsum(log_rendements, axis = 1)  #on utilise log_S au lieu de S, en passant par des lofs, les produits deviennent des sommes
    S = np.exp(log_S)






    return S


def traj(p, S, nb_traj):
    t, dt, nb_obs = Generer_vecteur_date(p)
    matrice_flux = np.zeros((nb_traj, nb_obs))
    for j in range(nb_traj):       # Parcours des trajectoires
        memoire_coupon = 0
        for i in range(nb_obs):    # Parcours des dates
            niveau_SJ = S[j, i] / p.S0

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


def prix_phoenix(p : PhoenixParams, matrice_flux):
    t, dt, nb_obs = Generer_vecteur_date(p)
    t = np.array(t)

    actualisation = np.exp(-(p.r * t))
    matrice_prix_actualise = matrice_flux * actualisation

    somme_trajectoire_prix = np.sum(matrice_prix_actualise, axis = 1)
    Prix = np.mean(somme_trajectoire_prix)

    #Precision Monte Carlo
    ecart_type = np.std(somme_trajectoire_prix, ddof=1)
    N = len(somme_trajectoire_prix)
    erreur_standard = ecart_type / np.sqrt(N)
    IC_min = Prix - 1.96 * erreur_standard
    IC_max = Prix + 1.96 * erreur_standard

    return Prix, erreur_standard, IC_min, IC_max

def convergence(p):

    liste_N = [1000, 5000, 10000, 25000, 50000, 100000, 100000, 1000000]

    liste_prix = []
    liste_SE = []
    liste_IC_min = []
    liste_IC_max = []

    for N in liste_N:

        # 1. Simulation des trajectoires
        S = simuler_trajectoire(p, N, seed=42)

        # 2. Calcul des flux
        matrice_flux = traj(p, S, N)

        # 3. Calcul du prix et de l'intervalle de confiance
        Prix, SE, IC_min, IC_max = prix_phoenix(p, matrice_flux)

        # 4. Stockage des résultats
        liste_prix.append(Prix)
        liste_SE.append(SE)
        liste_IC_min.append(IC_min)
        liste_IC_max.append(IC_max)

        print(f"N = {N:>7} | Prix = {Prix:.4f} € | "
              f"SE = {SE:.4f} € | "
              f"IC 95 % = [{IC_min:.4f} ; {IC_max:.4f}]")

    # 5. Graphique de convergence
    plt.figure(figsize=(10, 6))

    plt.errorbar(
        liste_N,
        liste_prix,
        yerr=1.96 * np.array(liste_SE),
        fmt='o-',
        capsize=4,
        label='Prix Monte-Carlo et IC 95 %'
    )

    plt.xscale('log')
    plt.xlabel("Nombre de simulations")
    plt.ylabel("Prix du Phoenix (€)")
    plt.title("Convergence du prix Monte-Carlo")
    plt.grid(True)
    plt.legend()

    plt.show()

    return liste_N, liste_prix, liste_SE


def main():
    nb_traj = 10000
    p = PhoenixParams()
    S = simuler_trajectoire(p, nb_traj)
    print(S.shape)


    matrice_flux = traj(p, S, nb_traj)
    Prix, SE, IC_min, IC_max = prix_phoenix(p, matrice_flux)
    print(f"Prix = {Prix}/r SE={SE}/r IC_min={IC_min}/r IC_max={IC_max}")

    #convergence(p)

    if False :  #TEST
        #test (martingale)
        T = p.maturite
        print(S[:,-1].mean())   #Moyenne de la DERNIERE colonne
        print(p.S0 * np.exp((p.r - p.q) * T))

        #test 2 CALL
        K=100
        prix_black_scholes = calculVcall(p.S0,K,T,p.r,p.sigma,p.q)

        payoff = np.maximum(S[:, -1] - K, 0)
        prix_mc = np.exp(-p.r * T) * payoff.mean()
        print(f"Prix MC = {prix_mc}/r Prix Black Scholes = {prix_black_scholes}")



if __name__ == "__main__":
    main()
