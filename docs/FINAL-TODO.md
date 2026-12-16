# FINAL-TODO — việc còn lại cho bản cuối kỳ (bàn giao 2026-12-16)

> Chau (thiết kế RTL) không tham gia tiếp từ 2026-12-16. File này gom mọi việc còn lại để nhóm làm tiếp. Hạn nộp và demo khoảng **2026-12-21** (`docs/PROJECT.md` mục 8). Làm xong mục nào thì đánh dấu `[x]` và commit cùng thay đổi.

## Bối cảnh

- **Không chạy trên board.** Không còn thời gian, nên bản cuối kỳ chỉ trình bày kết quả mô phỏng, tổng hợp và so sánh với phần mềm. Hệ thống demo (wrapper Avalon, Platform Designer, `smx_de10.sof`, `smx_demo.tcl`) đã viết và biên dịch, nhưng chưa nạp lên board. Ghi đây là giới hạn của đề tài, không để ô trống.
- **Kết quả mô phỏng đã có, không cần chạy lại.** Log ModelSim của 7 test DV nằm ở `docs/report/logs/`, ảnh dạng sóng ở `docs/figures/dv_*_modelsim.png`. Code mô phỏng đã đủ: mọi file trong `sim/rtl.f`, `tb.f`, `testcase.f` đều có, mỗi test đều có bộ sinh vector (kiểm tĩnh ngày 2026-12-16). Máy của Chau không đủ để chạy lại mô phỏng.
- **Số liệu so sánh phần mềm** ở `sw/bench/README.md`. Script chạy lại được, không cần board.
- **Slide**: https://claude.ai/artifact/X8C4DH2tBfJzZTbiqEni7t (riêng tư, cần Chau chia sẻ), mã nguồn ở `docs/slides/smx-deck/`, mô tả ở `docs/slides/README.md`.
- **RTL, golden model, bản đồ thanh ghi: không đổi.** Không sửa các phần này (`CLAUDE.md`, mục "Vai trò").

## A. Quyết định cần nhóm chốt trước

- [ ] **A1. Báo cáo cuối kỳ là bản riêng hay sửa thẳng bản tiến độ?** Bản trong `docs/report/` hiện là báo cáo tiến độ 50 % (`PROJECT.md` nhật ký 2026-11-15). Nếu môn học cần giữ bản tiến độ, hãy sao ra bản mới trước khi sửa.
- [ ] **A2. DeiT-Tiny.** Báo cáo chỉ nhắc DeiT-Tiny trong kế hoạch (`01-yeu-cau.tex:49`, `04-tinh-hinh-ke-hoach.tex:24, 45`), trong khi slide dùng nó làm workload. Có hai hướng:
  - **(1) Khuyến nghị:** giữ DeiT-Tiny làm workload tham chiếu. Thêm vào Phần 1 một đoạn về mô hình mục tiêu và cách ánh xạ (L = 197, 3 head, 12 layer, 13 lần chạy mỗi head), lấy từ `docs/spec/02-target-workload.md` mục 2–3. Đưa E1, E2 (độ chính xác toàn mạng) vào Hướng phát triển.
  - (2) Bỏ tên DeiT-Tiny, chỉ dùng "L = 197" làm ví dụ.

  E1, E2 hiện **chưa có code**. Môi trường thiếu `torch`, `timm` và tập ảnh. Nếu vẫn muốn làm: cài `torch` và `timm`, lấy trọng số `deit_tiny_patch16_224`, thay softmax trong attention bằng `softmax_row` của golden model, chạy trên một tập ảnh nhỏ. Cách làm chi tiết ở `02-target-workload.md` mục 4–5.
- [ ] **A3. Chạy thêm Fitter cho P = 4 (seed 2, 3) không?** Cần Quartus, không cần mô phỏng: `syn/fit.sh 4 8 2`, `syn/fit.sh 4 8 3`, mỗi lần vài phút. Nếu không chạy thì ghi "1 seed".
- [ ] **A4. Có merge nhánh `quartus/de10-project` (Curtis) vào `main` để nộp không?** Wrapper `rtl/avalon/smx_avalon.sv`, `ip/smx_hw.tcl`, `syn/de10/`, `sw/system_console/` và báo cáo giữa kỳ dạng Word hiện chỉ nằm trên nhánh đó. Báo cáo mục 2 có mô tả các phần này.

## B. Báo cáo (`docs/report/`)

- [ ] **B1. Đổi sang báo cáo cuối kỳ** (theo A1)
  - `main.tex:108`: bìa ghi "BÁO CÁO TIẾN ĐỘ BÀI TẬP LỚN".
  - `chapters/01-yeu-cau.tex:49`, mục Phạm vi: bỏ câu "mốc 50 %", viết lại phạm vi cuối cùng (lõi, mô phỏng, tổng hợp, so sánh phần mềm; board không chạy).
  - `chapters/04-tinh-hinh-ke-hoach.tex`: thay bằng **Kết luận và hướng phát triển**. Giữ bảng phân công nếu môn yêu cầu. Hướng phát triển gồm: chạy trên board; chồng lượt 1 của hàng sau lên lượt 2 của hàng trước để giấu 54 chu kỳ cố định mỗi hàng; E1, E2 trên DeiT-Tiny; so sánh với Cortex-A9; masking; sigmoid, GELU.
- [ ] **B2. Xử lý mọi ô [Chưa đo]**
  - `chapters/02-mo-ta-thiet-ke.tex:462`, dòng `smx_exp2`: điền **93 ALUT, 94 thanh ghi, 1 DSP**. Nguồn: report Analysis & Synthesis ở `syn/map_check/smx_exp2_N_SEG8/smx_exp2.map.rpt` trên máy Chau (thư mục bị git ignore, chạy ngày 2026-11-03, N_SEG = 8). Từ ngày đó RTL của khối chỉ đổi comment. Chạy lại bằng `syn/map_check.sh smx_exp2 N_SEG=8` nếu cần.
  - `chapters/03-mo-phong.tex:300`, Fmax P = 4 seed 2, 3: theo A3.
  - `chapters/03-mo-phong.tex:195`, IF-01, 02, 11 (bus Avalon): "Không thực hiện", nêu là giới hạn.
  - `chapters/01-yeu-cau.tex:88`, "Chạy trên board": "Không thực hiện", có thể thêm một dòng tóm tắt so sánh phần mềm (B3).
  - `chapters/03-mo-phong.tex:326`, hệ thống demo: giữ câu "đã biên dịch, chưa chạy trên board", bỏ chữ [Chưa đo].
- [ ] **B3. Thêm mục "So sánh với phần mềm"** vào Phần 3, sau mục Kết quả tổng hợp (`sec:synth`, khoảng `03-mo-phong.tex:320`). Nội dung lấy từ `sw/bench/README.md`:
  - Điều kiện đo (máy, workload, lấy lần nhanh nhất) và nguồn số của smx (công thức `CYCLE_CNT` đã kiểm bằng mô phỏng).
  - Bảng 5 dòng: smx, golden model số nguyên, golden model float64, C `-O2`, C AVX-512; các cột thời gian/hàng, chu kỳ/hàng, tỉ lệ.
  - Đánh giá: cùng xung nhịp smx cần ít chu kỳ hơn 4,5 đến 13 000 lần; về thời gian tuyệt đối thì nhanh hơn golden model khoảng 460 lần và float64 numpy khoảng 15 lần, nhưng chỉ ngang C thường và chậm hơn C vector hoá vì FPGA chạy 100 MHz so với CPU khoảng 3 GHz.
  - Lý do làm accelerator (3 ý), giới hạn của phép đo, các mục chưa đo (công suất, Cortex-A9).
  - Tham chiếu chéo từ bảng tóm tắt ở Phần 1.
- [ ] **B4. DeiT-Tiny** theo A2.
- [ ] **B5. (Tuỳ chọn) So sánh softmax thông thường với smx.** Mục `sec:choice` (`02-mo-ta-thiet-ke.tex:19`) mới liệt kê các lựa chọn. Có thể thêm bảng 6 dòng như slide `compare`: kiểu số, hàm mũ, chống tràn, số lượt, phép chia, fine-tune. Bảng so với I-BERT, Shiftmax, Softermax có sẵn ở `docs/spec/01-softmax-theory.md` mục 13.
- [ ] **B6. (Tuỳ chọn) Công suất ước lượng** bằng `quartus_pow` trên kết quả Fitter. Không cần board, nhưng vectorless thì độ tin cậy thấp: ghi rõ là ước lượng của Quartus.
- [ ] **B7. Build và soát lại.** `cd docs/report && xelatex main.tex` (chạy 2 lần). Máy của Chau thiếu gói LaTeX (`geometry`, `setspace`, `amsmath`, `booktabs`, `listings`, `titlesec`, `enumitem`); trên Fedora cài bằng `sudo dnf install texlive-scheme-medium`, hoặc build trên máy khác hay Overleaf. Sau khi thêm mục mới, kiểm tra lại quy tắc bố cục: mỗi phần bắt đầu trang mới, không có trang gần trống.

## C. Slide (claude.ai hoặc bản .pptx xuất ra)

- [ ] **C1. Bỏ ô chờ liên quan đến board**
  - `accuracy`: `[kết quả E1, E2]` → theo A2 (bỏ, hoặc ghi "hướng phát triển").
  - `whyaccel`: "So với Cortex-A9: [chưa đo]. Công suất: [chưa đo]." → ghi là giới hạn, hoặc điền số công suất nếu làm B6.
  - `demo`: ô "Kết quả trên board" → đổi slide thành "Hệ thống demo đã sẵn sàng": các bước chạy, `smx_de10.sof` đã biên dịch, chưa nạp board. Có thể thêm ảnh dạng sóng ModelSim để minh hoạ một lần chạy.
  - `status`: đổi thành "Kết luận và hướng phát triển", khớp với B1.
- [ ] **C2. Thêm slide kết quả và đánh giá chi tiết** (deck hiện 14 slide; với 10–15 phút nên giữ tối đa khoảng 18)
  - Sai số theo S và N_SEG: bảng ở `docs/spec/01-softmax-theory.md` mục 11.2, hoặc mục `sec:err` của báo cáo.
  - Một ảnh dạng sóng ModelSim, ví dụ `docs/figures/dv_sanity_run_modelsim.png` hoặc `dv_latency_cycle_cnt_modelsim.png`.
  - Bảng 13 lỗi cài thử và test phát hiện (`03-mo-phong.tex`, bảng `tab:dv-mutation`).
  - So với I-BERT, Shiftmax, Softermax (theory mục 13).
  - Phân tích độ trễ: 2⌈L/P⌉ + 54, phần cố định 54 chu kỳ chiếm khoảng một nửa ở L = 197; quét P (bảng `tab:sweep`).
- [ ] **C3. Đồng bộ slide với báo cáo** sau khi làm B: cùng số liệu, cùng cách gọi tên.
- Quy định trình bày: font tiêu đề có chân, font nội dung không chân. Deck đang dùng Noto Serif và Be Vietnam Pro, giữ nguyên khi sửa hoặc xuất .pptx.

## D. Số liệu tham chiếu (P = 8, N_SEG = 8 nếu không ghi khác)

| Số liệu | Giá trị | Nguồn |
|---|---|---|
| Tài nguyên sau Fitter | 1 681 ALUT, 1 211 thanh ghi, 24 DSP, 21 M10K | báo cáo `tab:synth`, `tab:sweep` |
| Fmax | 122,09 / 129,87 / 134,41 MHz (3 seed) | `tab:sweep` |
| Độ trễ mỗi hàng | 2⌈L/P⌉ + 54 chu kỳ; L = 512 → 182, L = 197 → 104 | test `latency` |
| Sai số | lệch lớn nhất ≈ 0,5 LSB (≈ 0,002); 99,95 % y trùng float64 làm tròn | `sec:err`, theory 11.2 |
| Kiểm thử | 7 test, 458 837 phép so, 0 sai khác; 13/13 lỗi cài thử bị bắt; 5 tổ hợp P/N_SEG | `tab:dv-results`, `tab:dv-mutation` |
| So với phần mềm | xem `sw/bench/README.md` | đo 2026-12-14 và 2026-12-16 |
| `smx_exp2` (Analysis & Synthesis) | 93 ALUT, 94 thanh ghi, 1 DSP | `syn/map_check/smx_exp2_N_SEG8` |
| Hệ thống demo | clock 50 MHz, đã biên dịch, chưa chạy trên board | báo cáo mục 2 |

## E. Git

- Nhánh bàn giao: `docs/final-handoff` (tách từ `main` tại `ba52c5c`). Làm tiếp trên nhánh này hoặc tách nhánh con. Merge vào `main` khi nhóm thống nhất.
- Báo cáo Word giữa kỳ và code board nằm trên `quartus/de10-project` (A4).
