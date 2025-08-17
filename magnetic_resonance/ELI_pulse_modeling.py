#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Effective magnetic field induced by a laser pulse (toy scaling)."""
import numpy as np

def generate_magnetic_field(power: float, duration: float) -> float:
    # B ~ sqrt(power) / duration (placeholder)
    return 2500.0 * np.sqrt(power / 10.0) * (0.5 / duration)

if __name__ == "__main__":
    B_field = generate_magnetic_field(power=10.0, duration=0.5e-12)
    print(f"Effective field (toy): {B_field:.1f} T")
