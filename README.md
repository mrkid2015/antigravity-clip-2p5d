# Antigravity Clip 2.5D
Kit dựng clip hoạt hình 2.5D cho Antigravity: đạo diễn hình theo thoại khóa,
rig + thư viện pose tay, voice timestamp từng từ (VoiceStudio + forced
alignment), contact sheet, proxy render, đo lỗi bằng số, sổ lỗi học.

Mở folder trong Antigravity, agent đọc AGENTS.md trước khi làm.

## Cấu trúc
- AGENTS.md — luật chính, đọc đầu tiên
- references/ — breakdown, rulebook đạo diễn, style bible, sổ lỗi,
  thư viện biểu cảm, proxy workflow, dubbing, hướng dẫn tool
- schemas/ — beat table, timeline, character, scene, expression, scene-state
- prompts/ — viết kịch bản, đạo diễn hình, sinh asset, rà soát QC
- python/ — validate beat, timing chart, kiểm biểu cảm/không gian,
  mix audio ducking+loudnorm, QC report, học lỗi, orchestrator
- cpp/ — engine render deterministic: timeline, skeleton, physics, renderer
- assets/ — nhân vật, biểu cảm, phong cách, sổ lỗi (asset người dùng có sẵn)
- project/ — kịch bản + voice của người dùng
- examples/sample-60s/ — project mẫu
- docs/ — workflow, cài đặt, xử lý sự cố, skill
- tests/ — test tự động cho python tools
- output/ — contact sheet, proxy, final.mp4, báo cáo QC
