#Please install the sympy package before running my code
import sympy as sp
import numpy as np

print("=" * 70)
print("Part III - Gravity theory, gravitational flux and equivalent surface density")
print("=" * 70)

# ============================================================================
# Part III(a): Gravitational potential U(x, y) at z = 0 (SYMBOLIC)
# ============================================================================

print("\nPart III(a): Gravitational potential U(x, y)")

# Define symbols
G_sym = sp.Symbol('G', positive=True, real=True)
x, y = sp.symbols('x y', real=True)

# Masses [kg]
m1, m2, m3 = 2250, 5135, 1860

# Positions [m] (x, y, z)
x1, y1, z1 = 425,  125, -35
x2, y2, z2 = -140, -40, -45
x3, y3, z3 = 50,   24,  -60

# Distance from observation point (x, y, 0) to each mass
r1 = sp.sqrt((x - x1)**2 + (y - y1)**2 + z1**2)
r2 = sp.sqrt((x - x2)**2 + (y - y2)**2 + z2**2)
r3 = sp.sqrt((x - x3)**2 + (y - y3)**2 + z3**2)

# Gravitational potential U(x, y) = -G * sum(m_i / r_i)
U_expr = -G_sym * (m1 / r1 + m2 / r2 + m3 / r3)

print("\nU(x, y) = ")
sp.pprint(U_expr, use_unicode=True)

# ============================================================================
# Part III(b): Vertical gravity effect g_z(x, y) at z = 0 (SYMBOLIC)
# ============================================================================

print("\n" + "=" * 70)
print("Part III(b): Vertical gravity effect g_z(x, y)")

# g_z = -∂U/∂z, but direct formula: g_z = G * m * (z_obs - z_source) / r^3
# At z_obs = 0: g_z = -G * m * z_source / r^3
gz_expr = -G_sym * (m1 * z1 / r1**3 + m2 * z2 / r2**3 + m3 * z3 / r3**3)

print("\ng_z(x, y) = ")
sp.pprint(gz_expr, use_unicode=True)

# ============================================================================
# Part III(c): Numerical computation at point (40, 50, 0)
# ============================================================================

print("\n" + "=" * 70)
print("Part III(c): Numerical values at point (40, 50, 0)")

# Numerical constants
G_num = 6.67430e-11  # m^3 kg^-1 s^-2

# Masses and positions as numpy arrays (same as above)
masses = np.array([2250.0, 5135.0, 1860.0])
positions = np.array([
    [425.0,  125.0, -35.0],
    [-140.0, -40.0, -45.0],
    [ 50.0,   24.0, -60.0]
])

# Observation point
x0, y0, z0 = 40.0, 50.0, 0.0

# Function to compute U numerically
def compute_U(x, y, z, G, masses, positions):
    U = 0.0
    for i, m in enumerate(masses):
        dx = x - positions[i, 0]
        dy = y - positions[i, 1]
        dz = z - positions[i, 2]
        r = np.sqrt(dx**2 + dy**2 + dz**2)
        U += -G * m / r
    return U

# Function to compute g_z numerically
def compute_gz(x, y, z, G, masses, positions):
    gz = 0.0
    for i, m in enumerate(masses):
        dx = x - positions[i, 0]
        dy = y - positions[i, 1]
        dz = z - positions[i, 2]
        r = np.sqrt(dx**2 + dy**2 + dz**2)
        gz += G * m * dz / (r**3)
    return gz

U_val = compute_U(x0, y0, z0, G_num, masses, positions)
gz_val = compute_gz(x0, y0, z0, G_num, masses, positions)

print(f"\nObservation point: ({x0}, {y0}, {z0}) m")
print(f"Gravitational potential U = {U_val:.4e} J/kg")
print(f"Vertical gravity g_z = {gz_val:.4e} m/s²")
print(f"g_z in mGal = {gz_val / 1e-5:.6f} mGal")

# ============================================================================
# Part III(d): Total gravity flux through surface S and equivalent surface density
# ============================================================================

print("\n" + "=" * 70)
print("Part III(d): Gravity flux and equivalent surface density")

# Radius of hemisphere
R = 500.0  # m

# Total enclosed mass
M_total = np.sum(masses)
print(f"\nTotal enclosed mass = {M_total} kg")

# Gauss's law for gravity: flux = -4π G M_inside
flux = -4 * np.pi * G_num * M_total
print(f"Total gravity flux through closed surface S = {flux:.4e} m³/s²")

# Volume of hemisphere (closed surface includes curved part + base disk)
V_hemisphere = (2.0/3.0) * np.pi * R**3
print(f"Volume of hemisphere = {V_hemisphere:.4e} m³")

# Equivalent surface density ρ* = M_inside / V
rho_star = M_total / V_hemisphere
print(f"Equivalent surface density ρ* = {rho_star:.4e} kg/m³")

print("\nComparison to actual density of mass anomalies:")
print("The actual masses are point masses → infinite density at their locations.")
print("ρ* represents the average density over the entire hemisphere volume,")
print("which is much smaller because most of the volume contains no mass.")
print(f"ρ* = {rho_star:.4e} kg/m³ is essentially zero compared to typical rock densities (2000-3000 kg/m³).")