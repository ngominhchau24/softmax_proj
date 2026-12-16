# docs/slides — bộ slide thuyết trình cuối kỳ

Bản trình chiếu nằm trên claude.ai: https://claude.ai/artifact/X8C4DH2tBfJzZTbiqEni7t (14 slide, 16:9). Link **riêng tư**: Chau phải chia sẻ qua menu Share trên trang thì người khác mới mở được. Từ trang đó có thể tải .pptx hoặc PDF để sửa tiếp bằng PowerPoint hay Google Slides.

`smx-deck/` là bản sao mã nguồn của deck tại lúc bàn giao (2026-12-16), để nội dung, số liệu và ghi chú thuyết trình có trong git:

- `deck.json`: thứ tự slide, phân đoạn, font.
- `deck.css`: kiểu chung. Font tiêu đề **Noto Serif** (có chân), font nội dung **Be Vietnam Pro** (không chân), theo yêu cầu trình bày; cả hai có đủ dấu tiếng Việt.
- `slides/<id>.html`: mỗi file một slide; thẻ `<aside>` cuối mỗi slide là ghi chú để nói.
- Ảnh trong slide trỏ tới `/_blob/...` trên claude.ai; ảnh gốc là `docs/figures/logo_bk.png`, `docs/figures/sweep_p.pdf` và các sơ đồ `docs/spec/fig/smx_system.svg`, `softmax_flow.svg`, `smx_core.svg`.

Thứ tự hiện tại: bìa, bối cảnh (`motivation`), so sánh softmax thường với smx (`compare`), thuật toán (`algo`), hệ thống (`system`), kiến trúc lõi (`core`), độ chính xác (`accuracy`), kiểm thử (`verify`), tổng hợp (`synth`), so sánh với phần mềm (`perf`), lý do làm accelerator (`whyaccel`), demo (`demo`), tình hình (`status`), cảm ơn (`thanks`).

Việc còn lại cho slide: `docs/FINAL-TODO.md` phần C. Số liệu so sánh phần mềm: `sw/bench/README.md`.
