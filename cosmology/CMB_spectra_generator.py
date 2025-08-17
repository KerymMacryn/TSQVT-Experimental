#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Toy CMB BB spectrum with a simple TSQVT-like correction."""
import numpy as np

def generate_bb_spectrum(ell: np.ndarray, r: float = 0.05, epsilon: float = 0.01) -> np.ndarray:
    base = r * 0.1 * np.power(ell, -2.0, where=ell > 0)
    correction = 1.0 + epsilon * (ell / 500.0) ** 2
    return base * correction

if __name__ == "__main__":
    ell = np.arange(2, 4000, dtype=float)
    Cl = generate_bb_spectrum(ell)
    np.savetxt("cmb_spectrum.txt", np.column_stack((ell, Cl)))
    print("Saved: cmb_spectrum.txt")
