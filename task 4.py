import numpy as np
import matplotlib.pyplot as plt

# 1. PLOT 1: Valve Lift Profile
theta = np.linspace(0, 720, 1000)
evo, evc = 140, 370  # Exhaust opens/closes
ivo, ivc = 350, 580  # Intake opens/closes
max_lift = 10        # mm

def valve_lift(theta, open_angle, close_angle, lift_max):
    lift = np.zeros_like(theta)
    duration = close_angle - open_angle
    for i, t in enumerate(theta):
        t_adj = t
        if open_angle > close_angle and t < close_angle:
            t_adj += 720
        if open_angle <= t_adj <= open_angle + duration:
            lift[i] = lift_max * (np.sin(np.pi * (t_adj - open_angle) / duration) ** 2)
    return lift

exhaust_lift = valve_lift(theta, evo, evc, max_lift)
intake_lift = valve_lift(theta, ivo, ivc, max_lift)

plt.figure(num=1, figsize=(10, 5))
plt.plot(theta, exhaust_lift, 'r-', linewidth=2.5, label='Exhaust Valve')
plt.plot(theta, intake_lift, 'b-', linewidth=2.5, label='Intake Valve')
plt.axvline(x=360, color='k', linestyle='--', alpha=0.5)
plt.text(365, 8, 'Valve Overlap', fontsize=11, fontweight='bold')
plt.title('Valve Lift Profile vs. Crankshaft Angle', fontsize=14, pad=15)
plt.xlabel('Crankshaft Angle (Degrees)', fontsize=12)
plt.ylabel('Valve Lift (mm)', fontsize=12)
plt.xlim(0, 720)
plt.ylim(0, 11)
plt.xticks(np.arange(0, 721, 90))
plt.legend(loc='upper right', fontsize=11)
plt.grid(True, linestyle=':', alpha=0.7)
plt.tight_layout()


# 2. PLOT 2: Compressible Flow (Varying Upstream Pressure)
P_down = 105000  # kP
Tt = 300         # K
gamma = 1.4      
R = 287          # J/kg.K
CdA = 1e-4       # m^2

P_up = np.linspace(105000, 300000, 500)
PR = P_down / P_up  
PR_critical = (2 / (gamma + 1)) ** (gamma / (gamma - 1)) # Approx 0.528

Vt = np.zeros_like(P_up)
m_dot = np.zeros_like(P_up)

for i, p_up_val in enumerate(P_up):
    pr = PR[i]
    if pr > PR_critical:
        # Subsonic Region
        M = np.sqrt((2 / (gamma - 1)) * (pr**(-(gamma - 1) / gamma) - 1))
        # Throat temperature
        T_throat = Tt / (1 + ((gamma - 1) / 2) * M**2)
        # Throat velocity
        Vt[i] = M * np.sqrt(gamma * R * T_throat)
        # Throat density (pressure at throat equals downstream in subsonic)
        rho_throat = P_down / (R * T_throat)
        m_dot[i] = CdA * rho_throat * Vt[i]
    else:
        # Sonic (Choked) Region
        T_throat_sonic = Tt * (2 / (gamma + 1))
        Vt[i] = np.sqrt(gamma * R * T_throat_sonic)
        # Throat pressure is dictated by upstream pressure and critical ratio
        P_throat_sonic = p_up_val * PR_critical
        rho_throat_sonic = P_throat_sonic / (R * T_throat_sonic)
        m_dot[i] = CdA * rho_throat_sonic * Vt[i]

fig, ax1 = plt.subplots(num=2, figsize=(10, 6))

line1 = ax1.plot(P_up / 1000, Vt, 'g-', linewidth=2.5, label='Throat Velocity ($V_t$)')
ax1.set_xlabel('Varying Upstream Pressure ($P_{up}$) [kPa]', fontsize=12)
ax1.set_ylabel('Velocity (m/s)', color='g', fontsize=12)
ax1.tick_params(axis='y', labelcolor='g')

ax2 = ax1.twinx()
line2 = ax2.plot(P_up / 1000, m_dot * 1000, 'm-', linewidth=2.5, label='Mass Flow Rate ($\dot{m}$)')
ax2.set_ylabel('Mass Flow Rate (g/s)', color='m', fontsize=12)
ax2.tick_params(axis='y', labelcolor='m')

# The threshold where P_down / P_up = 0.528
critical_up_pressure_kpa = P_down / PR_critical / 1000

ax1.axvspan(105, critical_up_pressure_kpa, color='blue', alpha=0.08)
ax1.axvspan(critical_up_pressure_kpa, 300, color='red', alpha=0.08)

ax1.axvline(x=critical_up_pressure_kpa, color='black', linestyle=':', linewidth=1.5)
ax1.text(critical_up_pressure_kpa + 2, 100, f'Choked Flow Boundary\n({critical_up_pressure_kpa:.1f} kPa)', 
         rotation=90, fontsize=10, fontweight='bold')

ax1.text(145, 50, 'SUBSONIC\nREGION', color='darkblue', fontsize=11, fontweight='bold', ha='center')
ax1.text(250, 50, 'SONIC / CHOKED\nREGION', color='darkred', fontsize=11, fontweight='bold', ha='center')

plt.title('Gas Exchange Flow vs. Varying Upstream Pressure', fontsize=13, pad=15)
ax1.set_xlim(105, 300) 
ax1.grid(True, linestyle=':', alpha=0.5)

lines = line1 + line2
labels = [l.get_label() for l in lines]
ax1.legend(lines, labels, loc='upper left', fontsize=11)

plt.tight_layout()
plt.show()