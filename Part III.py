import numpy as np

#PART III
# Constants
G = 6.67430e-11  # gravitational constant (m^3 kg^-1 s^-2)

# Masses and their positions (x, y, z) in meters
masses = np.array([2250, 5135, 1860])  # kg
positions = np.array([
    [425,  125, -35],   # mass 1
    [-140, -40, -45],   # mass 2
    [ 50,  24, -60]     # mass 3
])

# Observation point (x, y, z) for part (c)
obs_point = np.array([40, 50, 0])

# ============================================================================
# Part III(a): Gravitational potential U(x,y) expression (symbolic, but numeric here)
# ============================================================================

def gravitational_potential(x, y, z, masses, positions):
    """
    Compute total gravitational potential U at (x,y,z) due to all masses.
    U = -G * sum(m_i / r_i)
    """
    U = 0.0
    for i, m in enumerate(masses):
        dx = x - positions[i, 0]
        dy = y - positions[i, 1]
        dz = z - positions[i, 2]
        r = np.sqrt(dx**2 + dy**2 + dz**2)
        U += -G * m / r
    return U

print("Part III(a):")
print("Expression derived analytically (see solution).")
print("Numeric evaluation at (40,50,0) will be shown in (c).\n")

# ============================================================================
# Part III(b): Vertical gravity effect g_z(x,y)
# ============================================================================

def vertical_gravity(x, y, z, masses, positions):
    """
    Compute vertical component of gravity g_z at (x,y,z).
    g_z = -G * sum( m_i * (z - z_i) / r_i^3 )
    For z=0 observation: g_z = -G * sum( m_i * (-z_i) / r_i^3 ) = +G * sum( m_i * z_i / r_i^3 )
    but careful with sign: standard formula g_z = G * m * (z_obs - z_source) / r^3
    """
    gz = 0.0
    for i, m in enumerate(masses):
        dx = x - positions[i, 0]
        dy = y - positions[i, 1]
        dz = z - positions[i, 2]  # z_obs - z_source
        r = np.sqrt(dx**2 + dy**2 + dz**2)
        gz += G * m * dz / (r**3)
    return gz

print("Part III(b):")
print("Expression derived analytically (see solution).\n")

# ============================================================================
# Part III(c): Compute U and g_z at (40, 50, 0)
# ============================================================================

x0, y0, z0 = obs_point
U_val = gravitational_potential(x0, y0, z0, masses, positions)
gz_val = vertical_gravity(x0, y0, z0, masses, positions)

print("Part III(c):")
print(f"Observation point: ({x0}, {y0}, {z0}) m")
print(f"Gravitational potential U = {U_val:.3e} J/kg")
print(f"Vertical gravity g_z = {gz_val:.3e} m/s^2")
print(f"g_z in mGal = {gz_val / 1e-5:.6f} mGal\n")

# ============================================================================
# Part III(d): Total gravity flux through hemispherical surface S and ρ*
# ============================================================================

# Radius of hemisphere
R = 500.0  # meters

# Total enclosed mass
M_total = np.sum(masses)
print(f"Total enclosed mass = {M_total} kg")

# Gauss's law: flux = -4π G M_inside
flux = -4 * np.pi * G * M_total
print(f"Total gravity flux through closed surface S = {flux:.3e} m^3/s^2")

# Volume of hemisphere (not full sphere)
V_hemisphere = (2/3) * np.pi * R**3
print(f"Volume of hemisphere = {V_hemisphere:.3e} m^3")

# Equivalent surface density ρ* = M_inside / V
rho_star = M_total / V_hemisphere
print(f"Equivalent surface density ρ* = {rho_star:.3e} kg/m^3")

print("\nComparison: The actual masses are point masses (infinite density).")
print("ρ* represents the average density over the entire hemisphere volume,")
print("which is much smaller because most of the volume is empty.")