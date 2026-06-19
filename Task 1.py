import numpy as np
import matplotlib.pyplot as plt

P1 = 100  # kPa
T1 = 300  # K
r_p = 1.7  # Pressure ratio for Dual cycle
T_max_limit = 2500  # K

gamma = 1.4
R = 0.287  # kJ/kg.K
c_v = 0.718  # kJ/kg.K
c_p = 1.005  # kJ/kg.K

v1 = R * T1 / P1  # m^3/kg

r_array = np.linspace(12, 18, 1000)
optimal_r = 12
max_valid_T4 = 0

for r in r_array:
    r_c_test = 1 + 0.05 * (r - 1)
    T2_test = T1 * (r ** (gamma - 1))
    T3_test = T2_test * r_p
    T4_test = T3_test * r_c_test
    
    if T4_test <= T_max_limit:
        optimal_r = r
        max_valid_T4 = T4_test

print(f"Optimal Compression Ratio: {optimal_r:.2f}")
print(f"Max Dual Cycle Temperature: {max_valid_T4:.2f} K")

# Calculate Dual Cycle States

# State 1
v1_dual = v1
P1_dual = P1

# State 2 (Isentropic Compression)
v2_dual = v1_dual / optimal_r
P2_dual = P1_dual * (optimal_r ** gamma)
T2_dual = T1 * (optimal_r ** (gamma - 1))

# State 3 (Constant Volume Heat Addition)
v3_dual = v2_dual
P3_dual = P2_dual * r_p
T3_dual = T2_dual * r_p

# State 4 (Constant Pressure Heat Addition)
r_c_dual = 1 + 0.05 * (optimal_r - 1)
v4_dual = v3_dual * r_c_dual
P4_dual = P3_dual
T4_dual = T3_dual * r_c_dual

# State 5 (Isentropic Expansion)
v5_dual = v1_dual
P5_dual = P4_dual * ((v4_dual / v5_dual) ** gamma)

# Calculate Total Heat Input (Q_in)
Q_in_dual = c_v * (T3_dual - T2_dual) + c_p * (T4_dual - T3_dual)
print(f"Total Heat Input (Q_in): {Q_in_dual:.2f} kJ/kg")

# Calculate Otto Cycle States
v1_otto = v1_dual
P1_otto = P1_dual
v2_otto = v2_dual
P2_otto = P2_dual
T2_otto = T2_dual

T3_otto = T2_otto + (Q_in_dual / c_v)
v3_otto = v2_otto
P3_otto = P2_otto * (T3_otto / T2_otto)

v4_otto = v1_otto
P4_otto = P3_otto * ((v3_otto / v4_otto) ** gamma)

# Calculate Diesel Cycle States

v1_diesel = v1_dual
P1_diesel = P1_dual
v2_diesel = v2_dual
P2_diesel = P2_dual
T2_diesel = T2_dual

T3_diesel = T2_diesel + (Q_in_dual / c_p)
P3_diesel = P2_diesel
v3_diesel = v2_diesel * (T3_diesel / T2_diesel)

v4_diesel = v1_diesel
P4_diesel = P3_diesel * ((v3_diesel / v4_diesel) ** gamma)

def isentropic_path(v_start, v_end, P_start):
    v_path = np.linspace(v_start, v_end, 100)
    P_path = P_start * ((v_start / v_path) ** gamma)
    return v_path, P_path

plt.figure(figsize=(10, 7))

v_comp, p_comp = isentropic_path(v1_dual, v2_dual, P1_dual)
v_exp_dual, p_exp_dual = isentropic_path(v4_dual, v5_dual, P4_dual)

plt.plot(v_comp, p_comp, 'b-', label='Dual Cycle', linewidth=2)
plt.plot([v2_dual, v3_dual], [P2_dual, P3_dual], 'b-', linewidth=2)
plt.plot([v3_dual, v4_dual], [P3_dual, P4_dual], 'b-', linewidth=2)
plt.plot(v_exp_dual, p_exp_dual, 'b-', linewidth=2)
plt.plot([v5_dual, v1_dual], [P5_dual, P1_dual], 'b-', linewidth=2)

v_exp_otto, p_exp_otto = isentropic_path(v3_otto, v4_otto, P3_otto)

plt.plot(v_comp, p_comp, 'r--', label='Otto Cycle', linewidth=2)
plt.plot([v2_otto, v3_otto], [P2_otto, P3_otto], 'r--', linewidth=2)
plt.plot(v_exp_otto, p_exp_otto, 'r--', linewidth=2)
plt.plot([v4_otto, v1_otto], [P4_otto, P1_otto], 'r--', linewidth=2)

v_exp_diesel, p_exp_diesel = isentropic_path(v3_diesel, v4_diesel, P3_diesel)

plt.plot(v_comp, p_comp, 'g-.', label='Diesel Cycle', linewidth=2)
plt.plot([v2_diesel, v3_diesel], [P2_diesel, P3_diesel], 'g-.', linewidth=2)
plt.plot(v_exp_diesel, p_exp_diesel, 'g-.', linewidth=2)
plt.plot([v4_diesel, v1_diesel], [P4_diesel, P1_diesel], 'g-.', linewidth=2)

plt.title('Comparative P-V Diagram: Dual, Otto, and Diesel Cycles', fontsize=14)
plt.xlabel('Specific Volume (m$^3$/kg)', fontsize=12)
plt.ylabel('Pressure (kPa)', fontsize=12)
plt.legend(fontsize=12)
plt.grid(True, linestyle=':', alpha=0.7)
plt.tight_layout()

plt.show()