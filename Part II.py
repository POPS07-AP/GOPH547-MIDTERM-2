#Please install the sympy package before running my code
import sympy as sp
import numpy as np

# PART II
# ============================================================================
# Part II(a): Scale factor h_theta and unit vector i_theta in spherical coords
# ============================================================================

# Define symbolic variables
r, theta, phi = sp.symbols('r theta phi', real=True, positive=True)

# Position vector in spherical coordinates
x = r * sp.sin(theta) * sp.cos(phi)
y = r * sp.sin(theta) * sp.sin(phi)
z = r * sp.cos(theta)

r_vec = sp.Matrix([x, y, z])

# Partial derivative with respect to theta
dr_dtheta = sp.simplify(r_vec.diff(theta))

# Scale factor h_theta = |dr/dtheta|
h_theta = sp.simplify(sp.sqrt(dr_dtheta.dot(dr_dtheta)))
print("Part II(a):")
print(f"h_theta = {h_theta}")

# Unit vector i_theta
i_theta = sp.simplify(dr_dtheta / h_theta)
print(f"i_theta = {i_theta.T}\n")

# ============================================================================
# Part II(b): Dot product expansion (symbolic verification)
# ============================================================================

# Define symbolic components
ax, ay, az, bx, by, bz = sp.symbols('ax ay az bx by bz')

# Unit vectors
i, j, k = sp.Matrix([1,0,0]), sp.Matrix([0,1,0]), sp.Matrix([0,0,1])

a = ax*i + ay*j + az*k
b = bx*i + by*j + bz*k

dot_product = sp.simplify(a.dot(b))
print("Part II(b):")
print(f"a · b = {dot_product}\n")

# ============================================================================
# Part II(c): Cross product as determinant and special case az=bz=0
# ============================================================================

cross_product = a.cross(b)
print("Part II(c):")
print(f"a × b = {cross_product}")

# Special case: az = 0, bz = 0
cross_special = cross_product.subs({az:0, bz:0})
print(f"When az = bz = 0: a × b = {cross_special}")
print("This points in the ±k direction only.\n")