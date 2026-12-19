#!/usr/bin/env python3
"""mutate.py - mutants of smx_core for `make mutate` (tb/dv/README.md).

Each mutant replaces exactly one piece of text in one RTL file. The RTL in rtl/ is never touched:
the mutated file is a copy under the output folder, and the copy's rtl.f / compile.f point at it.

Run from sim/ (the Makefile does this):
    python3 ../tb/dv/mutate.py --list            print the mutant names, one per line
    python3 ../tb/dv/mutate.py <name> <outdir>   write <outdir>/<file>.sv, rtl.f and compile.f

A mutant whose text does not occur exactly once is an error, so an RTL change that moves the code
makes the flow stop instead of silently testing an unmutated design.
"""
import os
import sys

# (name, RTL file under rtl/core, original text, mutated text, what the bug is)
MUTANTS = [
    ("norm_round", "smx_norm.sv",
     "assign t = {1'b0, s2_prod_q[P_W-1:SH]} + {{(T_W-1){1'b0}}, s2_prod_q[SH-1]};",
     "assign t = {1'b0, s2_prod_q[P_W-1:SH]};",
     "smx_norm truncates instead of rounding half up"),
    ("cycle_cnt", "smx_csr.sv",
     "        cyc_q <= '0;",
     "        cyc_q <= 32'd1;",
     "CYCLE_CNT starts at 1 on START (off by one)"),
    ("len_while_busy", "smx_csr.sv",
     "assign wr_len  = acc_write & hit_csr_blk & (reg_idx == 3'd2) & ~busy_q;",
     "assign wr_len  = acc_write & hit_csr_blk & (reg_idx == 3'd2);",
     "LEN can be written while BUSY"),
    ("xbuf_while_busy", "smx_csr.sv",
     "assign x_wr_hit    = acc_write & hit_x & ~busy_q;",
     "assign x_wr_hit    = acc_write & hit_x;",
     "X_BUF can be written while BUSY"),
    ("cfg_ok_always", "smx_csr.sv",
     "assign cfg_ok    = (len_q != '0) & (len_q <= L_W'(smx_pkg::L_MAX))",
     "assign cfg_ok    = 1'b1; wire unused_cfg = (len_q != '0) & (len_q <= L_W'(smx_pkg::L_MAX))",
     "cfg_ok is always true: an invalid LEN/ROWS starts a run instead of raising ERR"),
    ("tail_mask", "smx_ctrl.sv",
     "assign grp_en    = !is_run ? '0 : (is_last_grp ? en_last : {P{1'b1}});",
     "assign grp_en    = !is_run ? '0 : {P{1'b1}};",
     "tail lanes (k >= L) of the last group are not masked"),
    ("sum_shift", "smx_sumacc.sv",
     "((sum_q >> s2_dm_q) + SUM_W'(s2_tot_q))",
     "(sum_q + SUM_W'(s2_tot_q))",
     "the old sum is not shifted by dM when the max rises"),
    ("sum_first", "smx_sumacc.sv",
     "assign acc_d = s2_first_q ?",
     "assign acc_d = 1'b0 ?",
     "the first group of a row does not restart the sum"),
    ("start_while_busy", "smx_csr.sv",
     "      end else if (start_cmd) begin",
     "      end if (start_cmd) begin",
     "START while BUSY restarts the run instead of being ignored"),
    ("len_byteenable", "smx_csr.sv",
     "if (acc_byteenable[1]) len_q[L_W-1:8]",
     "if (acc_byteenable[0]) len_q[L_W-1:8]",
     "LEN[9:8] is written under byteenable[0] instead of [1]"),
    ("csr_alias", "smx_csr.sv",
     "assign hit_csr_blk = (acc_addr[12:3] == 10'd0);",
     "assign hit_csr_blk = (acc_addr[12:11] == 2'd0);",
     "CSR decode ignores address bits 10:3, registers alias over the undefined region"),
    ("len_reset", "smx_csr.sv",
     "      len_q   <= '0;",
     "      // mutant len_reset: len_q not reset",
     "LEN has no reset value"),
    ("rcp_msb", "smx_divider.sv",
     "if (last) rcp_q <= {quo_q, ge};",
     "if (last) rcp_q <= {1'b0, quo_q[RCP_W-3:0], ge};",
     "smx_divider drops the top bit of Rcp (only matters when sum = 2^14)"),
]

RTL_F = "rtl.f"            # relative to sim/
CORE = "../rtl/core/"


def main(argv):
    if len(argv) == 2 and argv[1] == "--list":
        print("\n".join(m[0] for m in MUTANTS))
        return 0
    if len(argv) == 2 and argv[1] == "--describe":
        for name, f, _, _, what in MUTANTS:
            print("%-18s %-16s %s" % (name, f, what))
        return 0
    if len(argv) != 3:
        sys.stderr.write(__doc__)
        return 2
    name, outdir = argv[1], argv[2]
    found = [m for m in MUTANTS if m[0] == name]
    if not found:
        sys.stderr.write("mutate.py: unknown mutant %s\n" % name)
        return 2
    _, fname, old, new, _ = found[0]

    src = CORE + fname
    with open(src, newline="") as f:
        text = f.read()
    n = text.count(old)
    if n != 1:
        sys.stderr.write("mutate.py: %s: text occurs %d times in %s, expected 1\n" % (name, n, src))
        return 1

    os.makedirs(outdir, exist_ok=True)
    dst = os.path.join(outdir, fname)
    with open(dst, "w", newline="") as f:
        f.write(text.replace(old, new))

    # rtl.f with the one file swapped for the mutated copy
    with open(RTL_F) as f:
        lines = f.read().splitlines()
    out, swapped = [], 0
    for ln in lines:
        if ln.strip() == src:
            out.append(dst.replace(os.sep, "/"))
            swapped += 1
        else:
            out.append(ln)
    if swapped != 1:
        sys.stderr.write("mutate.py: %s listed %d times in %s, expected 1\n" % (src, swapped, RTL_F))
        return 1
    rtl_f = os.path.join(outdir, "rtl.f").replace(os.sep, "/")
    with open(rtl_f, "w", newline="\n") as f:
        f.write("\n".join(out) + "\n")
    with open(os.path.join(outdir, "compile.f"), "w", newline="\n") as f:
        f.write("-f %s\n-f tb.f\n-f testcase.f\n" % rtl_f)
    print("mutant %s: %s -> %s" % (name, src, dst))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
