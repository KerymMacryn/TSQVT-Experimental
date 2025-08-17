#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Toy branching ratio for h -> rho gamma."""
import math

M_H = 125.0        # GeV
V_HIGGS = 246.0    # GeV
ALPHA_EM = 1.0 / 137.0
EPSILON = 3.2e-5   # TSQVT parameter (toy)

GAMMA_RHOGAMMA = (ALPHA_EM * M_H**3 * EPSILON**2) / (256.0 * math.pi**3 * V_HIGGS**2)
GAMMA_TOTAL = 4.07e-3  # GeV, SM width (constant placeholder)

BR = GAMMA_RHOGAMMA / GAMMA_TOTAL
print(f"BR(h->rho gamma) = {BR:.1e}")
