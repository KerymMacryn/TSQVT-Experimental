#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate a binary ring mask (toy)."""
import numpy as np

def ring_mask(nx: int = 512, ny: int = 512, r_in: int = 80, r_out: int = 120) -> np.ndarray:
    Y, X = np.ogrid[:nx, :ny]
    cy, cx = nx // 2, ny // 2
    R = np.sqrt((Y - cy) ** 2 + (X - cx) ** 2)
    return ((R >= r_in) & (R <= r_out)).astype(np.uint8)

if __name__ == "__main__":
    m = ring_mask()
    np.save("graphene_ring_mask.npy", m)
    print("Saved mask: graphene_ring_mask.npy")
