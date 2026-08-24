import numpy as np
import matplotlib.pyplot as plt

# =========================================================
# GIVEN VALUES
# =========================================================

C_values = [
    33.890e3,   # 33.890 kbps
    22.638e3,   # 22.638 kbps
    29.683e3,   # 29.683 kbps
    33.890e3    # 33.890 kbps
]

T_values = [
    273,        # K
    273,        # K
    800,        # K
    800         # K
]

k = 1.380649e-23       # Boltzmann constant


# =========================================================
# PART 1: N0 = kT
# =========================================================

print("\n")
print("=" * 80)
print("1. NOISE POWER SPECTRAL DENSITY")
print("=" * 80)

for i in range(4):

    C = C_values[i]
    T = T_values[i]

    N0 = k * T

    print(f"\nCase {i+1}")
    print(f"C  = {C/1000:.3f} kbps")
    print(f"T  = {T} K")
    print(f"N0 = kT")
    print(f"   = (1.380649 × 10^-23) × {T}")
    print(f"   = {N0:.6e} W/Hz")


# =========================================================
# PART 2: BANDWIDTH EFFICIENCY
#
# Rb/B = C/B
# =========================================================

print("\n")
print("=" * 80)
print("2. BANDWIDTH EFFICIENCY")
print("=" * 80)

# Choose some example bandwidths
B_values = [10e3, 20e3, 30e3, 40e3, 50e3, 75e3, 100e3]

for i in range(4):

    C = C_values[i]

    print(f"\nCase {i+1}: C = {C/1000:.3f} kbps")

    for B in B_values:

        Rb_B = C / B

        print(
            f"B = {B/1000:6.1f} kHz  "
            f"-> Rb/B = {Rb_B:.4f} bits/s/Hz"
        )


# =========================================================
# PART 3: SHANNON CAPACITY EQUATION
#
# C = B log2(1 + (Eb/N0)(Rb/B))
#
# =========================================================

print("\n")
print("=" * 80)
print("3. SHANNON CAPACITY EQUATION")
print("=" * 80)

print("""
C = B log2(1 + (Eb/N0)(Rb/B))
""")


# =========================================================
# PART 4: CALCULATE Eb/N0
#
# For Rb = C:
#
# Eb/N0 = (2^(C/B) - 1)/(C/B)
# =========================================================

print("\n")
print("=" * 80)
print("4. Eb/N0 CALCULATION")
print("=" * 80)

# Example bandwidths
B_values = [10e3, 20e3, 30e3, 40e3, 50e3, 75e3, 100e3]

for i in range(4):

    C = C_values[i]

    print(f"\nCase {i+1}: C = {C/1000:.3f} kbps")

    for B in B_values:

        # Bandwidth efficiency
        eta = C / B

        # Eb/N0 linear
        Eb_N0 = (2**eta - 1) / eta

        # Eb/N0 dB
        Eb_N0_dB = 10 * np.log10(Eb_N0)

        print(
            f"B = {B/1000:6.1f} kHz | "
            f"Rb/B = {eta:7.4f} | "
            f"Eb/N0 = {Eb_N0:9.4f} | "
            f"Eb/N0(dB) = {Eb_N0_dB:7.3f} dB"
        )


# =========================================================
# PART 5: CALCULATE ACTUAL Eb
#
# Eb = (Eb/N0) × N0
# =========================================================

print("\n")
print("=" * 80)
print("5. ACTUAL ENERGY PER BIT")
print("=" * 80)

for i in range(4):

    C = C_values[i]
    T = T_values[i]

    N0 = k * T

    print(f"\nCase {i+1}")
    print(f"C  = {C/1000:.3f} kbps")
    print(f"T  = {T} K")
    print(f"N0 = {N0:.6e} W/Hz")

    for Eb_N0_dB in [0, 5, 10, 15]:

        # Convert dB to linear
        Eb_N0 = 10**(Eb_N0_dB / 10)

        # Actual energy per bit
        Eb = Eb_N0 * N0

        print(
            f"Eb/N0 = {Eb_N0_dB:2d} dB | "
            f"Linear = {Eb_N0:8.4f} | "
            f"Eb = {Eb:.6e} J"
        )


# =========================================================
# PART 6: PLOT Eb/N0 vs Rb/B
#
# X-axis = Eb/N0 (dB)
# Y-axis = Rb/B
# =========================================================

Rb_B = np.linspace(0.001, 8.2, 2000)

# Shannon equation
Eb_N0_linear = (2**Rb_B - 1) / Rb_B

# Convert to dB
Eb_N0_dB = 10 * np.log10(Eb_N0_linear)


plt.figure(figsize=(10, 7))


# Plot all four C,T cases
for i in range(4):

    C = C_values[i]
    T = T_values[i]

    label = (
        f"Case {i+1}: "
        f"C={C/1000:.3f} kbps, "
        f"T={T} K"
    )

    plt.plot(
        Eb_N0_dB,
        Rb_B,
        linewidth=2,
        label=label
    )


# Shannon limit
plt.axvline(
    -1.59,
    linestyle="--",
    linewidth=1.5,
    label="Shannon limit = -1.59 dB"
)


# Graph settings
plt.xlabel(
    r"$E_b/N_0$ (dB)",
    fontsize=12
)

plt.ylabel(
    r"Bandwidth Efficiency $R_b/B$ (bits/s/Hz)",
    fontsize=12
)

plt.title(
    r"$E_b/N_0$ vs $R_b/B$",
    fontsize=14
)

plt.xlim(-2, 15)
plt.ylim(0, 8.2)

plt.grid(True, alpha=0.3)
plt.legend()

plt.tight_layout()
plt.show()


# =========================================================
# PART 7: PRINT VALUES IN THE REQUESTED -2 TO 15 dB RANGE
# =========================================================

print("\n")
print("=" * 80)
print("6. Eb/N0 (dB) vs BANDWIDTH EFFICIENCY")
print("=" * 80)

Eb_N0_dB_test = [-2, -1.59, -1, 0, 2, 5, 10, 15]

for value in Eb_N0_dB_test:

    # dB -> linear
    Eb_N0 = 10**(value / 10)

    # Solve Shannon equation numerically
    # eta is Rb/B
    eta_array = np.linspace(0.0001, 8.2, 100000)

    calculated = (2**eta_array - 1) / eta_array

    calculated_dB = 10 * np.log10(calculated)

    # Find closest value
    index = np.argmin(
        np.abs(calculated_dB - value)
    )

    eta = eta_array[index]

    print(
        f"Eb/N0 = {value:6.2f} dB  "
        f"-> Rb/B = {eta:.4f} bits/s/Hz"
    )


# =========================================================
# PART 8: N0 AND Eb TABLE FOR ALL FOUR CASES
# =========================================================

print("\n")
print("=" * 80)
print("7. SUMMARY OF ALL FOUR C,T CASES")
print("=" * 80)

for i in range(4):

    C = C_values[i]
    T = T_values[i]

    N0 = k * T

    print(f"\nCase {i+1}")
    print("-" * 40)
    print(f"C  = {C/1000:.3f} kbps")
    print(f"T  = {T} K")
    print(f"N0 = {N0:.6e} W/Hz")

    # Eb at 0 dB
    Eb_0 = N0

    # Eb at 5 dB
    Eb_5 = N0 * 10**(5/10)

    # Eb at 10 dB
    Eb_10 = N0 * 10**(10/10)

    # Eb at 15 dB
    Eb_15 = N0 * 10**(15/10)

    print(f"Eb @ 0 dB  = {Eb_0:.6e} J")
    print(f"Eb @ 5 dB  = {Eb_5:.6e} J")
    print(f"Eb @ 10 dB = {Eb_10:.6e} J")
    print(f"Eb @ 15 dB = {Eb_15:.6e} J")

    # =========================================================
# ADDITIONAL PLOTS: ACTUAL Eb vs Rb/B
# =========================================================

plt.figure(figsize=(10, 7))

for i in range(4):

    C = C_values[i]
    T = T_values[i]

    # Noise spectral density
    N0 = k * T

    # Bandwidth efficiency
    Rb_B = np.linspace(0.001, 8.2, 2000)

    # Shannon Eb/N0
    Eb_N0_linear = (2**Rb_B - 1) / Rb_B

    # Actual energy per bit
    Eb = N0 * Eb_N0_linear

    # Convert Eb to convenient unit: attojoules
    Eb_aJ = Eb * 1e18

    label = (
        f"Case {i+1}: "
        f"C={C/1000:.3f} kbps, "
        f"T={T} K"
    )

    plt.plot(
        Rb_B,
        Eb_aJ,
        linewidth=2,
        label=label
    )


# =========================================================
# GRAPH SETTINGS
# =========================================================

plt.xlabel(
    r"Bandwidth Efficiency $R_b/B$ (bits/s/Hz)",
    fontsize=12
)

plt.ylabel(
    r"Energy per Bit $E_b$ (aJ)",
    fontsize=12
)

plt.title(
    r"Energy per Bit $E_b$ vs Bandwidth Efficiency $R_b/B$",
    fontsize=14
)

plt.xlim(0, 8.2)

plt.grid(True, alpha=0.3)

plt.legend()

plt.tight_layout()

plt.show()

# =========================================================
# EFFECT OF CHANNEL CAPACITY C
# Temperature is kept constant
# =========================================================

# Bandwidth range
B = np.linspace(1e3, 150e3, 2000)


# =========================================================
# PLOT 1: EFFECT OF C AT T = 273 K
# =========================================================

T = 273
N0 = k * T

plt.figure(figsize=(9, 6))

C_list = [22.638e3, 33.890e3]

for C in C_list:

    # Bandwidth efficiency
    Rb_B = C / B

    # Shannon equation
    Eb_N0 = (2**Rb_B - 1) / Rb_B

    # Convert to dB
    Eb_N0_dB = 10 * np.log10(Eb_N0)

    plt.plot(
        Eb_N0_dB,
        Rb_B,
        linewidth=2,
        label=f"C = {C/1000:.3f} kbps"
    )

plt.xlabel(r"$E_b/N_0$ (dB)")
plt.ylabel(r"Bandwidth Efficiency $R_b/B$ (bits/s/Hz)")

plt.title(
    r"Effect of $C$ at $T=273$ K"
)

plt.xlim(-2, 15)
plt.ylim(0, 8)

plt.grid(True, alpha=0.3)
plt.legend()

plt.tight_layout()
plt.show()


# =========================================================
# PLOT 2: EFFECT OF C AT T = 800 K
# =========================================================

T = 800
N0 = k * T

plt.figure(figsize=(9, 6))

C_list = [29.683e3, 33.890e3]

for C in C_list:

    # Bandwidth efficiency
    Rb_B = C / B

    # Shannon equation
    Eb_N0 = (2**Rb_B - 1) / Rb_B

    # Convert to dB
    Eb_N0_dB = 10 * np.log10(Eb_N0)

    plt.plot(
        Eb_N0_dB,
        Rb_B,
        linewidth=2,
        label=f"C = {C/1000:.3f} kbps"
    )

plt.xlabel(r"$E_b/N_0$ (dB)")
plt.ylabel(r"Bandwidth Efficiency $R_b/B$ (bits/s/Hz)")

plt.title(
    r"Effect of $C$ at $T=800$ K"
)

plt.xlim(-2, 15)
plt.ylim(0, 8)

plt.grid(True, alpha=0.3)
plt.legend()

plt.tight_layout()
plt.show()