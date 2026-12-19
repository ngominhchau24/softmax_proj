Nhóm 6 - Thiết kế và hiện thực trên FPGA bộ tăng tốc Softmax thuần số nguyên (smx)
Môn: Cấu trúc phần cứng cho giải thuật học máy - GVHD: PGS.TS. Trương Quang Vinh
Thành viên: Ngô Minh Châu (2470212), Đặng Phước Tiến (2470455), Trần Gia Tuấn (2470214)

1_BaoCao_Word/      Báo cáo (.docx). File PDF là bản biên dịch từ LaTeX, để đối chiếu hình thức.
2_Slide_PPT/        Slide thuyết trình (.pptx), kèm ghi chú người nói.
3_RTL_va_4_Script/  Mã RTL và các script chạy công cụ, giữ nguyên cấu trúc thư mục của dự án
                    (script dùng đường dẫn tương đối, nên không tách rời các thư mục).
  rtl/              MÃ RTL: rtl/pkg (gói tham số, bảng PWL), rtl/core (smx_core và 10 khối con),
                    rtl/avalon (lớp bao Avalon-MM).
  ip/               smx_hw.tcl - mô tả IP cho Platform Designer.
  model/            Golden model Python (softmax_ref.py), nguồn chân lý về số học.
  tb/               Testbench từng khối (tb/tb_smx_*.sv) và môi trường DV (tb/dv, tb/tb_smx_dv_*.sv).
  sim/              SCRIPT MÔ PHỎNG (ModelSim): Makefile, rtl.f, tb.f, testcase.f.
  syn/              SCRIPT TỔNG HỢP (Quartus Prime Lite 18.1): smx.qpf/.qsf/.sdc (lõi smx_core),
                    fit.sh, map_check.sh; syn/de10 = hệ thống đầy đủ cho kit DE10-Standard;
                    syn/release = bitstream đã biên dịch (smx_de10.sof).
  sw/               SCRIPT CHẠY TRÊN BOARD: sw/system_console/smx_demo.tcl, smx_test_data.tcl
                    và gen_test_data.py; sw/bench = so sánh tốc độ với phần mềm.

Cách chạy (từ thư mục 3_RTL_va_4_Script):
- Mô phỏng một khối:   cd sim && make testname=tb_smx_core N_SEG=8
- Hồi quy ba cấu hình: cd sim && make regress
- Tổng hợp lõi:        cd syn && quartus_sh --flow compile smx     (P=8, N_SEG=8, clock 100 MHz)
- Chạy trên board:     nạp syn/release/smx_de10.sof bằng Quartus Programmer, mở System Console,
                       rồi:  source sw/system_console/smx_demo.tcl   (kết quả mong đợi: SMX_DEMO_RESULT: PASS)
