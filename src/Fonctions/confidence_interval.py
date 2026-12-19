import math
import numpy as np
from scipy.stats import norm





def calculIntervalleConfiance(V_MC, Hi,M,interConfiance):
    #VARIANCE ET ECART TYPE
    variance_Hi = np.var(Hi, ddof=1)
    ecartType = math.sqrt(variance_Hi)

    #ERREUR STANDARD
    erreurStandard = ecartType / math.sqrt(M)

    #LAMBDA
    lambda1 = (1-interConfiance)/2         #1 - lambda = 0,95 donc lambda = 0,025 et on partage entre les deux lambdas
    lambda2 = (1 - interConfiance)/2


    #Trouver X quand la proba est egale a "1-lambda"
    z1 = norm.ppf(1-lambda1)
    z2 = norm.ppf(1-lambda2)

    #BORNES DE CONFIANCE
    borneInf = V_MC - z1 * erreurStandard
    borneSup = V_MC + z2 * erreurStandard


    print(f"Borne de confiance {interConfiance*100}%: [{round(float(borneInf),5),round(float(borneSup),5)}]")

