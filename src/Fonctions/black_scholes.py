import math
from scipy.stats import norm
import numpy as np



# ============================================================
# BLACK-SCHOLES : CALL
# ============================================================

def calculVcall(S0, K, T, r, s, q):

    #calcul de d1 et d2 (calcul intermediaire avant formule de Black Scholes)
    d1 = float((math.log(S0/K)+(r-q+(0.5*(s**2)))*T)/(s*(math.sqrt(T))))
    d2 = float(d1 - (s*(math.sqrt(T))))

    #probabilite cumulee (fonction de repartition) de la loi normale de d1 et d2
    N_d1 = norm.cdf(d1)
    N_d2 = norm.cdf(d2)

    #formule Black Scholes CALL
    Vcall = S0 * math.exp((-q)*T)* N_d1 - K * math.exp((-r)*T)* N_d2

    #affichage
    print(f"\n\n                CALL \nVcall(Black Scholes) = {Vcall}")

    #PARITE
    Vput = Vcall - S0*math.exp((-q)*T)+K*math.exp((-r)*T)
    print(f"Vput par PARITE ={Vput}")


    t = 0
    delta = np.exp((-q)*(T-t))*N_d1
    return Vcall, delta



# ============================================================
# BLACK-SCHOLES : PUT
# ============================================================

def calculVput(S0, K, T, r, s, q):

    #calcul de d1 et d2 (calcul intermediaire avant formule de Black Scholes)
    d1 = float((math.log(S0/K)+(r-q+(0.5*(s**2)))*T)/(s*(math.sqrt(T))))
    d2 = float(d1 - (s*(math.sqrt(T))))

    #probabilite cumulee (fonction de repartition) de la loi normale de d1 et d2
    N_d1 = norm.cdf(-d1)
    N_d2 = norm.cdf(-d2)

    #formule Black Scholes PT
    Vput = K * math.exp((-r)*T)* N_d2 - S0 * math.exp((-q)*T)* N_d1

    #affichage
    print(f"\n\n                PUT\nVput(Black Scholes) = {Vput}")

    t = 0
    delta = -np.exp((-q)*(T-t))*N_d1


    return Vput, delta

