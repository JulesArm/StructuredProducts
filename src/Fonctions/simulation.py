import numpy as np


def generer_vecteur_date(p):
    f = p.frequence
    T = p.maturite
    nombre_obs = int(T * f)
    dt = 1/f
    t=[dt + dt*i for i in range(nombre_obs)]
    return t, dt, nombre_obs


def simuler_trajectoire(p, nb_traj : int, seed = 42):
    t, dt, nb_obs = generer_vecteur_date(p)
    rng = np.random.default_rng(seed)
    Z = rng.normal(0, 1, (nb_traj, nb_obs))
    #dS = (r − q) · S · dt + σ · S · dW
    #S(t+Δt) = S(t) · exp[(r − q − σ²/2)Δt + σ√Δt · Z]      Resolu

    drift = ( p.r - p.q - ( (p.sigma**2) / 2 ) ) * dt
    diffusion = p.sigma * np.sqrt(dt) * Z
    log_rendements = drift + diffusion
    log_S = np.log(p.S0) + np.cumsum(log_rendements, axis = 1)  #on utilise log_S au lieu de S, en passant par des lofs, les produits deviennent des sommes
    S = np.exp(log_S)
    return S
