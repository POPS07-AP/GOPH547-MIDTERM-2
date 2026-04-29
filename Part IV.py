import numpy as np
import matplotlib.pyplot as plt

#PART IV

# ============================================================================
# Data from the exam (5x5 grids)
# ============================================================================

# Gravity anomaly g_z [mGal]
gravity_data = np.array([
    [4, 367, 466, 404, 3],
    [364, 820, 882, 731, 379],
    [524, 864, 1059, 884, 458],
    [402, 688, 806, 713, 354],
    [1, 397, 483, 386, 10]
])

# Elevation z [m]
elevation_data = np.array([
    [1666, 1593, 1412, 1096, 1450],
    [1065, 1912,  1346,  1782, 1497],
    [1271, 1099, 1700, 1155,  1847],
    [1541, 1982,  1754, 1335, 1793],
    [1268, 1657,  1376, 1400,  1529]
])

# Grid spacing
dx = 50.0  # meters
dy = 50.0  # meters

# Coordinates
x_coords = np.arange(0, 250, dx)  # 0, 50, 100, 150, 200
y_coords = np.arange(0, 250, dy)

# Constants
G = 6.67430e-11
rho_B = 1750.0  # Bouguer density (kg/m^3), since 1.75 g/cm^3 = 1750 kg/m^3
z_datum = 1500.0  # meters

# Free air gradient (mGal/m)
FAC_gradient = 0.3086

# Bouguer plate constant: 2πGρ * 1e5 to get mGal when ρ in kg/m^3, thickness in m
# Actually: BPC = -2πG ρ * thickness * 1e5 (to convert to mGal)
BPC_const = -2 * np.pi * G * rho_B * 1e5  # mGal per meter of thickness

# ============================================================================
# Part IV(a): Corrections at point X=150, Y=150 (index row=3, col=3 in 0-based)
# 0-based indexing: X=150 is col=3, Y=150 is row=3
# ============================================================================

row, col = 3, 3  # Y=150, X=150
z_point = elevation_data[row, col]
print(f"Part IV(a): Point at X=150, Y=150")
print(f"Elevation at point = {z_point} m")

# Free air correction (FAC)
FAC = FAC_gradient * (z_datum - z_point)
print(f"Free air correction = {FAC:.2f} mGal")

# Bouguer plate correction (BPC)
BPC = BPC_const * (z_datum - z_point)
print(f"Bouguer plate correction = {BPC:.2f} mGal")

# Terrain correction (approximate using nearby points)
# Simple method: average effect of surrounding points relative to datum
# More accurate would use Hammer zones, but here approximate:
neighbors = [
    elevation_data[row-1, col] if row>0 else z_point,
    elevation_data[row+1, col] if row<4 else z_point,
    elevation_data[row, col-1] if col>0 else z_point,
    elevation_data[row, col+1] if col<4 else z_point
]
avg_neighbor_elev = np.mean(neighbors)
# Terrain correction is positive and roughly proportional to elevation difference
TC_approx = 0.05 * abs(z_point - avg_neighbor_elev)  # rough approximation
print(f"Terrain correction (approx) = {TC_approx:.2f} mGal\n")

# ============================================================================
# Part IV(b): Excess mass, horizontal derivative, Smith's rule
# ============================================================================

print("Part IV(b):")

# Convert gravity from mGal to m/s^2
gravity_ms2 = gravity_data * 1e-5

# Integrate over area to get excess mass
# Using trapezoidal rule in 2D
area_element = dx * dy
integral = np.sum(gravity_ms2) * area_element
M_excess = integral / (2 * np.pi * G)  # from Gauss: M = (1/(2πG)) ∫Δg dA
print(f"Excess mass (from Gauss's law) = {M_excess:.3e} kg")

# Maximum horizontal derivative
# Compute gradients in x and y directions
grad_x = np.zeros_like(gravity_data)
grad_y = np.zeros_like(gravity_data)
for i in range(5):
    for j in range(5):
        if j < 4:
            grad_x[i, j] = abs(gravity_data[i, j+1] - gravity_data[i, j]) / dx
        if i < 4:
            grad_y[i, j] = abs(gravity_data[i+1, j] - gravity_data[i, j]) / dy

max_grad = max(np.max(grad_x), np.max(grad_y))
print(f"Maximum horizontal derivative = {max_grad:.2f} mGal/m")

# Smith's rule: z_max ≈ Δg_max / |∇h g|_max
# Find maximum gravity anomaly
g_max = np.max(gravity_data)
z_max_smith = g_max / max_grad
print(f"Maximum depth (Smith's rule) = {z_max_smith:.1f} m\n")

# ============================================================================
# Part IV(c): Explanation only (no computation needed)
# ============================================================================

print("Part IV(c):")
print("Survey steps for free air gradient measurement (Lab #3):")
print("1. Set up relative gravimeter at base station (ground floor).")
print("2. Measure gravity at multiple heights (e.g., each floor of building).")
print("3. Record time of each reading for drift correction.")
print("4. Return to base station periodically to measure drift.")
print("5. Correct readings for drift (linear interpolation between base stations).")
print("6. Convert meter readings to mGal using calibration constant.")
print("7. Plot corrected gravity vs. height.")
print("8. Fit linear regression: slope = observed free air gradient.")
print("Assumptions: No horizontal gravity variation, drift linear in time,")
print("building mass negligible compared to Earth.\n")

# ============================================================================
# Part IV(d) [BONUS]: Upward/downward continuation
# ============================================================================

print("Part IV(d) [BONUS]:")

# Point at (X=50, Y=50) -> row=1, col=1 in 0-based
row_pt, col_pt = 1, 1
g_obs = gravity_data[row_pt, col_pt]
print(f"Observed g_z at (50,50,1500) = {g_obs} mGal")

# Simple continuation using point source approximation
# g(z) ∝ 1/(z + depth)^2, but here we just use ratio of squares
z0 = 1500.0
z_up = 1550.0
z_down = 1450.0

# Approximate using power law g ∝ 1/r^2, with r = depth to source
# If source depth ~ z0 (approx), then:
g_up = g_obs * (z0**2) / (z_up**2)
g_down = g_obs * (z0**2) / (z_down**2)

print(f"Upward continued to 1550 m: g_z = {g_up:.2f} mGal")
print(f"Downward continued to 1450 m: g_z = {g_down:.2f} mGal")

# More accurate: use average of surrounding points to estimate upward continuation
# (simple average of 4 neighbors for upward)
neighbors_g = [
    gravity_data[row_pt-1, col_pt] if row_pt>0 else g_obs,
    gravity_data[row_pt+1, col_pt] if row_pt<4 else g_obs,
    gravity_data[row_pt, col_pt-1] if col_pt>0 else g_obs,
    gravity_data[row_pt, col_pt+1] if col_pt<4 else g_obs
]
g_up_avg = np.mean(neighbors_g)
print(f"Alternative upward continuation (neighbor avg) = {g_up_avg:.2f} mGal")