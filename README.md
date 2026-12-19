# Structured Products : Phoenix avec effet mémoire

Pricer Monte Carlo d'un produit structuré **Phoenix avec mémoire**, codé en Python.

## Le produit

Le Phoenix verse un coupon à chaque date d'observation si le sous-jacent est au-dessus d'une barrière de coupon. Grâce à la mémoire, les coupons manqués sont rattrapés dès que la barrière est franchie. Le produit est remboursé par anticipation si le sous-jacent dépasse la barrière de rappel. À maturité, le capital est perdu en partie si le sous-jacent finit sous la barrière de protection.

## Méthode

- Simulation du sous-jacent par un mouvement brownien géométrique (modèle de Black-Scholes)
- Calcul des flux de chaque trajectoire, actualisés au taux sans risque
- Prix = moyenne des valeurs actuelles, avec erreur-type et intervalle de confiance à 95 %
- Étude de convergence en fonction du nombre de simulations

## Lancer le projet

```
pip install numpy matplotlib
python src/main/main.py
```

## Exemple de résultat

Avec S0 = 100, σ = 20 %, r = 3 %, maturité 5 ans, observations trimestrielles, coupon de 2 % par trimestre, le prix obtenu est d'environ **102,4** pour un nominal de 100.

## Structure

- `src/Fonctions/` : simulation, calcul du prix, convergence, Black-Scholes
- `src/Produit_Struct/` : paramètres et flux du Phoenix
- `src/main/` : point d'entrée