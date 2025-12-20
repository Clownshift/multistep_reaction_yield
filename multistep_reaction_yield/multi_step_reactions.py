import numpy as np
from multistep_reaction_yield.distributions import random_density, random_conc
from multistep_reaction_yield.utils import mass_to_solid_volume, mass_to_solution_volume

# naive Vorwaertsrechnung ( nicht verwendet)
def P_after_n_stufen_vorwaerts(Sm, ausbeute_je_stufe):
    n_stufen = len(ausbeute_je_stufe)
    p_after_stufe = [Sm]
    for A in ausbeute_je_stufe:
        p_after_stufe.append(p_after_stufe[-1]*A)
    return p_after_stufe


# naive Rueckwaertsrechnung
def p_after_n_stufen(Em, ausbeute_je_stufe):
    n_stufen = len(ausbeute_je_stufe)
    p_before_stufe = [Em]
    for A in ausbeute_je_stufe[::-1]:
        p_before_stufe.append(p_before_stufe[-1]/A)
    return p_before_stufe


def M_and_V_after_n_stufen_reboot(Em, ausbeute_je_stufe, max_vol_at_any_stage=12, 
                                  conc_je_stufe=None, rhofs=None):
    """Diskussionspunkt:
    Concentration je Stufe, eigentlich nur 'waehrend der Reaktion', also size=n_stufen???
    """
    n_stufen = len(ausbeute_je_stufe)
    if rhofs is None:
        rhofs = [random_density() for i in range(n_stufen+1)]
    if conc_je_stufe is None:
        conc_je_stufe = [random_conc() for i in range(n_stufen+1)]
    
    Mfs = [Em]
    for i,A in enumerate(ausbeute_je_stufe[::-1],1):
        M_before_reaction = Mfs[-1]
        Mfs.append(M_before_reaction/A)
    Mfs = np.array(Mfs)
    
    # there is an error in the next line, but should also be possible like that...
    # Mfs = np.array([Em*np.prod(ausbeute_je_stufe[::-1][:i]) for i in range(len(ausbeute_je_stufe)+1)])

    Vfs = np.array([mass_to_solid_volume(m,rho) for m,rho in zip(Mfs,rhofs)])
    Vls = np.array([mass_to_solution_volume(m,c) for m,c in zip(Mfs,conc_je_stufe)])
    # filter for large volume
    largest_volume = np.max(Vls)
    if largest_volume>max_vol_at_any_stage:
        scaling = max_vol_at_any_stage/largest_volume
        Em = Em*scaling
        Mfs = Mfs*scaling
        Vfs = Vfs*scaling
        Vls = Vls*scaling
    return Em, Mfs, Vfs, Vls
