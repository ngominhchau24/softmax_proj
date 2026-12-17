#!/usr/bin/env python3
"""plot_pwl.py - figure of the PWL approximation of 2^f for the report (docs/figures/pwl_exp2.pdf).

Left: 2^f split into the 8 segments of N_SEG = 8, with the segment and point of the worked example
of the report. Chords and curve coincide at the resolution of a figure, so the difference is in the right panel. Right: relative error of E0
against 2^f for N_SEG = 4, 8, 16. Usage (from the repo root):
    python3 docs/report/tools/plot_pwl.py [docs/figures]
Needs matplotlib and numpy.
"""
import math
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "model"))
import softmax_ref as ref  # noqa: E402

INK, BLUE, RED, GREY = "#1a1a1a", "#1f5fa8", "#b03a2e", "#8a8a8a"


def e0(F, n):
    bits = int(math.log2(n))
    r_bits = 16 - bits
    c, m = ref.pwl_table(n)
    idx = F >> r_bits
    r = F & ((1 << r_bits) - 1)
    return c[idx] + ((m[idx] * r) >> r_bits)


def main():
    dst = sys.argv[1] if len(sys.argv) > 1 else "docs/figures"
    plt.rcParams["font.family"] = ["DejaVu Sans"]
    plt.rcParams["pdf.fonttype"] = 42
    fs = list(range(0, 65536, 16))
    f = [x / 65536 for x in fs]
    fig, ax = plt.subplots(1, 2, figsize=(6.3, 2.4))

    a = ax[0]
    a.plot(f, [2 ** x for x in f], color=INK, lw=1.0)
    for i in range(9):
        a.axvline(i / 8, color=GREY, lw=0.3, ls=":")
    # the segment and the point of the worked example in the report: d = -108032, F = 0x5A00
    F_ex = 0x5A00
    a.axvspan(2 / 8, 3 / 8, color=BLUE, alpha=0.12, lw=0)
    a.plot([F_ex / 65536], [2 ** (F_ex / 65536)], "o", color=RED, ms=3)
    a.annotate("ví dụ: idx = 2, r = 6656", xy=(F_ex / 65536, 2 ** (F_ex / 65536)), xytext=(0.42, 1.12),
               fontsize=6.5, color=RED, arrowprops=dict(arrowstyle="-", color=RED, lw=0.5))
    a.text(0.5 / 8 * 2, 1.85, "8 đoạn\n(đoạn 2 tô xanh)", fontsize=6.5, color=INK, va="top")
    a.set_xlabel(r"phần lẻ $f = F / 2^{16}$", fontsize=7)
    a.set_title(r"Đường cong $2^{f}$ chia thành 8 đoạn", fontsize=8)

    a = ax[1]
    for n, col in ((4, GREY), (8, BLUE), (16, RED)):
        err = [100 * (e0(x, n) - 2 ** (x / 65536) * 2 ** 15) / (2 ** (x / 65536) * 2 ** 15) for x in fs]
        a.plot(f, err, color=col, lw=0.8, label=f"{n} đoạn")
    a.axhline(0, color=INK, lw=0.4)
    a.set_xlabel(r"phần lẻ $f$", fontsize=7)
    a.set_title("Sai số tương đối của $E_0$ (%)", fontsize=8)
    a.set_ylim(-0.02, 0.52)
    a.legend(fontsize=6.5, frameon=False, loc="upper right", ncol=3, columnspacing=1.0, handlelength=1.2)

    for a in ax:
        a.tick_params(labelsize=6.5)
        for s in ("top", "right"):
            a.spines[s].set_visible(False)
    fig.tight_layout(pad=0.4, w_pad=1.2)
    out = os.path.join(dst, "pwl_exp2.pdf")
    fig.savefig(out)
    print("wrote", out)


if __name__ == "__main__":
    main()
