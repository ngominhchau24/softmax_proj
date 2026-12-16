# sw/bench — so sánh hiệu năng smx với phần mềm

Hai script đo softmax phần mềm trên cùng workload với slide và báo cáo: **một layer DeiT-Tiny, 591 hàng × L = 197** (3 head × 197 query), INT8 ngẫu nhiên, P = 8, N_SEG = 8, S = 0,0625. Không cần board, không cần mô phỏng.

| Script | Đo cái gì | Chạy (từ gốc repo) |
|---|---|---|
| `bench_ref.py` | Golden model `model/softmax_ref.py`: `softmax_row` (thuật toán số nguyên, bit-exact với RTL) và `softmax_float` (softmax float64 bằng numpy) | `~/venvs/ml/bin/python sw/bench/bench_ref.py` |
| `softmax_c.c` | Softmax float viết tay bằng C, 3 lượt, một luồng; ước lượng xung CPU để đổi thời gian ra chu kỳ (chỉ x86-64) | `gcc -O2 -o /tmp/softmax_c sw/bench/softmax_c.c -lm && /tmp/softmax_c`, bản vector hoá: thay `-O2` bằng `-O3 -march=native -ffast-math` |

## Kết quả đã đo

Máy: Intel Core i5-1135G7 (laptop), Fedora, Python 3.12, numpy 2.5.2, gcc; xung đo được khoảng 2,9–3,3 GHz. Đo ngày 2026-12-14 và 2026-12-16, lấy lần nhanh nhất; khoảng giá trị là chênh lệch giữa các lần chạy.

| Cách chạy | Thời gian/hàng | Chu kỳ/hàng | smx nhanh hơn (thời gian, 100 MHz) |
|---|---|---|---|
| **smx, P = 8, 100 MHz** | **1,04 µs** | **104** | — |
| Golden model `softmax_row` (số nguyên, bit-exact) | 470–480 µs | ≈ 1,4 triệu | ≈ 460 lần |
| Golden model `softmax_float` (numpy float64) | 15,3–15,5 µs | ≈ 45 000 | ≈ 15 lần |
| C `-O2`, vô hướng | 0,90–0,98 µs | ≈ 3 000 | ≈ 1 lần (ngang) |
| C `-O3 -march=native -ffast-math` (AVX-512) | 0,14–0,23 µs | ≈ 460–770 | smx chậm hơn 4,5–7 lần |

Số của smx lấy từ công thức `CYCLE_CNT = R·(2⌈L/P⌉ + 54) + 1`, đã kiểm bằng mô phỏng (test `latency`); không phải đo trên board. Trên board, clock hệ thống demo là 50 MHz, nên thời gian smx gấp đôi.

## Cách đọc khi đưa vào báo cáo và slide

- **Cùng xung nhịp** (so số chu kỳ): smx cần ít chu kỳ hơn mọi cách chạy phần mềm, từ 4,5 lần (C AVX-512) đến khoảng 13 000 lần (golden model Python).
- **Thời gian tuyệt đối**: smx nhanh hơn golden model khoảng 460 lần và softmax float64 numpy khoảng 15 lần, nhưng chỉ ngang code C thường và chậm hơn code C vector hoá, vì CPU chạy xung cao hơn FPGA khoảng 30 lần.
- Con số 460 lần bị phóng đại vì Python thông dịch; golden model viết để đúng bit, không để chạy nhanh. Khi bị hỏi, nên dẫn con số 15 lần (so với softmax float64 thông thường) và nói rõ giới hạn so với C.
- Lý do làm accelerator: nhiều việc hơn mỗi chu kỳ (8 phần tử/chu kỳ), tài nguyên nhỏ (1 681 ALUT, 24 DSP so với cả một nhân CPU), và nằm cạnh GEMM INT8 trong pipeline attention. Công suất và so sánh với Cortex-A9 trên cùng chip **chưa đo**.
- Đây là micro-benchmark trên một laptop, chu kỳ CPU là ước lượng từ xung đo được (máy không có `perf`). Ghi rõ điều kiện đo khi trích dẫn.
