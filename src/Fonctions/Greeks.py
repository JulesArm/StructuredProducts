from Produit_Struct.phoenix import PhoenixParams, calculer_flux_phoenix

from Fonctions.prix import calculer_prix_pour_N



def sensibilite(p, nb_traj):
    Prix, SE, IC_min, IC_max = calculer_prix_pour_N(nb_traj)
    print(Prix)

