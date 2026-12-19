from Produit_Struct.phoenix import PhoenixParams, calculer_flux_phoenix

from Fonctions.simulation import (generer_vecteur_date, simuler_trajectoire)

from Fonctions.monte_carlo import prix_monte_carlo

p = PhoenixParams()


def calculer_prix_pour_N(N):

    dates, dt, nb_obs = generer_vecteur_date(p)

    S = simuler_trajectoire(p, N, seed=42)

    flux = calculer_flux_phoenix(p, S, N)

    return prix_monte_carlo(p.r, dates, flux)
