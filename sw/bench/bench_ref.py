"""bench_ref.py - time the golden model (model/softmax_ref.py) on one DeiT-Tiny layer.

Workload: 591 rows x L = 197 (3 heads x 197 queries), random INT8, P = 8, N_SEG = 8, S = 0.0625.
softmax_row is the bit-exact integer algorithm the RTL implements; softmax_float is the plain
float64 softmax (numpy). Prints the best of several runs, per layer and per row.

Usage (from the repo root): ~/venvs/ml/bin/python sw/bench/bench_ref.py
"""
import os
import sys
import time

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "model"))
import softmax_ref as m  # noqa: E402

ROWS, L, P, N_SEG, S = 591, 197, 8, 8, 0.0625
ROW_OVERHEAD = 54          # smx_pkg::ROW_OVERHEAD, T_row = 2*ceil(L/P) + 54


def best(fn, reps):
    t = []
    for _ in range(reps):
        t0 = time.perf_counter()
        fn()
        t.append(time.perf_counter() - t0)
    return min(t)


def main():
    rng = np.random.default_rng(1)
    q_rows = rng.integers(-128, 128, size=(ROWS, L)).tolist()
    K = m.k_from_scale(S)

    t_int = best(lambda: [m.softmax_row(q, K, P, N_SEG) for q in q_rows], 5)
    t_flt = best(lambda: [m.softmax_float(q, S) for q in q_rows], 20)
    hw_cycles = 2 * -(-L // P) + ROW_OVERHEAD

    print(f"workload: {ROWS} rows x L={L}, P={P}, N_SEG={N_SEG}, S={S}, K={K}")
    print(f"smx cycles/row (CYCLE_CNT formula) = {hw_cycles}, {hw_cycles / 100:.2f} us at 100 MHz")
    print(f"softmax_row   (int, bit-exact): layer {t_int * 1e3:8.2f} ms   row {t_int / ROWS * 1e6:8.2f} us")
    print(f"softmax_float (numpy float64) : layer {t_flt * 1e3:8.2f} ms   row {t_flt / ROWS * 1e6:8.2f} us")


if __name__ == "__main__":
    main()
