import numpy as np
from scipy.stats import norm, bernoulli


def gedeckelte_normal(N_werte, loc=0.8, scale=0.1):
    norm_dist = norm(loc=loc, scale=scale)
    raw_samples = norm_dist.rvs(size=N_werte)
    raw_samples[np.where(raw_samples>=1)] =1
    raw_samples[np.where(raw_samples<=0)] =0.01
    return np.sort(raw_samples)    
    

def ausbeuten_verteilung(N_werte, scales=[0.08,0.2],locs=[0.8,0.7], weights=[.4]):
    raw_samples = [random_ausbeute(scales=scales,locs=locs,weights=weights) for i in range(N_werte)]
    return np.sort((raw_samples))
    
    
def random_ausbeute(scales=[0.08,0.2],locs=[0.8,0.7], weights=[.4]):
    either_or = bernoulli(weights[0]).rvs()

    loc = locs[either_or]
    scale = scales[either_or]
    norm_dist = norm(loc=loc, scale=scale)
    raw = norm_dist.rvs()
    if raw<=.35:
        raw = random_ausbeute(scales=scales, locs=locs,weights=weights)
    if raw>=1:
        raw = random_ausbeute(scales=scales, locs=locs,weights=weights)
    return raw
    
    
def random_density(locs=[0.3,0.28], scales=[0.06,0.15,], p0=0.25):
    either_or = bernoulli(p0).rvs()

    loc = locs[either_or]
    scale = scales[either_or]
    norm_dist = norm(loc=loc, scale=scale)
    raw = norm_dist.rvs()
    if raw<=.15:
        raw = random_density()
    return raw

    
def random_conc(locs=[0.2,0.275], scales=[0.05,0.15], p0=0.65):
    either_or = bernoulli(p0).rvs()

    loc = locs[either_or]
    scale = scales[either_or]
    norm_dist = norm(loc=loc, scale=scale)
    raw = norm_dist.rvs()
    if raw<=.05:
        raw = random_conc()
    return raw
