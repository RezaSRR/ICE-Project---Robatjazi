import numpy as np
import matplotlib.pyplot as plt

P1 = 100  # kPa
T1 = 300  # K
r_comp = 14.57 
r_exp = 17.0   

gamma = 1.4
R = 0.287    # kJ/kg.K
c_v = 0.718  # kJ/kg.K
c_p = 1.005  # kJ/kg.K

v1 = R * T1 / P1  # m^3/kg

#  Atkinson Cycle States

# State 1 (Start of compression)
v1_atk = v1
P1_atk = P1

# State 2 (End of isentropic compression)
v2_atk = v1_atk / r_comp
P2_atk = P1_atk * (r_comp ** gamma)
T2_atk = T1 * (r_comp ** (gamma - 1))

# State 4 (End of isentropic expansion)
P4_atk = P1_atk

# State 3 (End of constant volume heat addition)
v3_atk = v2_atk
v4_atk = v3_atk * r_exp
P3_atk = P4_atk * (r_exp ** gamma)
T3_atk = T2_atk * (P3_atk / P2_atk)

# State 4 Temperature
T4_atk = T3_atk * ((v3_atk / v4_atk) ** (gamma - 1))


# Calculate Work, Efficiency, and Heat

# Heat Input (Constant Volume)
Q_in = c_v * (T3_atk - T2_atk)

# Heat Rejection (Constant Pressure from 4 to 1)
Q_out = c_p * (T4_atk - T1)

# Net Work and Thermal Efficiency
W_net = Q_in - Q_out
eta_th = W_net / Q_in

print(f"--- Atkinson Cycle Results ---")
print(f"Compression Ratio:  {r_comp:.2f}")
print(f"Expansion Ratio:    {r_exp:.2f}")
print(f"Peak Cycle Temp:    {T3_atk:.2f} K")
print(f"Heat Input (Q_in):  {Q_in:.2f} kJ/kg")
print(f"Net Work (W_net):   {W_net:.2f} kJ/kg")
print(f"Thermal Efficiency: {eta_th * 100:.2f} %")

def isentropic_path(v_start, v_end, P_start):
    v_path = np.linspace(v_start, v_end, 100)
    P_path = P_start * ((v_start / v_path) ** gamma)
    return v_path, P_path

plt.figure(figsize=(10, 7))

v_comp, p_comp = isentropic_path(v1_atk, v2_atk, P1_atk)
v_exp, p_exp = isentropic_path(v3_atk, v4_atk, P3_atk)

plt.plot(v_comp, p_comp, 'b-', label='Isentropic Compression (1-2)', linewidth=2)
plt.plot([v2_atk, v3_atk], [P2_atk, P3_atk], 'r-', label='Const Volume Heat Add. (2-3)', linewidth=2)
plt.plot(v_exp, p_exp, 'g-', label='Isentropic Expansion (3-4)', linewidth=2)
plt.plot([v4_atk, v1_atk], [P4_atk, P1_atk], 'k-', label='Const Pressure Heat Rej. (4-1)', linewidth=2)

v_states = [v1_atk, v2_atk, v3_atk, v4_atk]
p_states = [P1_atk, P2_atk, P3_atk, P4_atk]
plt.scatter(v_states, p_states, color='black', zorder=5)

for i, txt in enumerate(['1', '2', '3', '4']):
    plt.annotate(txt, (v_states[i], p_states[i]), textcoords="offset points", xytext=(5,5), ha='center', fontsize=12, fontweight='bold')

plt.title(f'P-V Diagram: Ideal Atkinson Cycle (r_c = {r_comp})', fontsize=14)
plt.xlabel('Specific Volume (m$^3$/kg)', fontsize=12)
plt.ylabel('Pressure (kPa)', fontsize=12)
plt.legend(fontsize=12)
plt.grid(True, linestyle=':', alpha=0.7)
plt.tight_layout()

plt.show()