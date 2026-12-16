"""Recurrent full sweeps, equal signs. Quadrature for independent test sizes.
Neumann generator d^2/dx^2 on [0,1]. No finite-account sampling.
"""
import numpy as np
from scipy.special import roots_legendre
import csv

def nodes(n):
    z,w=roots_legendre(n)
    return (z+1)/2,w/2

def price_grid(t,y,order):
    # Positive image sum at short lags. Transform r=1-v² to resolve
    # thin Gaussian tails at the endpoint in D(x)=x² integral (1-r)h(xr) dr.
    v,w=nodes(order)
    r=1-v*v; w=2*v**3*w
    st=t<.08
    u=t[st,None]
    rt=1/np.sqrt(np.pi*u)
    ts=t[~st,None]
    modes=np.arange(1,13)[None,:]
    coef=np.exp(-np.pi**2*modes**2*ts)*(-1.)**(modes*y)
    def depth(x):
        z=x[st,None]*r
        if y==1:
            h=np.exp(-((z-1)**2)/(4*u))+np.exp(-((z+1)**2)/(4*u))
            h+=np.exp(-((z-3)**2)/(4*u))+np.exp(-((z+3)**2)/(4*u))
        else:
            h=np.exp(-z*z/(4*u))+np.exp(-((z-2)**2)/(4*u))+np.exp(-((z+2)**2)/(4*u))
            h+=np.exp(-((z-4)**2)/(4*u))
        a=np.empty_like(x)
        a[st]=np.sum(h*rt*w,axis=1)
        a[~st]=.5+np.sum(coef*np.sinc(x[~st,None]*modes/2)**2,axis=1)
        return a*x*x
    return depth

def one(L,y,order):
    q=np.exp(-L)
    # Exp(1), integrate to t=36 then replace the tail by its uniform limit.
    # On a buy-depleted book the capacity near 0 is 2 sqrt(t/pi) up to
    # exponentially small boundary corrections. Use the split for accuracy only.
    cut=.25*np.pi*q*q if y else 0
    grid=np.unique(np.sqrt([0,cut,.025/L,.125/L,.24/L,.25/L,.26/L,.4/L,1/L,.08,.2,.5,1,3,10,36]))
    z,w=nodes(order//2)
    s=(grid[:-1,None]+np.diff(grid)[:,None]*z).ravel()
    t=s*s;wt=2*s*np.exp(-t)*(np.diff(grid)[:,None]*w).ravel()
    evaluate=price_grid(t,y,order)
    ok=evaluate(np.ones_like(t))>=q
    # Bisection of log price. D(x)<=x implies log(q) is a lower bound.
    lo=np.full_like(t,-L);hi=np.zeros_like(t)
    for _ in range(53):
        mid=(lo+hi)*.5
        above=evaluate(np.exp(mid))>=q
        hi=np.where(above,mid,hi);lo=np.where(above,lo,mid)
    p=np.exp(hi)
    assert abs(wt.sum()+np.exp(-36)-1)<1e-11
    return wt[ok]@p[ok]+np.exp(-36)*np.sqrt(2*q),wt[ok].sum()+np.exp(-36)

def table(order):
    rows=[]
    for L in (4,6,8,10,12,16,20,24,32,48,64,96,128,192,256,384,512):
        m0,p0=one(float(L),0,order);m1,p1=one(float(L),1,order)
        avg=(m0+m1)/(p0+p1)
        rows.append((L,np.exp(-L),m0/p0,m1/p1,avg,(p0+p1)/2,L*avg,24*L*avg))
    return np.array(rows)
def main():
    coarse=table(64);fine=table(128)
    err=np.max(abs(coarse[:,4]/fine[:,4]-1))
    print('Max relative mean difference between quadratures:',err)
    assert err<2e-4
    for row in fine: print('%4d q=%.3g mean=%.7g log*mean=%.8f fraction=%.6f'%(row[0],row[1],row[4],row[6],row[7]))
    assert .94<fine[-1,7]<1.06
    with open('average.csv','w',newline='') as f:
        w=csv.writer(f);w.writerow(['L','q','after_sell','after_buy','mean_filled','fill_probability','L_times_mean','ratio_to_asymptote'])
        w.writerows(fine)
if __name__=='__main__':main()
