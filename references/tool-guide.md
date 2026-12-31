# Tool Guide — gọi và xem kết quả từng tool
Chạy từ thư mục skill. Mọi tool in PASS/FAIL rõ ràng, exit code 0 = đạt.

## Python tools
1. Kiểm beat table:
   python3 python/validate_beats.py projects/<clip>/beat-table.json
   Xem: số beat, setup, open loop; WARN/ERROR từng beat; PASS/FAIL.
2. Timing chart từ voice:
   python3 python/timing_chart.py projects/<clip>/voice projects/<clip>/timeline.json
   Voice đặt tên B001.wav, B002.wav... Xem: tổng giây, file timeline.json.
3. Kiểm biểu cảm đã đăng ký:
   python3 python/check_expressions.py projects/<clip>/beat-table.json assets/expressions/registry.json
   Xem: biểu cảm nào thiếu phải tạo mới và đăng ký.
4. Kiểm lỗi không gian (lơ lửng, xuyên, effect):
   python3 python/check_scene_physics.py projects/<clip>/scene-states.json
   Xem: ERROR từng beat kèm loại lỗi.
5. Kiểm asset nhân vật đủ bộ phận:
   python3 python/asset_check.py assets/characters/<hero>.json
6. Mix voice + nhạc ducking + loudnorm:
   python3 python/audio_mix.py voice.wav music.mp3 mix.wav 18
   Số cuối: nhạc thấp hơn voice bao nhiêu dB.
7. QC clip đã render:
   python3 python/qc_report.py projects/<clip>/final.mp4
   Xem: thời lượng, LUFS, true peak, nhịp cắt trung bình.
8. Kiểm cổng pipeline còn thiếu gì:
   python3 python/orchestrator.py projects/<clip>
   Xem: OK/GAP từng cổng, dừng ở cổng thiếu đầu tiên.
9. Học lỗi mới từ người dùng:
   python3 python/learn_error.py "mô tả lỗi" "luật phòng tránh" "cách kiểm tra"
10. Kiểm clip mới có mắc lỗi đã học không:
    python3 python/check_error_registry.py projects/<clip>/beat-table.json

## C++ engine
Biên dịch: g++ -std=c++17 -Icpp/src cpp/src/*.cpp -o clip_engine
Chạy: ./clip_engine projects/<clip>/timeline.json projects/<clip>/frames
Xem: số frame đã render. Ghép video: ffmpeg -framerate 25 -i frames/%05d.png
-i mix.wav -c:v libx264 -pix_fmt yuv420p final.mp4

## Thứ tự gọi chuẩn một clip
validate_beats -> check_expressions -> timing_chart -> orchestrator ->
render proxy -> check_scene_physics -> audio_mix -> qc_report ->
check_error_registry (trước khi giao)
