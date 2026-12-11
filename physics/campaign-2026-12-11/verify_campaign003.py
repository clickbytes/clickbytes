"""Campaign 003: exact identities and deterministic controls, not upstream tests."""
import json
import sys
import numpy as np
import sympy as s
from math import pi

checks=[]
def check(name, condition):
    assert bool(condition), name
    checks.append(name)

k,m,t,v,a,p,c0,d,eps,g,beta_g,beta_l=s.symbols('k m t v a p c0 d eps g beta_g beta_l', real=True)
e=s.Function('e'); C=s.Function('C')
phase=m*e(k/m)+C(m)
H=s.hessian(phase,(k,m))
check('homogeneous phase Hessian determinant',s.simplify(H.det()-s.diff(e(t),t,2).subs(t,k/m)*s.diff(C(m),m,2)/m)==0)
# General local fixed-v derivative: R_m - R_k v_m/v_k equals Hessian determinant / omega_kk.
hkk,hkm,hmm=s.symbols('hkk hkm hmm', nonzero=True)
check('fixed-v derivative equals Hessian determinant / omega_kk',s.simplify(hmm-hkm*hkm/hkk-(hkk*hmm-hkm*hkm)/hkk)==0)
# Verify the leading coefficient of a nonzero inverse-momentum Taylor term.
z=s.symbols('z'); L=s.symbols('L',positive=True)
for j in range(1,5):
    diff=s.series((z/(1+L*z))**j-z**j,z,0,j+2).removeO()
    check(f'period increment inverse-momentum degree {j}',s.expand(diff+j*L*z**(j+1))==0)
# Irreducible tridiagonal Hermitian linear pencil (real t). Numerical top branch.
A=s.diag(-1,0,2); B=s.Matrix([[0,1,0],[1,0,2],[0,2,0]])
y=s.symbols('y'); char=s.expand((y*s.eye(3)-t*A-B).det())
# At large positive k, the top eigenvalue has 2*k + 2/k + O(1/k^2) at m=1.
# Direct residual Taylor verifies first correction, exact arithmetic.
check('three-band top branch asymptotic coefficient',s.expand(char.subs({t:1/z,y:2/z+2*z})).coeff(z,-1)==0)
# and a nonzero off-diagonal coupling at separated slopes.
check('pencil is noncommuting', A*B!=B*A)
An=np.array(A,float); Bn=np.array(B,float)
k0=.23; period=2*pi; ks=k0+period*np.arange(20)
lam=np.array([np.linalg.eigvalsh(kx*An+Bn)[-1] for kx in ks]); inc=np.diff(lam)
check('nonaffine top pencil branch increments are increasing',np.all(np.diff(inc)>0))
check('top branch increments approach 4pi from below',np.all(inc<2*period) and abs(inc[-1]-2*period)<.002)
# Commuting affine control exact increment, finite periodic unitary has phase m+k.
check('affine periodic escape rate',s.diff(k+m,m)==1 and s.hessian(k+m,(k,m)).det()==0)
# Periodic, nonanalytic globally: C-infinity switch on a 2pi cell, equal to k^2 locally.
def smoothstep(x):
    if x<=0:return 0.
    if x>=1:return 1.
    u=np.exp(-1/x); w=np.exp(-1/(1-x)); return u/(u+w)
def smooth_dispersion(k,m):
    k=(k+pi)%(2*pi)-pi
    cut=1-smoothstep((abs(k)-.5)/.5)
    q=cut*k*k+(1-cut)
    return np.sqrt(m*m+q)
check('smooth periodic escape exactly matches local cone in declared window',all(abs(smooth_dispersion(kx,.7)-np.sqrt(.49+kx*kx))<1e-14 for kx in [-.49,-.2,0,.2,.49]))
check('smooth periodic escape matches across cells',all(abs(smooth_dispersion(kx,.7)-smooth_dispersion(kx+2*pi,.7))<1e-14 for kx in [-2.4,-.7,.3,1.4,2.9]))
# Criticality: regular tangency vs fixed endpoint, toy lambda=(t-p)^2+q.
q=s.symbols('q',real=True)
la=(t-p)**2+q
check('regular envelope eliminates t* leaving one condition',s.simplify(la.subs(t,p)-q)==0 and s.diff(la,t,2)==2)
fixed=s.Matrix([la,s.diff(la,t)]).jacobian([p,q]).subs(t,0)
check('fixed endpoint conditions can have rank two',s.simplify(fixed.det())==2)
# Two-field quartic form. Min along a+(1-a)=1 with smooth interior optimum.
q0=s.Rational(1,2)+t/5; w=s.Matrix([1-q0,-q0]); ones=s.ones(2,1); vec=s.Matrix([a,1-a]); rows=[]
for order in [2,4]:
    M=w*w.T+t**order*ones*ones.T
    f=s.expand((vec.T*M*vec)[0]); target=(a-q0)**2+t**order
    check(f'quartic matrix expression order {order}',s.simplify(f-target)==0)
    check(f'interior minimum and envelope order {order}',s.simplify(s.diff(f,a).subs(a,q0))==0 and s.diff(f,a,2)==2 and s.simplify(f.subs(a,q0)-t**order)==0)
    h=s.simplify((s.diff(f,t,2)-s.diff(f,t,a)**2/s.diff(f,a,2)).subs(a,q0))
    check(f'Schur envelope curvature order {order}',s.simplify(h-s.diff(t**order,t,2))==0)
    check(f'log tilt pole order {order}',s.simplify(s.diff(t**order,t)/t**order-order/t)==0)
    rows.append({'order':order,'fixed_direction_curvature':str(s.diff(f,t,2).subs({a:s.Rational(1,2),t:0})),'envelope_curvature':str(h.subs(t,0)),'minimum':'t**'+str(order),'log_tilt':str(s.simplify(s.diff(t**order,t)/t**order))})
check('minimizer strictly interior on declared interval',q0.subs(t,-1)==s.Rational(3,10) and q0.subs(t,1)==s.Rational(7,10))
ft=t**2*s.exp(-c0*t+d*t*t)
check('same double zero and local tilt constant but additional term',s.simplify(s.diff(ft,t)/ft-(2/t-c0+2*d*t))==0)
lam0=s.symbols('lambda'); transform=lam0+eps*g**4
bet=s.diff(transform,lam0)*beta_l+s.diff(transform,g)*beta_g
check('finite coupling redefinition beta chain rule',s.simplify(bet-(beta_l+4*eps*g**3*beta_g))==0)
check('untransformed numerical zero condition not invariant',transform.subs(lam0,0)==eps*g**4)
print(json.dumps({'status':'PASS_BOUNDED_CONTROLS','checks':checks,'check_count':len(checks),'versions':{'python':sys.version.split()[0],'numpy':np.__version__,'sympy':s.__version__},'pencil_characteristic':str(char),'pencil_increments':{'first':float(inc[0]),'last':float(inc[-1]),'limit':float(2*period)},'criticality':rows,'local_tilt_scenarios':[{'t':u,'delta_log_tilt':2*.001*u} for u in [1,3,5]],'upstream_tests_run':False},indent=2))
