#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Fit Larmor shifts with a TSQVT-inspired term: d_omega/omega ~ epsilon*(laplacian_rho)/B."""
import numpy as np
from scipy.optimize import curve_fit

def tsqvt_larmor(B: np.ndarray, laplacian_rho: float, epsilon: float = 0.15) -> np.ndarray:
    return epsilon * (laplacian_rho) / B

if __name__ == "__main__":
    B_fields = np.array([500.0, 1000.0, 2000.0, 2500.0], dtype=float)
    shifts = np.array([1.2e-6, 2.1e-6, 4.0e-6, 7.5e-6], dtype=float)
    popt, pcov = curve_fit(lambda B, l: tsqvt_larmor(B, l, epsilon=0.15),
                           B_fields, shifts, p0=[1e-3], maxfev=10000)
    print(f"Estimated Laplacian(rho): {popt[0]:.2e} (toy units)")
