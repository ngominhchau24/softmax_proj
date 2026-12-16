# FINAL-TODO — việc còn lại cho bản cuối kỳ (bàn giao 2026-12-16)

> Chau (thiết kế RTL) không tham gia tiếp từ 2026-12-16. File này gom mọi việc còn lại để nhóm làm tiếp. Hạn nộp và demo khoảng **2026-12-21** (`docs/PROJECT.md` mục 8). Làm xong mục nào thì đánh dấu `[x]` và commit cùng thay đổi.

## Bối cảnh

- **Không chạy trên board.** Không còn thời gian, nên bản cuối kỳ chỉ trình bày kết quả mô phỏng, tổng hợp và so sánh với phần mềm. Hệ thống demo (wrapper Avalon, Platform Designer, `smx_de10.sof`, `smx_demo.tcl`) đã viết và biên dịch, nhưng chưa nạp lên board. Ghi đây là giới hạn của đề tài, không để ô trống.
- **Kết quả mô phỏng đã có, không cần chạy lại.** Log ModelSim của 7 test DV nằm ở `docs/report/logs/`, ảnh dạng sóng ở `docs/figures/dv_*_modelsim.png`. Code mô phỏng đã đủ: mọi file trong `sim/rtl.f`, `tb.f`, `testcase.f` đều có, mỗi test đều có bộ sinh vector (kiểm tĩnh ngày 2026-12-16). Máy của Chau không đủ để chạy lại mô phỏng.
- **Số liệu so sánh phần mềm** ở `sw/bench/README.md`. Script chạy lại được, không cần board.
- **Slide**: nhóm làm **bộ slide chính thức mới, chi tiết hơn** (phần C). Bộ 14 slide trong `docs/slides/` là bản Chau tự làm để đọc và chuẩn bị thuyết trình, không phải bản nộp; dùng làm dàn ý và nguồn số liệu.
- **RTL, golden model, bản đồ thanh ghi: không đổi.** Không sửa các phần này (`CLAUDE.md`, mục "Vai trò").

## A. Quyết định cần nhóm chốt trước

- [x] **A1. Báo cáo cuối kỳ là bản riêng hay sửa thẳng bản tiến độ?** Bản trong `docs/report/` hiện là báo cáo tiến độ 50 % (`PROJECT.md` nhật ký 2026-11-15). Nếu môn học cần giữ bản tiến độ, hãy sao ra bản mới trước khi sửa. **Chốt 2026-12-16:** sửa thẳng `docs/report/`.
- [x] **A2. DeiT-Tiny.** Báo cáo chỉ nhắc DeiT-Tiny trong kế hoạch (`01-yeu-cau.tex:49`, `04-tinh-hinh-ke-hoach.tex:24, 45`), trong khi slide dùng nó làm workload. Có hai hướng: **Chốt 2026-12-16:** hướng (1), giữ DeiT-Tiny làm workload tham chiếu.
  - **(1) Khuyến nghị:** giữ DeiT-Tiny làm workload tham chiếu. Thêm vào Phần 1 một đoạn về mô hình mục tiêu và cách ánh xạ (L = 197, 3 head, 12 layer, 13 lần chạy mỗi head), lấy từ `docs/spec/02-target-workload.md` mục 2–3. Đưa E1, E2 (độ chính xác toàn mạng) vào Hướng phát triển.
  - (2) Bỏ tên DeiT-Tiny, chỉ dùng "L = 197" làm ví dụ.

  E1, E2 hiện **chưa có code**. Môi trường thiếu `torch`, `timm` và tập ảnh. Nếu vẫn muốn làm: cài `torch` và `timm`, lấy trọng số `deit_tiny_patch16_224`, thay softmax trong attention bằng `softmax_row` của golden model, chạy trên một tập ảnh nhỏ. Cách làm chi tiết ở `02-target-workload.md` mục 4–5.
- [x] **A3. Chạy thêm Fitter cho P = 4 (seed 2, 3) không?** Cần Quartus, không cần mô phỏng: `syn/fit.sh 4 8 2`, `syn/fit.sh 4 8 3`, mỗi lần vài phút. Nếu không chạy thì ghi "1 seed". **Chốt 2026-12-16:** đã chạy; P = 4 seed 2, 3 = 148,24 và 138,03 MHz.
- [x] **A4. Có merge nhánh `quartus/de10-project` (Curtis) vào `main` để nộp không?** Wrapper `rtl/avalon/smx_avalon.sv`, `ip/smx_hw.tcl`, `syn/de10/`, `sw/system_console/` và báo cáo giữa kỳ dạng Word hiện chỉ nằm trên nhánh đó. Báo cáo mục 2 có mô tả các phần này. **Chốt 2026-12-16:** đã gộp vào `docs/final-handoff`, chưa merge vào `main`.

## B. Báo cáo (`docs/report/`)

- [x] **B1. Đổi sang báo cáo cuối kỳ** (theo A1)
  - `main.tex:108`: bìa ghi "BÁO CÁO TIẾN ĐỘ BÀI TẬP LỚN".
  - `chapters/01-yeu-cau.tex:49`, mục Phạm vi: bỏ câu "mốc 50 %", viết lại phạm vi cuối cùng (lõi, mô phỏng, tổng hợp, so sánh phần mềm; board không chạy).
  - `chapters/04-tinh-hinh-ke-hoach.tex`: thay bằng **Kết luận và hướng phát triển**. Giữ bảng phân công nếu môn yêu cầu. Hướng phát triển gồm: chạy trên board; chồng lượt 1 của hàng sau lên lượt 2 của hàng trước để giấu 54 chu kỳ cố định mỗi hàng; E1, E2 trên DeiT-Tiny; so sánh với Cortex-A9; masking; sigmoid, GELU.
- [x] **B2. Xử lý mọi ô [Chưa đo]**
  - `chapters/02-mo-ta-thiet-ke.tex:462`, dòng `smx_exp2`: điền **93 ALUT, 94 thanh ghi, 1 DSP**. Nguồn: report Analysis & Synthesis ở `syn/map_check/smx_exp2_N_SEG8/smx_exp2.map.rpt` trên máy Chau (thư mục bị git ignore, chạy ngày 2026-11-03, N_SEG = 8). Từ ngày đó RTL của khối chỉ đổi comment. Chạy lại bằng `syn/map_check.sh smx_exp2 N_SEG=8` nếu cần.
  - `chapters/03-mo-phong.tex:300`, Fmax P = 4 seed 2, 3: theo A3.
  - `chapters/03-mo-phong.tex:195`, IF-01, 02, 11 (bus Avalon): "Không thực hiện", nêu là giới hạn.
  - `chapters/01-yeu-cau.tex:88`, "Chạy trên board": "Không thực hiện", có thể thêm một dòng tóm tắt so sánh phần mềm (B3).
  - `chapters/03-mo-phong.tex:326`, hệ thống demo: giữ câu "đã biên dịch, chưa chạy trên board", bỏ chữ [Chưa đo].
- [x] **B3. Thêm mục "So sánh với phần mềm"** vào Phần 3, sau mục Kết quả tổng hợp (`sec:synth`, khoảng `03-mo-phong.tex:320`). Nội dung lấy từ `sw/bench/README.md`:
  - Điều kiện đo (máy, workload, lấy lần nhanh nhất) và nguồn số của smx (công thức `CYCLE_CNT` đã kiểm bằng mô phỏng).
  - Bảng 5 dòng: smx, golden model số nguyên, golden model float64, C `-O2`, C AVX-512; các cột thời gian/hàng, chu kỳ/hàng, tỉ lệ.
  - Đánh giá: cùng xung nhịp smx cần ít chu kỳ hơn 4,5 đến 13 000 lần; về thời gian tuyệt đối thì nhanh hơn golden model khoảng 460 lần và float64 numpy khoảng 15 lần, nhưng chỉ ngang C thường và chậm hơn C vector hoá vì FPGA chạy 100 MHz so với CPU khoảng 3 GHz.
  - Lý do làm accelerator (3 ý), giới hạn của phép đo, các mục chưa đo (công suất, Cortex-A9).
  - Tham chiếu chéo từ bảng tóm tắt ở Phần 1.
- [x] **B4. DeiT-Tiny** theo A2.
- [x] **B5. (Tuỳ chọn) So sánh softmax thông thường với smx.** Mục `sec:choice` (`02-mo-ta-thiet-ke.tex:19`) mới liệt kê các lựa chọn. Có thể thêm bảng 6 dòng như slide `compare`: kiểu số, hàm mũ, chống tràn, số lượt, phép chia, fine-tune. Bảng so với I-BERT, Shiftmax, Softermax có sẵn ở `docs/spec/01-softmax-theory.md` mục 13.
- [ ] **B6. (Tuỳ chọn) Công suất ước lượng** bằng `quartus_pow` trên kết quả Fitter. Không cần board, nhưng vectorless thì độ tin cậy thấp: ghi rõ là ước lượng của Quartus.
- [x] **B7. Build và soát lại.** `cd docs/report && xelatex main.tex` (chạy 2 lần). Máy của Chau thiếu gói LaTeX (`geometry`, `setspace`, `amsmath`, `booktabs`, `listings`, `titlesec`, `enumitem`); trên Fedora cài bằng `sudo dnf install texlive-scheme-medium`, hoặc build trên máy khác hay Overleaf. Sau khi thêm mục mới, kiểm tra lại quy tắc bố cục: mỗi phần bắt đầu trang mới, không có trang gần trống.

## C. Slide thuyết trình chính thức (nhóm làm bộ mới, bản chi tiết)

Bộ 14 slide của Chau (`docs/slides/`, mô tả ở `docs/slides/README.md`) chỉ để Chau đọc và chuẩn bị nói, **không sửa thành bản nộp**. Nhóm làm một bộ mới, chi tiết hơn, có đủ kết quả và đánh giá. Có thể lấy dàn ý, số liệu và ghi chú thuyết trình (thẻ `<aside>` cuối mỗi file slide) từ bộ của Chau.

**Yêu cầu chung**
- [ ] Font tiêu đề có chân, font nội dung không chân, có đủ dấu tiếng Việt (bộ của Chau dùng Noto Serif và Be Vietnam Pro).
- [ ] Không để ô chờ kết quả board. Board, test mức bus Avalon, E1, E2, công suất ghi rõ là giới hạn hoặc hướng phát triển.
- [ ] Mọi số liệu khớp với báo cáo sau khi làm phần B, và có nguồn (bảng D).
- [ ] Thời lượng: hỏi lại quy định của môn; bộ của Chau nhắm 10–15 phút với 14 slide.

**Dàn ý đề xuất** (mỗi dòng một hoặc vài slide)
- [x] **C1. Bìa**: tên đề tài như báo cáo, nhóm 6, ba thành viên, PGS.TS. Trương Quang Vinh.
- [x] **C2. Bối cảnh và mục tiêu**: softmax trong attention và vì sao là điểm nghẽn (survey mục 2); workload DeiT-Tiny theo A2 (`02-target-workload.md` mục 2–3); bảng yêu cầu chính (báo cáo `tab:req`); phạm vi và phân công.
- [x] **C3. Nguyên lý số học**: bảng softmax thông thường so với smx (slide `compare` của Chau); cơ số 2 và hệ số K; IntMax và online normalization; PWL 8 đoạn cho 2^F; một phép chia mỗi hàng; lượt 2 tính lại E. Nên có một ví dụ số chạy tay, lấy từ `docs/spec/01-softmax-theory.md` mục 10.
- [x] **C4. Kiến trúc**: sơ đồ hệ thống, `smx_core`, FSM, và ba khối datapath chính `smx_maxtree`, `smx_exp2`, `smx_sumacc` (`docs/figures/*.pdf`, nguồn SVG ở `docs/spec/fig/`); giao diện và bản đồ thanh ghi; độ trễ 2⌈L/P⌉ + 54 và phần cố định 54 chu kỳ.
- [x] **C5. Độ chính xác**: bảng sai số theo S và N_SEG (theory mục 11.2), lý do chọn N_SEG = 8, giới hạn của thang 1/256 (theory mục 11.3).
- [x] **C6. Kiểm thử**: môi trường DV (BFM, scoreboard, checker 8 luật gắn bằng `bind`); 7 testcase và kết quả (`tab:dv-tests`, `tab:dv-results`); quét 5 tổ hợp P/N_SEG; 13/13 lỗi cài thử (`tab:dv-mutation`); 1–2 ảnh dạng sóng ModelSim (`docs/figures/dv_*_modelsim.png`); truy vết yêu cầu (`tab:dv-trace`).
- [x] **C7. Tổng hợp**: tài nguyên và Fmax so với mục tiêu (`tab:synth`), quét P (`docs/figures/sweep_p.pdf`), tài nguyên từng khối (`tab:blk-res`).
- [x] **C8. So sánh và đánh giá**: so với phần mềm (`sw/bench/README.md`: cùng số chu kỳ và thời gian tuyệt đối, nêu cả hai chiều); lý do làm accelerator; so với I-BERT, Shiftmax, Softermax (theory mục 13); bảng mục tiêu so với kết quả đạt được.
- [x] **C9. Hệ thống demo và giới hạn**: JTAG to Avalon Master Bridge, `smx_avalon`, clock 50 MHz, đã biên dịch nhưng chưa chạy trên board; các giới hạn còn lại.
- [x] **C10. Kết luận và hướng phát triển**: khớp với B1.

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
