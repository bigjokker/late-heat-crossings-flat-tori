"""Exact independent finite checks for Late heat crossings on flat tori.

Python 3.10+, standard library. Run as python -I -B check_late.py.
All comparisons are rational. The variables have the names in the paper
where convenient. This file is diagnostic. It is not needed for the proof.
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import prod

def pm(k):
    return 1 if k%2==0 else -1
def seq(a,b):
    return range(a,b+1)
def inc(X):
    return all(a<b for a,b in zip(X,X[1:]))
def dot(f,t):
    return sum(x*t[i] for i,x in f.items())
def quad(D,x):
    # The actual rate, evaluated on the coordinate vector in the hyperplane.
    return -sum(D[i,j]*x[i]*x[j] for i,j in combinations(sorted(x),2))
def minus(f,g):
    return {i:f.get(i,0)-g.get(i,0) for i in set(f)|set(g)}
def neg(x):
    return {i:-v for i,v in x.items()}
def root(i,j):
    return {i:1,j:-1}
def sgn(x):
    assert x
    return 1 if x>0 else -1

def verify(lines):
    # A listed line is (name, intercept, squared rate, sign).
    stops=[]
    for (x,b,d,u),(y,c,e,v) in zip(lines,lines[1:]):
        assert c>b and d>e and u==-v,(x,y,"order or sign",c>b,d>e,u,v)
        stops.append(F(c-b,d-e))
        if len(stops)>1:
            assert stops[-2]<stops[-1],(x,y,"convexity")
    return stops

def eight():
    N=seq(1,8)
    r=F(1,10**8)
    eta=F(1,10**5)
    signs={i:pm(i) for i in N}
    def lab(e):
        return max([1]+[i for i in N if e[i]!=signs[i]])
    def L(e):
        return sum(3**i*signs[i]*e[i] for i in N)
    E=[dict(zip(N,p)) for p in product([-1,1],repeat=8) if sum(p)==0]
    assert len(E)==70
    x={j:max((e for e in E if lab(e)==j),key=L) for j in N}
    beta={8:F(1)}
    for j in range(8,1,-1):
        beta[j-1]=beta[j]+r*(1+F(9-j,9))*(L(x[j-1])-L(x[j]))
    K=2+(beta[1]-beta[8])/r
    alpha={j:F(3,2)+(j-1)*K*r for j in N}
    def D(b):
        y=b-F(5,2)
        return 2+eta*y*(y-1)
    edges=[(i,j) for i in N for j in reversed(N) if i<j]
    costs={(i,j):D(alpha[i]+beta[j]) for i,j in edges}
    axis=D(alpha[8]+beta[8])
    def actual(e):
        return (quad(costs,e)+axis)/4-r*L(e)
    for e in E:
        if e!=x[lab(e)]:
            assert actual(e)>actual(x[lab(e)])
    # Rate perturbations are much smaller than the next shell gap.
    assert 4*max(abs(c-2) for c in [*costs.values(),axis])+2*r*sum(3**i for i in N)<F(1,100)
    chi={i:(-1 if i in (2,8) else 1) for i in N}
    for j in seq(2,8):
        assert [i for i in N if x[j][i]!=signs[i]]==[1+j%2,j]
    t={i:int(chi[i]<0) for i in N}
    assert sum(t.values())%2==0
    rj={j:pm(8-j)*chi[j] for j in N}
    rj[1]=1
    lines=[]
    for j in reversed(N):
        e=x[j]
        sn=pm((1+dot(t,e)-1)//2)
        jlead=rj[j]*sgn(e[j]-signs[j]) if j>1 else rj[1]
        lines.append((j,beta[j],actual(e),sn*jlead))
    si={}
    for i,j in edges:
        if i not in si:
            si[i]=lines[-1][3]*chi[i]*chi[j]*rj[j]
        sn=-chi[i]*chi[j]*si[i]*rj[j]
        lines.append(((i,j),alpha[i]+beta[j],costs[i,j],sn))
    s0=-lines[-1][3]*signs[8]*rj[8]
    lines.append(("axis",alpha[8]+beta[8],axis,s0*signs[8]*rj[8]))
    b=verify(lines)
    assert len(b)==36 and 1<b[0]<b[6]<2<b[7]<4<b[8]
    print("Dimension 8, all 70 half patterns,",len(b),"successive intersections")
    return lines

def terminal():
    s=F(1,125)
    r=dict(enumerate([s*j for j in (14,13,12,11,10,5,4,3,2,1)],1))
    K=seq(1,10)
    lost={(2,10),(3,4),(5,6),(1,7),(1,8),(8,9)}
    picks=[(1,7,8,9),(3,4,5,6),(2,3,4,10),(2,5,6,10)]
    allowed=[a for a in combinations(K,4) if all((x in a)==(y in a) for x,y in lost)]
    assert set(allowed)==set(picks)
    assert all(any((x in a)!=(y in a) for x,y in lost) for a in combinations(K,5))
    gs=[{i:F(-1 if i in a else 1,2) for i in K} for a in picks]
    table=[]
    for g in gs:
        m=[int(2*g[i]) for i in K]
        z=sum(m[i-1]*int(r[i]/s) for i in K)
        sq=[sum(m[i:])**2 for i in seq(1,9)]
        table.append((z,sq,-4*z+sum(sq)+36*sq[1]))
    assert table==[
        (29,[9,4,1,0,1,4,1,0,1],49),
        (-1,[1,0,1,4,9,16,9,4,1],49),
        (1,[1,4,9,16,9,4,1,0,1],185),
        (17,[1,4,1,0,1,4,1,0,1],89)]
    delta=F(1,10**7)
    def terminal_values(t,eta):
        w={1:F(1)}
        for j in seq(1,9):
            w[j+1]=w[j]+160*s/delta*(t if j==2 else 1)
        args={(i,j):w[i]+r[j] for i,j in combinations(K,2) if (i,j) not in lost}
        z={e:-delta*x/160+eta*x*x for e,x in args.items()}
        C=[-dot(r,g)-sum(z[i,j]*g[i]*g[j] for i,j in z) for g in gs]
        return C,args,z,w
    def gap(t,eta):
        C=terminal_values(t,eta)[0]
        return C[0]-C[1]
    # A rational solution of the intermediate tie. First solve at zero
    # curvature, move t slightly, then solve for positive curvature.
    t=36-2*gap(36,0)/(gap(38,0)-gap(36,0))+F(1,10**6)
    eta=-gap(t,0)/(gap(t,1)-gap(t,0))
    assert 36<t<38 and eta>0 and gap(36,eta)<0<gap(38,eta)
    C,args,z,w=terminal_values(t,eta)
    assert C[0]==C[1] and min(C[2:])-C[0]>F(3,100)
    X=sorted(args.values())
    assert len(X)==39 and inc(X) and -delta/160+2*eta*X[-1]<-delta/161
    assert dot(gs[0],r)==F(116,1000) and dot(gs[1],r)==F(-4,1000)
    return delta,r,gs,lost,z,w,C[0]

def high(d):
    assert d>=20
    N=d+1
    I=seq(1,10)
    M=N-10
    J=seq(11,M)
    K=seq(M+1,N)
    delta,rr,gg,lost,z,w,CB=terminal()
    r={M+i:rr[i] for i in I}
    r.update({j:F(13,100)+F(M+1-j,10*(M-9)) for j in J})
    G=[{i+M:x for i,x in g.items()} for g in gg]
    xi={i:F(1 if i==1 else 100+i) for i in seq(1,M)}
    v=dict(enumerate(map(F,("1300 1100 900 700 500 313 213 106.5 0"
        if d%2==0 else "600.08 400.07 400.06 200.05 200.04 .03 .02 .01 0").split()),2))
    L={e:-delta*(xi[i]+v[j])/40+delta*(xi[i]+v[j])**2/10**8
       for e in combinations(I,2) for i,j in [e] if e!=(1,10)}
    assert all(-delta/40+2*delta*(xi[i]+v[j])/10**8<-delta/41 for i,j in L)
    allowed=[{j:F(-1 if j in a else 1,2) for j in I}
             for a in combinations(I,4) if (1 in a)==(10 in a)]
    def cost(a):
        return -dot(a,xi)-sum(a[i]*a[j]*v for (i,j),v in L.items())
    allowed.sort(key=cost)
    f=allowed[0]
    assert {i for i in I if f[i]<0}=={1,2,3,10}
    CA=cost(f)
    assert cost(allowed[1])-CA>F(1,2)
    # Column and row signs for the central and two internal lists.
    central=[(i,j) for i in seq(1,M) for j in reversed(seq(11,N)) if i<j and (i,j)!=(8,N)]
    T={j:pm(N-j) for j in seq(11,N)}
    S={}
    sign=1
    for i,j in central:
        S.setdefault(i,sign*T[j])
        assert S[i]*T[j]==sign
        sign=-sign
    chi=lambda i:(-1 if i in (1,M+1) else 1)
    inside=sorted(L,key=lambda e:xi[e[0]]+v[e[1]])
    assert inc([xi[i]+v[j] for i,j in inside])
    ts="++--+++-+" if d%2==0 else "--++-+-+-"
    table={j:1 if a=='+' else -1 for j,a in enumerate(ts,2)}
    init=sign*S[inside[0][0]]*table[inside[0][1]]
    for i,j in inside:
        T[j]=init*table[j]
        assert S[i]*T[j]==sign,(i,j,d)
        sign=-sign
    tail=[(i+M,j+M) for i in seq(1,9) for j in reversed(I) if (i,j) in z]
    assert inc([w[i-M]+r[j] for i,j in tail])
    for i,j in tail:
        S.setdefault(i,sign*T[j])
        assert S[i]*T[j]==sign
        sign=-sign
    assert len(central)+len(inside)+len(tail)==d*N//2-8
    # Compute the designated choices before perturbing the metric.
    activeB=[i for i in seq(1,M) if i not in (8,10)]
    want=-1
    take={}
    for i in reversed(activeB):
        take[i]=int(S[i]!=want)
        want=-want
    kappa=-want*T[11]
    theta=[F(108,1000),F(40,1000)]
    hinges={}
    def H(x):
        return x*x+sum(a*(x-b) for b,a in hinges.items() if x>b)
    def A(x):
        return sum(f[i]*H(xi[i]+x) for i in I)
    def B(i,n):
        return sum(G[n][j]*H(xi[i]+r[j]) for j in K)
    def target(i):
        x=xi[i]-1
        return -200-10*x+x*x/(4*(N+101))
    def install(i):
        m=take[i]
        h=theta[m]
        assert B(i,m)>0
        tip=F(2 if m==0 else 4,1000)
        hinges[xi[i]+h]=(B(i,m)-target(i))/tip
        assert B(i,m)==target(i)<0<B(i,1-m)
    for i in activeB:
        if i<10: install(i)
    def kinks():
        return [2*sum(f[i]*hinges.get(xi[i]+a,0) for i in seq(1,9)) for a in theta]
    # Extra pair at 9 preserving its prescribed value.
    amt=1+sum(map(abs,kinks()))
    for h,k in zip(theta,([34,1] if take[9]==0 else [2,1])):
        t=xi[9]+h
        hinges[t]=hinges.get(t,0)+amt*k
    for h,a in zip(theta,kinks()):
        assert a>0
        hinges[xi[10]+h]=a
    assert B(9,take[9])==target(9)<B(9,1-take[9])
    hinges[F('109.5')]=10000*(1+sum(hinges.values()))
    assert min(B(10,0),B(10,1))>0
    for i in J: install(i)
    def lin(t): return A(t)-t*t
    lo,hi=F('.008'),F('.24')
    M0=(lin(lo)-lin(hi))/(hi-lo)
    assert M0>30
    assert len({lin(t)+M0*t for t in list(r.values())+theta})==1
    eps=F(1,10**(d*5+30))
    rho=eps**3
    a=1+F(3,4)*(2-delta)-2*delta
    b=1+F(3,4)*(2-2*delta)-24*delta
    ap,bp=a+eps*CA,b+eps*CB
    u1=1/(1+rho*(M0/2+5))
    u2=1/(1+4*rho)
    be=(bp-1)*u2
    al=be+(ap-bp)*u1
    alpha={i:al+eps*x for i,x in xi.items()}
    alpha.update({M+i:100+eps*w[i] for i in seq(1,9)})
    beta={j:be+eps*x for j,x in r.items()}
    beta.update({j:20+eps*x for j,x in v.items()})
    assert inc([alpha[i] for i in seq(1,d)]) and inc([beta[i] for i in reversed(seq(2,N))])
    D={}
    for i,j in combinations(seq(1,N),2):
        if i in I and j in I:
            base=2-delta+8*delta*((i,j)==(1,10))
            c=L.get((i,j),0)
        elif i in K and j in K:
            e=(i-M,j-M)
            base=2-2*delta+16*delta*(e in lost)
            c=z.get(e,0)
        else:
            base=2
            x=xi[i]+r[j]
            c=-x+rho*H(x)+F(int((i,j)==(8,N)),100)
        D[i,j]=base+eps*c
        assert eps*abs(c)<delta/10000
    assert N*max(abs(a-2) for a in D.values())<F(1,100)
    def Arow(j): return minus({j:1},f)
    def Brow(i,g): return minus({i:1},g)
    # Test the printed rate formulas against direct quadratic forms.
    rate0=quad(D,minus(f,G[0]))
    assert rate0==ap+bp+eps/400+eps*rho*sum(G[0][j]*A(r[j]) for j in K)
    assert all(rate0<quad(D,minus(f,g)) for g in G[1:])
    for j in seq(11,N):
        assert quad(D,Arow(j))==1+ap+eps*(-r[j]+rho*A(r[j]))+eps*int(j==N)/200
    for i in seq(1,M):
        y=[quad(D,Brow(i,g)) for g in G]
        assert min(y)==1+bp+eps*(-xi[i]+rho*min(B(i,0),B(i,1)))+eps*int(i==8)/200
        if i in take:assert min(y)==y[take[i]] and y.count(min(y))==1
    for other in allowed[1:]:
        assert quad(D,minus(other,G[0]))>rate0
    # Read product signs and intercepts directly from the two phase lifts.
    def sine_pi(q):
        assert q.denominator==2
        return pm((q.numerator-1)//2)
    def line(name,x):
        i,j=min(x),max(x)
        c=x.get(1,F(0))*kappa
        e=x.get(M+1,F(0))
        P=sine_pi(c) if c%1 else pm(int(c))*S[i]*chi(i)*sgn(x[i])
        R=sine_pi(e) if e%1 else -pm(int(e))*T[j]*chi(j)*sgn(x[j])
        return name,(0 if c%1 else alpha[i])+(0 if e%1 else beta[j]),quad(D,x),P*R
    lines=[line('mixed',minus(f,G[0]))]
    lines.extend(line(('A',j),Arow(j)) for j in range(N-1,10,-1))
    lines.extend(line(('B',i),Brow(i,G[take[i]])) for i in activeB)
    lines.extend(line((i,j),root(i,j)) for i,j in central+inside+tail)
    stops=verify(lines)
    assert len(stops)==d*N//2+2*d-29 and stops[0]>F(1,2) and stops[-1]<162/delta
    skipped=[root(1,10),root(8,N),Arow(N)]
    skipped+=[root(i+M,j+M) for i,j in lost]
    skipped+=[Brow(i,g) for i in (8,10) for g in G]
    for v in skipped:
        _,iv,rv,_=line('skipped',v)
        assert all(iv+rv*t>b+r*t for t,(_,b,r,_) in zip(stops,lines))
    print("Dimension",d,"verified",len(stops),"consecutive strict intersections, all signs and omitted endpoints")
    return lines

if __name__=='__main__':
    if not __debug__:raise SystemExit("Run Python with assertions enabled")
    eight()
    for d in (20,21,30):
        high(d)
