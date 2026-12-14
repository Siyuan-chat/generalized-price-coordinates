"""Symbolic checks of Section 5 algebraic reductions; not a proof audit."""
import sympy as sp

a, z, h = sp.symbols("a z h", positive=True)

# p=1/3: t=a^3, R^2=(1+a)/(a^6+a).
R2 = (1+a)/(a**6+a)
P8 = 2*a**8-8*a**7+7*a**6-10*a**5+6*a**4-10*a**3+7*a**2-8*a+2
P4 = 2*z**4-8*z**3-z**2+14*z-4
eq = (a**-4-1)/(12*R2)+(1-a**2)/3-5*R2*(1-a**8)/8
factor = (1-a)*(a+1)**3/(24*a**3*(a**4-a**3+a**2-a+1))
assert sp.cancel(eq-factor*P8)==0
assert sp.cancel(P8/a**4-P4.subs(z,a+1/a))==0
assert sp.expand(P4.subs(z,2+h))==2*h**4+8*h**3-h**2-22*h-12

# At a stationary root: s^3=8/(243*d^3*T).
d3T=(1-a**6*R2)**2/a**2*((a**-4-1)/(4*R2)+sp.Rational(5,2)*(1-a**2))
s3=32*(z**2-z-1)**2/(243*(z**2-1)**2*(z**2-3*z+5))
s3=s3.subs(z,a+1/a)/(1/a-a)**3
assert sp.cancel(sp.Rational(8,243)/d3T-s3)==0

# p=1/2: recover Ritter's Proposition 3 algebraically.
R2=(1+a)/(a**4+a)
P6=5*a**6-23*a**5+7*a**4-38*a**3+7*a**2-23*a+5
eq=(a**-3-1)/(6*R2)+(1-a)/2-3*R2*(1-a**5)/5
assert sp.cancel(eq-(1-a)*P6/(30*a**2*(a**2-a+1)))==0
P3=5*z**3-23*z**2-8*z+8
assert sp.cancel(P6/a**3-P3.subs(z,a+1/a))==0
ritter_cubic=18*h**3+39*h**2+8*h-5
assert sp.expand(h**3*sp.cancel(P3.subs(z,1+1/h)))== -ritter_cubic or sp.cancel(h**3*P3.subs(z,1+1/h)+ritter_cubic)==0
old_z=a/(a**2-a+1)
d2T=(1-a**4*R2)/a*((a**-3-1)/(3*R2)+3*(1-a))
xi2=1/(4*d2T)
ritter_xi2=(1584*old_z**2+2046*old_z-535)/15360
numerator=sp.fraction(sp.cancel(xi2-ritter_xi2))[0]
assert sp.rem(numerator,P6,a)==0

# Numerical displays from uniquely specified algebraic roots.
root=sp.nroots(P4,n=35)[-1]
assert sp.im(root)==0 and root>2
s_cube=(32*(root**2-root-1)**2/(243*(root**2-4)**sp.Rational(3,2)*(root**2-1)**2*(root**2-3*root+5)))**sp.Rational(1,3)
root_half=sp.nroots(ritter_cubic,n=35)[-1]
assert 0<root_half<1
xi_half=sp.sqrt((1584*root_half**2+2046*root_half-535)/15360)
mu=sp.Rational(2,3)*(17**sp.Rational(1,4)-1)
print("cube-root threshold:",s_cube.evalf(18))
print("square-root permanent Xi:",xi_half.evalf(18))
print("transient auxiliary mu:",mu.evalf(18))
print("Symbolic identities passed; sharpness is proved in the manuscript.")
