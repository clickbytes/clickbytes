"""Exact controls for lab T03 protocol; no upstream test suite claimed."""
import sympy as s
from math import factorial

k,m,t,z=s.symbols('k m t z')
A,B,C=s.symbols('A B C', real=True)
D,E,F=s.symbols('D E F', real=True)
X=s.Matrix([k,m]); M=s.Matrix([[A,B],[B,C]])
H=s.Matrix([[D,E],[E,F]])
Q=(X.T*M*X)[0]
assert s.expand((X.T*M*H.adjugate()*M*X)[0]-Q*s.trace(M.adjugate()*H)+M.det()*(X.T*H*X)[0])==0
print('PASS general symmetric 2x2 adjugate identity')
# D1-082: chain rule for arccos, det of f' H + f'' gg^T.
p,q,g,h=s.symbols('p q g h')
G=s.Matrix([g,h])
assert s.expand((p*H+q*G*G.T).det()-p**2*H.det()-p*q*(G.T*H.adjugate()*G)[0])==0
print('PASS Hessian composition identity (arccos numerator follows by substitution)')
# D1-127: independent Laurent multiplication, symbolic coin factors.
ca,cb,cc,cd,sa,sb,sc,sd=s.symbols('ca cb cc cd sa sb sc sd')
def coin(c,sn): return s.Matrix([[c,-s.I*sn],[-s.I*sn,c]])
plus=s.diag(1,z); minus=s.diag(1/z,1)
W=lambda c1,s1,c2,s2: plus*coin(c2,s2)*minus*coin(c1,s1)
u=s.expand(s.trace(W(cc,sc,cd,sd)*W(ca,sa,cb,sb))/2)
AA=ca*cb*cc*cd; BB=(sa*cc+ca*sc)*(sb*cd+cb*sd)
rest=s.expand(u.subs(z,1))
expected=rest+AA*((z*z+z**-2)/2-1)-BB*((z+z**-1)/2-1)
assert s.expand(u-expected)==0
print('PASS D1-127 exact Laurent half-trace, all symbolic coin factors')
# Rest normalization via commuting exp(-i angle X); at zero mass each W=diag(z^-1,z).
assert s.expand(u.subs({ca:1,cb:1,cc:1,cd:1,sa:0,sb:0,sc:0,sd:0})-(z*z+z**-2)/2)==0
print('PASS D1-127 zero-mass axis; v0=2, rest axis cos(m) by commuting coins')

def N(u):
    g=s.Matrix([s.diff(u,k),s.diff(u,m)]); h=s.hessian(u,(k,m))
    return (1-u*u)*h.det()+u*(g.T*h.adjugate()*g)[0]
# Taylor tests. Truncation sufficient for homogeneous degrees through d, since u has no linear term.
for d in range(3,7):
    q0=2*k*k+2*k*m+3*m*m # positive-definite A, det=5
    u0=sum((-1)**j*q0**j/s.Integer(factorial(2*j)) for j in range(d//2+1))
    h0=k**d+2*k*m**(d-1)-3*m**d
    # Substitute scale t and truncate before expanding all products.
    def radial_coeff(expr):
        return s.Poly(s.expand(expr.subs({k:t*k,m:t*m}, simultaneous=True)),t)
    delta=radial_coeff(N(u0+h0)-N(u0))
    assert all(s.expand(delta.nth(j))==0 for j in range(d))
    assert s.expand(delta.nth(d)+5*(d-1)*(d-2)*h0)==0
    assert all(s.expand(radial_coeff(N(u0)).nth(j))==0 for j in range(d+1))
    print(f'PASS degree {d}: leading correction = -5*{d-1}*{d-2} h; cone control')
# Lattice control, Taylor truncation through degree four.
ul=1-(k*k+m*m)/2+(k**4+m**4)/24+k*k*m*m/4
p=s.Poly(s.expand(N(ul).subs({k:t*k,m:t*m},simultaneous=True)),t)
assert all(s.expand(p.nth(j))==0 for j in range(4))
assert s.expand(p.nth(4)+k*k*m*m)==0
assert s.simplify(N(s.cos(m)))==0
print('PASS lattice control N_4 = -k^2 m^2; degenerate cos(m) control N=0')
# Q evaluated after real-period shift at complex root; exact general positive matrix.
r,L=s.symbols('r L', positive=True)
kstar=(-B+s.I*r)*m/A
assert s.simplify((Q.subs(k,kstar+L)-Q.subs(k,kstar)).expand()-(A*L**2+2*s.I*L*r*m))==0
print('PASS complex momentum shift identity; Im Q shift = 2 L sqrt(det A) m')
print('All 10 grouped symbolic control checks passed; no upstream test suite run.')
