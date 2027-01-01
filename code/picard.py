"""Fixed-point iteration for the calibrated model with a volatility updated at monthly dates (values for the figures).
Market: local volatility sigma(t,x) below, S_0=1, T=1. Volatility: capped one-factor Bergomi, A_k = cap(exp(om Z_k - var/2)), ratio 100."""
import numpy as np, numba as nb, sys, json
OM,KA,LO,HI,T,NK,NS=2.5,1.0,0.1,10.0,1.0,12,10
M,XM=241,1.5                                  # nodes of the leverage in x = log S on [-XM,XM]
@nb.njit(cache=True)
def sig(t,x): return 0.2*(1-0.5*np.tanh(2*x))+0.05*np.exp(-4*t)
@nb.njit(cache=True)
def run(V,rho,N,seed):
    """simulate N particles with the conditional variance V[k,j,i] given; return the new estimate"""
    np.random.seed(seed); h=T/(NK*NS); sh=np.sqrt(h); r2=np.sqrt(max(0.0,1-rho*rho)); dx=2*XM/(M-1)
    X=np.zeros(N); Z=np.zeros(N); A=np.ones(N); num=np.zeros((NK,NS,M)); den=np.zeros((NK,NS,M)); e=np.exp(-KA*h)
    for k in range(NK):
        for s in range(NS):
            t=(k*NS+s)*h
            for l in range(N):
                u=min(max((X[l]+XM)/dx,0.0),M-1.001); i=int(u); w=u-i
                den[k,s,i]+=1-w; den[k,s,i+1]+=w; num[k,s,i]+=(1-w)*A[l]; num[k,s,i+1]+=w*A[l]
                v=(1-w)*V[k,s,i]+w*V[k,s,i+1]; q=sig(t,X[l])**2*A[l]/v
                z=np.random.normal(); b=rho*z+r2*np.random.normal()
                X[l]+=np.sqrt(q)*sh*z-0.5*q*h; Z[l]=e*Z[l]+b*np.sqrt((1-e*e)/(2*KA))
        va=(1-np.exp(-2*KA*(k+1)*T/NK))/(2*KA)
        for l in range(N): A[l]=min(max(np.exp(OM*Z[l]-0.5*OM*OM*va),LO),HI)
    return num,den
def smooth(num,den):
    w=np.exp(-0.5*(np.arange(-8,9)/2.5)**2); f=lambda a:np.apply_along_axis(lambda v:np.convolve(v,w,'same'),2,a)
    n,d=f(num),f(den); V=np.where(d>20,n/np.maximum(d,1e-9),np.nan)
    for k in range(NK):
        for s in range(NS):
            v=V[k,s]; g=np.isfinite(v); idx=np.arange(M); V[k,s]=np.interp(idx,idx[g],v[g])
    return V
if __name__=="__main__":
    rho=float(sys.argv[1]); N=int(float(sys.argv[2])); x=np.linspace(-XM,XM,M); res={}
    for name,v0 in (("low",LO),("high",HI)):
        V=np.full((NK,NS,M),v0); cur=[]
        for it in range(9):
            num,den=run(V,rho,N,11); V=smooth(num,den); V[0]=1.0; cur.append(V[-1,-1].tolist())
        res[name]=cur; res[name+"_paths"]=den[-1,-1].tolist()
    res["x"]=x.tolist()
    F=np.cumsum(res["low_paths"])/N; res["range"]=[float(np.interp(0.005,F,x)),float(np.interp(0.995,F,x))]   # central 99% of the prices
    json.dump(res,open(f"rebuilt-picard_{sys.argv[1]}.json","w"))
    g=(x>=res["range"][0])&(x<=res["range"][1]); print("range",res["range"])
    for it in range(9): print(rho,it+1,"sup |V_low-V_high| (central 99 percent): %.4f"%np.max(np.abs(np.array(res["low"][it])-np.array(res["high"][it]))[g]))
    print("V at x=-.6,-.3,0,.3,.5:",np.round(np.interp([-.6,-.3,0,.3,.5],x,res["low"][-1]),3))
