import numpy as np


def prix_monte_carlo(r, dates, matrice_flux):

    dates = np.asarray(dates)

    actualisation = np.exp(-r * dates)

    matrice_prix_actualise = matrice_flux * actualisation

    somme_trajectoire_prix = np.sum(matrice_prix_actualise, axis=1)

    Prix = np.mean(somme_trajectoire_prix)

    ecart_type = np.std(somme_trajectoire_prix, ddof=1)

    N = len(somme_trajectoire_prix)

    SE = ecart_type / np.sqrt(N)

    IC_min = Prix - 1.96 * SE
    IC_max = Prix + 1.96 * SE

    return Prix, SE, IC_min, IC_max