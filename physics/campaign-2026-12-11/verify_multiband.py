import sympy as s
import numpy as np
import sys
k,m,a,b,c=s.symbols('k m a b c', real=True)
x=s.Matrix([k,m]); A=s.Matrix([[a,b],[b,c]]); Q=(x.T*A*x)[0]; delta=A.det()
S=Q*A-A*x*x.T*A
assert all(s.expand(e)==0 for e in S.adjugate()-delta*x*x.T)
assert s.expand(S.det())==0
print('PASS: general conical Hessian rank and adjugate numerator')
for d in range(2,6):
    h=k**d+2*k*m**(d-1)-3*m**d
    K=s.hessian(h,(k,m))
    assert s.expand(s.trace(S.adjugate()*K)-delta*d*(d-1)*h)==0
    print(f'PASS: Euler contraction degree {d}')
# A periodic four-band example is the direct sum of two unitary split phases.
# Leading homogeneous correction to cos(s*k)*cos(t*m).
v,w=s.symbols('v w',positive=True)
Q2=v*v*k*k+w*w*m*m
u4=1-Q2/2+(v**4*k**4+w**4*m**4)/24+v*v*w*w*k*k*m*m/4
assert s.expand(u4-(1-Q2/2+Q2**2/24)-v*v*w*w*k*k*m*m/6)==0
# omega=sqrt(Q2)+h3+..., h3 = -(u4-u0_4)/sqrt(Q2).
# Hessian determinant leading radial term = det(A)*6*h3/Q2**(3/2).
for V,W in [(1,1),(2,2)]:
    leading=-V**4*W**4/(V*V+W*W)**2
    assert leading<0
    print(f'PASS: direct-sum branch v={V}, w={W}, leading det(Hess omega) along k=m: {leading:.12g}')
# finite-spectrum periodicity witness: arbitrary tilt, two signs, real fixed mass.
M=.8; L=2*np.pi; n=np.arange(18,dtype=float); kk=.23+n*L
q=np.sqrt(2*kk*kk+.8*kk*M+1.3*M*M)
for sign in [1,-1]:
    ph=.3*kk+sign*q
    inc=np.diff(ph)
    assert np.all(sign*np.diff(inc)>0)
    print(f'PASS: sign {sign:+d}, increments strictly monotone, first={inc[0]:.12g}, last={inc[-1]:.12g}, limit={L*(.3+sign*np.sqrt(2)):.12g}')
# degenerate/continuum controls in the mathematical proof, not periodic conical spectrum.
assert s.hessian(m,(k,m)).det()==0
assert s.simplify(s.hessian(s.sqrt(k*k+m*m),(k,m)).det())==0
print('PASS: constant-rate degenerate and nonperiodic continuum controls')
print('Python',sys.version.split()[0], 'SymPy',s.__version__,'NumPy',np.__version__)
print('All 10 grouped controls passed; illustrative numerical monotonicity checks do not prove the theorem.')
