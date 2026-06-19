import numpy as np
import matplotlib.pyplot as plt

A1 = 1.8e11          # m^3/kmol.s
Ea_over_R = 38370    # K

t = np.linspace(0, 0.005, 200) 

T_peaks = {
    'Otto': 2650,
    'Atkinson': 2620,
    'Dual': 2500,
    'Diesel': 2100
}

# kmol/m^3
N2_conc = 0.65
O_conc_base = 1.5e-4

# Compute NOx Formation Over Time
nox_results = {}

for cycle, T_peak in T_peaks.items():
    T_profile = T_peak * np.exp(-120 * t) 
    
    k1 = A1 * np.exp(-Ea_over_R / T_profile)
    
    O_conc = O_conc_base * (T_profile / 2500)**3 
    
    # Differential rate: d[NO]/dt = 2 * k1 * [N2] * [O]
    dNO_dt = 2 * k1 * N2_conc * O_conc
    
    NO_conc = np.cumsum(dNO_dt) * (t[1] - t[0])
    
    # Convert to ppm 
    nox_results[cycle] = (NO_conc / 0.85) * 1e6

plt.figure(figsize=(10, 6))
colors = {'Otto': 'darkred', 'Atkinson': 'orange', 'Dual': 'blue', 'Diesel': 'green'}
styles = {'Otto': '-', 'Atkinson': '-.', 'Dual': '--', 'Diesel': ':'}

for cycle, nox_ppm in nox_results.items():
    plt.plot(t * 1000, nox_ppm, label=f'{cycle} Cycle (Peak T = {T_peaks[cycle]} K)', 
             color=colors[cycle], linestyle=styles[cycle], linewidth=2.5)

plt.title('Thermal NOx Formation Comparison via Zeldovich Mechanism', fontsize=14, pad=15)
plt.xlabel('Time After Combustion/TDC (ms)', fontsize=12)
plt.ylabel('Cumulative NOx Concentration (ppm)', fontsize=12)
plt.grid(True, linestyle=':', alpha=0.6)
plt.legend(loc='upper left', fontsize=11)
plt.tight_layout()
plt.show()