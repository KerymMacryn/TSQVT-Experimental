#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Confinement energy with a TSQVT-inspired correction (toy)."""
import numpy as np
import matplotlib.pyplot as plt

HBAR = 1.0545718e-34   # J*s
E_CHARGE = 1.602e-19   # J per eV
M_E = 9.109e-31        # kg
M_STAR = 0.014 * M_E   # InSb-like effective mass

DOT_MIN_NM, DOT_MAX_NM = 1.0, 5.0  # nm

def standard_energy(d_m):
    return (HBAR**2 * np.pi**2) / (2.0 * M_STAR * d_m**2)

def tsqvt_energy(d_m, epsilon=0.18):
    # dE/E ~ epsilon * (2e-9 / d)^2 -> ~18% at d=2 nm
    correction = epsilon * (2e-9 / d_m)**2
    return standard_energy(d_m) * (1.0 + correction)

if __name__ == "__main__":
    d = np.linspace(DOT_MIN_NM*1e-9, DOT_MAX_NM*1e-9, 200)
    e_std = standard_energy(d) / E_CHARGE
    e_tsqvt = tsqvt_energy(d) / E_CHARGE
    plt.plot(d*1e9, e_std, label="QM Standard")
    plt.plot(d*1e9, e_tsqvt, label="TSQVT (toy)")
    plt.xlabel("Dot size (nm)")
    plt.ylabel("Energy (eV)")
    plt.legend(); plt.tight_layout()
    plt.savefig("quantum_dot_shift.png", dpi=160)
    print("Saved figure: quantum_dot_shift.png")
