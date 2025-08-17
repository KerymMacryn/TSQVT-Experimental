#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Aharonov-Bohm conductance with an extra TSQVT phase (toy)."""
import numpy as np

def ab_conductance(B: np.ndarray, phi0: float, R: float = 250e-9, epsilon: float = 0.15) -> np.ndarray:
    Phi = B * np.pi * R**2
    phase = 2.0 * np.pi * Phi / phi0 + 2.0 * np.pi * epsilon / R
    return np.cos(phase)

if __name__ == "__main__":
    phi0 = 2.067833848e-15  # flux quantum (Wb)
    B_range = np.linspace(0.0, 0.1, 1000)
    G = ab_conductance(B_range, phi0)
    np.savez("ab_conductance.npz", B=B_range, G=G)
    print("Saved: ab_conductance.npz")
