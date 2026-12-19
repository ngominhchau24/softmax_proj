# PROGRESS — đang ở đâu, chờ gì, làm gì tiếp

> Đọc đầu phiên, trước khi bắt đầu việc. Cập nhật file này trong cùng commit khi trạng thái đổi: xong một việc, có quyết định mới, hoặc có việc mới phải chờ. Chỉ ghi trạng thái hiện tại; lịch sử nằm ở `git log` và `docs/PROJECT.md` mục 10.

**Cập nhật lần cuối:** 2026-12-16. **Bàn giao cho nhóm:** Chau không tham gia tiếp; mọi việc còn lại cho bản cuối kỳ (báo cáo, slide, quyết định cần chốt) nằm ở **`docs/FINAL-TODO.md`**, đọc file đó trước file này. Không chạy trên board. **Nhánh:** `docs/final-handoff`, tách từ `main` tại `ba52c5c`. RTL, số học và bản đồ thanh ghi không đổi kể từ commit tích hợp `ea2f8cd`.

## Phiên gần nhất dừng ở đâu

Phiên 2026-12-14 đến 12-16: pull 52 commit DV và báo cáo của nhóm; dựng bộ slide Chau dùng để chuẩn bị thuyết trình (mã nguồn ở `docs/slides/`; bộ slide nộp do nhóm làm mới, `FINAL-TODO.md` phần C); đo softmax phần mềm (golden model và C) trên workload một layer DeiT-Tiny, script và số đo ở `sw/bench/`; kiểm tĩnh rằng code mô phỏng đủ (không chạy lại); lập `docs/FINAL-TODO.md`. Không còn việc làm dở, không có tác vụ nền. Các bảng "Đang chờ Chau" ở dưới là trạng thái cũ, giữ lại để tra cứu; mục nào còn cần cho bản cuối kỳ đã chuyển vào `FINAL-TODO.md`.

## Trạng thái

RTL `smx_core` đã tích hợp và qua Fitter. Tài liệu vẫn là DRAFT, nên cổng duyệt còn nợ.

| Hạng mục | Trạng thái | Ở đâu |
|---|---|---|
| RTL 10 block + `smx_delay` | Xong, khớp golden | `rtl/core/`, `docs/spec/blocks/README.md` |
| `tb_smx_core` | PASS ở P, N_SEG = 4/8/16; 11/11 mutation bị bắt ở P = N_SEG = 8 | `tb/tb_smx_core.sv`, `model/vec_core.py` |
| Fitter | Đạt ≥ 100 MHz; P = 8 và 16 chạy 3 seed, P = 4 chạy 1 seed, N_SEG = 8 | `syn/fit.sh`, `docs/spec/blocks/smx_core.md` mục 6, 7 |
| Spec gộp | Xong, DRAFT | `docs/spec/03-design-spec.md` |
| Trang tổng quan | Đã publish, riêng tư, đã có hình mới | https://claude.ai/artifact/3DFqbxKoc9vqgVEwhHirCx |
| Sơ đồ | Xong: mọi sơ đồ cấu trúc và FSM đã chuyển, Chau đã duyệt kiểu vẽ | `docs/spec/09-diagram-rules.md`, `docs/spec/fig/` (14 hình), hình mẫu https://claude.ai/artifact/KdXrpjvPAcWa2vqQCf61E3 |
| Tài liệu lý thuyết softmax | Xong, Chau đang đọc trước khi duyệt các mục A | `docs/spec/01-softmax-theory.md`, bản web https://claude.ai/artifact/ScwHoNtA1WWJKCqLboefGu |

2026-11-07, theo yêu cầu của Chau, đã viết sẵn phần của nhóm implement để chạy thử trên DE10: `rtl/avalon/smx_avalon.sv`, `ip/smx_hw.tcl`, `syn/de10/` (hệ thống JTAG master + smx, top DE10, `build.sh`) và project `syn/smx.qpf`. Cả hai biên dịch Quartus thành công, file `.sof` ở `syn/release/`. Chưa nạp lên board; gán chân chưa đối chiếu với manual Terasic (xem `syn/de10/de10.qsf`). Nhóm implement dùng làm điểm xuất phát, chưa phải bản đã kiểm trên board. `sw/` vẫn trống.

## Đang chờ Chau

Đừng tự quyết các mục này. Chi tiết và đề xuất: `docs/spec/07-open-decisions.md` phần A. Chau đọc `docs/spec/01-softmax-theory.md` trước rồi mới duyệt; mục 14 của file đó nối từng mục A với phần toán liên quan.

| Mục | Cần gì | Việc phải làm sau khi có trả lời |
|---|---|---|
| A1 | Duyệt `03-design-spec.md` và 9 tài liệu block, trừ `smx_exp2` đã `APPROVED` | Chỉ khi Chau xác nhận mới đổi sang `APPROVED`, rồi cập nhật tracker |
| A4 | Có ghi lưu ý span 0x8000 không | Thêm vào `08-integration-notes.md` |
| A5 | Giữ `tag_q` trong M10K không; đề xuất giữ | Nếu đổi: sửa RTL, chạy lại regress và Fitter |
| A6 | Có ghi lưu ý LEN, ROWS vượt trường không báo ERR không | Thêm vào `08-integration-notes.md` |
| A7 | Có ghi yêu cầu ràng buộc timing `acc_*` không | Thêm vào `08-integration-notes.md` |

Câu hỏi khác đang chờ Chau:

- **Reset trên board:** A2 đã chốt là deassert do test drive, lõi không có bộ đồng bộ. `08-integration-notes.md` đang tạm ghi trên hệ thống thật là trách nhiệm của bên lái `rst_n`; chưa xác nhận.
- **Độ chi tiết sơ đồ:** có khối nào cần vẽ chi tiết hơn không. Ứng viên là `smx_csr`, đang gom khối thanh ghi và cổng X_BUF. Mặc định giữ nguyên.
- **Worktree cũ:** có xoá 9 worktree đã merge trong `.claude/worktrees` (98 MB) không. Chưa xoá.
- **PR vào `main`:** chỉ mở khi Chau yêu cầu.
- **Tài liệu trên claude.ai:** nhắc Chau tải lại docs lên Project; repo không tự đồng bộ.
- **Đề tài và lịch:** tên đề tài trong sheet nhóm 6, ngày nộp chính xác (`PROJECT.md` mục 9).
- **Đánh giá DeiT-Tiny:** tập dữ liệu, cách hiệu chuẩn S, layer chạy trên board (`02-target-workload.md` mục 8).

## Đang chờ nhóm khác

- **Nhóm implement:** `smx_avalon`, `ip/smx_hw.tcl`, hệ thống Platform Designer, script System Console, đo băng thông JTAG. Câu hỏi còn mở: họ dùng JTAG to Avalon Master Bridge không.
- **Nhóm verify (tiendangphuoc):** dùng ModelSim Intel FPGA Edition 10.5b gọi từ WSL (`source sim/setup.sh`), không UVM. Môi trường ở `tb/dv/`, 6 test và checker REQ-VER-03; chi tiết ở `tb/dv/README.md`, chạy cả bộ bằng `make dv`, xem sóng bằng `make dvview`. `make dv` PASS trên ModelSim ở P = 4/8/16 và N_SEG = 4/8/16 (2026-11-12), test ngẫu nhiên thêm SEED = 2, 3. Chưa tìm thấy lỗi RTL. Từ 2026-12-19 `make dv` chạy 7 test rồi tự cài thử 13 lỗi (`tb/dv/mutate.py`, `MUTATE=0` để bỏ qua): trên ModelSim SE-64 2020.4 ở P = N_SEG = 8, 13/13 lỗi bị bắt, cả lệnh 571 giây. Thêm test thứ 7 `tb_smx_dv_corner` (cận của `sum`, dM = 254, mọi L từ 1 đến 512): PASS trên ModelSim ở cả 5 tổ hợp P/N_SEG; đã vào chương 6 của báo cáo (7 test, 458 837 phép so, 13 lỗi cài thử). Báo cáo: chương 6 đã có kết quả, log ModelSim của từng test (`docs/report/logs/`) và 7 ảnh dạng sóng chụp từ ModelSim (`docs/figures/dv_*_modelsim.png`, mở bằng `make dvview`); các hình vẽ từ VCD của Verilator đã gỡ khỏi repo, script `docs/report/tools/dv_waves.py` còn lại để vẽ khi cần. Trang bìa đã có logo, tên trường, ba thành viên và giảng viên. Báo cáo (`docs/report/`) theo đúng cấu trúc môn học yêu cầu: Phần 1 Yêu cầu đề tài (có bảng yêu cầu), Phần 2 Mô tả thiết kế (2.1 Nguyên lý hoạt động, 2.2 Sơ đồ RTL với sơ đồ và bảng cổng của cả 9 khối con), Phần 3 Mô phỏng thiết kế (7 test, log, dạng sóng ModelSim, kết quả tổng hợp), Phần 4 Tình hình thực hiện và kế hoạch (báo cáo tiến độ, chưa có kết luận). Báo cáo giữ 7 sơ đồ (hệ thống, luồng số học, `smx_core`, FSM, `smx_maxtree`, `smx_exp2`, `smx_sumacc`) lấy từ `docs/spec/fig/*.svg` qua `docs/report/tools/svg2pdf.py`; các khối còn lại chỉ có bảng cổng; tám chương cũ được gộp vào các phần này và đánh số lại, nội dung kỹ thuật và số liệu không đổi. Mỗi phần bắt đầu ở trang mới, trang cuối phần đầy từ 67% trở lên. 

## Việc tiếp theo

Theo thứ tự, khi Chau không chỉ định khác. Lịch ở `PROJECT.md` mục 8.

1. Áp dụng các trả lời ở bảng trên, cập nhật `07-open-decisions.md` và `08-integration-notes.md`.
2. Rà sâu `smx_scale`, `smx_exp2`, `smx_norm` và đối chiếu tài liệu từng block với RTL. Phần này chưa làm xong: báo cáo của reviewer độc lập bị mất; port và hướng đã so bằng script, độ rộng thì chưa.
3. Quét số đo cho báo cáo: thêm seed ở P = 4, chạy Fitter ở N_SEG = 4 và 16, ghi số vào `smx_core.md`.
4. Đánh giá DeiT-Tiny bằng golden model: E1, E2 (`02-target-workload.md` mục 5), sau khi có trả lời ở trên.
5. Hỗ trợ nhóm implement chạy trên board và E3 khi họ sẵn sàng.
6. Báo cáo và demo, hạn khoảng 2026-12-21.

## Lưu ý vận hành

- **Git:** commit và push sau mỗi bước đã kiểm chứng, trên nhánh làm việc; không push thẳng `main`.
- **Tác vụ tự chạy tiếp:** "Resume softmax core work after quota" đang **tắt**, và gắn với phiên cũ `session_018kvwhthqKq5fC6j8brjM6B`. Phiên mới cần cơ chế này thì tạo tác vụ mới. Nó chỉ chạy khi máy bật và phiên còn sống.
- **`/tmp` mất khi tắt máy:** bench riêng của reviewer và script dựng ba trang artifact đều nằm ở đó, không có trong repo. Đừng tìm lại. Muốn sửa trang: dùng `Artifact` `action: read` với URL ở trên, sửa, rồi publish lại vào cùng URL để giữ link. Hai trang lớn nhúng SVG inline từ `docs/spec/fig/`; trang lý thuyết còn có công thức KaTeX render sẵn và font nhúng, lấy `katex`, `marked` từ `node_modules` của `@mermaid-js/mermaid-cli` trong `~/.local/lib/node_modules`.
- **Harness trên git:** từ 2026-11-06 `CLAUDE.md` và `.claude/commands/` nằm trên git để người nhận bàn giao dùng chung (có mục "Vai trò"). Chỉ `.claude/settings.json` (quyền cục bộ) và `.claude/worktrees/` bị ignore.
- **Vẽ sơ đồ:** theo `docs/spec/09-diagram-rules.md`. Không dùng Mermaid `flowchart` hay `stateDiagram`. Sau khi sinh hình, phải mở ảnh ra xem, vì script chỉ kiểm được phần quy tắc hình học.
- **Xem hình trên máy này:** không có browser cho `mmdc` và Playwright, nhưng có Firefox. Bọc SVG vào một file HTML trong scratch rồi chạy `firefox --headless --no-remote --profile <thư mục tạm> --window-size W,H --screenshot <scratch>/x.png file:///<scratch>/x.html`. Ghi ảnh ra scratch, vì repo chặn đọc file PNG.
- **Các trang artifact là bản chụp:** khi spec hoặc hình đổi đáng kể thì publish lại.

## Kiểm tra nhanh đầu phiên

```bash
git status -sb && git log --oneline -5
cd sim && make testname=tb_smx_core P=8 N_SEG=8      # khoảng 30 s, phải có TB_RESULT: PASS
```
