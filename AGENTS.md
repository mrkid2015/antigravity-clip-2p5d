# ANTIGRAVITY — DỰNG CLIP HOẠT HÌNH 2.5D
File duy nhất. Đọc hết trước khi làm. Mọi quy tắc dưới đây là bắt buộc.

## 0. ASSET ĐÃ CÓ SẴN — KHÔNG TẠO LẠI
Người dùng đã có sẵn: nhân vật, kịch bản, phong cách, voice.
- Kịch bản tiếng Việt 494 câu, bản mới nhất = bản chính, KHÓA CỨNG.
  Kịch bản song ngữ Pháp–Việt ban đầu = chỉ tham khảo đối chiếu.
- Voice nam 22 phút, không nhạc/SFX = voice chính, KHÓA TIMING.
  Voice gốc chưa xử lý = chỉ đối chiếu khi cần.
- Nhân vật Mí: ảnh nhiều góc nhìn, 6 biểu cảm, phiên bản Blender hiện tại.
  KHÓA THIẾT KẾ: không đổi mặt, trang phục, tỉ lệ, màu nhận diện.
- Phong cách đã chốt theo ảnh mẫu. Không tự đổi style.
Việc của bạn: phần hình, chuyển động, camera, nhạc nền, SFX, render, QC.
Cấm sửa kịch bản, thứ tự câu, voice, thiết kế nhân vật.

## 1. ĐỌC PROJECT TRƯỚC KHI LÀM
Đọc toàn bộ project theo thứ tự: kịch bản chính -> voice -> ảnh nhân vật
-> phong cách. Báo lại: đã đọc file nào, file nào là bản chính,
thiếu file gì. Chưa rõ thì hỏi, không đoán.

## 2. TIMING TỪNG TỪ — VOICESTUDIO + FORCED ALIGNMENT
- Voice sinh bằng VoiceStudio. Voice đã có sẵn thì dùng luôn, không sinh lại.
- Chạy forced alignment (WhisperX hoặc Montreal Forced Aligner) với
  file voice + kịch bản gốc, xuất words.json:
  [{"w":"từ","s":giây_bắt_đầu,"e":giây_kết_thúc}, ...]
- Kiểm tra: từ không thiếu, không chồng, không sai thứ tự;
  đọc lại 3 mốc từ khóa đối chiếu nghe thật.
- Từ đây voice là trục timing duy nhất. Cấm sửa timing voice cho vừa hình.
  Mọi hit point, caption, SFX, camera key bám words.json.

## 3. ĐẠO DIỄN HÌNH THEO THOẠI ĐÃ KHÓA
Mỗi câu/beat một khối: thoại gốc + keyword nhấn, chủ thể, động từ hình,
cỡ cảnh, góc máy, camera movement, easing, hit point, hold 0,3–0,8s,
reaction, graphic insert, biểu cảm, SFX.
- Beat 1,7–2,5s, một beat một thông tin.
- Chuỗi khớp: TỪ KHÓA -> CHỦ THỂ -> ĐỘNG TỪ HÌNH -> CỠ CẢNH ->
  CAMERA -> NHỊP CHẠM -> GIỮ -> PHẢN ỨNG.
- Gesture: preparation -> stroke trùng keyword -> hold -> retraction.
- Cỡ cảnh theo thông tin: cảm xúc close-up/push-in; tay chân extreme
  close-up insert; số/luật graphic insert; quan hệ two-shot/OTS;
  địa điểm wide/aerial; hệ thống top-down.
- Một camera movement mỗi shot, easing hai đầu, hit point ở cuối
  đường cong. Cấm pan vô mục đích, zoom chay, lặp shot/background,
  khung tĩnh không điểm nhấn quá 3 giây.
- Hard cut theo beat lời; luật 180 độ; hướng di chuyển nhất quán;
  J-cut/L-cut nối tiếng qua cắt.
- Số liệu trong lời bắt buộc hiện graphic insert đọc trong 1 giây,
  không che mặt lúc cảm xúc.

## 4. NHÂN VẬT, RIG, TAY CHÂN — CẤM SINH LẠI MỖI KHUNG
- Dựng nhân vật một lần: topology quanh khớp, weight painting kiểm soát,
  rig chuẩn (Rigify) đủ xương ngón tay, IK tay chân, joint limit giải phẫu.
- Khóa rig. Mọi cảnh chỉ pose xương. Cấm tạo lại tay, chân, mặt mỗi cảnh.
- Hand-pose library cố định: fist, open, point, shush, cover_mouth,
  hold_paper, handshake, palm_on_desk, relax. Đủ 5 ngón tách rõ,
  tỉ lệ tay khoảng 2/3 mặt, điểm neo cổ tay cố định, ống tay áo che nối.
  Chỉ chọn pose trong thư viện. Thiếu pose: tạo mới theo chuẩn,
  lưu vào thư viện, báo tên pose. Cấm vẽ tay tự do, tay cục, dính ngón.
- Biểu cảm: dùng bộ 6 biểu cảm có sẵn, đăng ký tên, gọi theo tên.
  Thiếu biểu cảm: tạo mới, lưu thư viện, báo lại. Không nặn mặt mỗi cảnh.
- Chân trồng: bàn chân phẳng mặt đất, plant_id giữ nguyên tới lúc nhấc,
  chân kia chạm đất mới chuyển chân. Root motion khớp tốc độ mặt đất,
  foot sliding bằng không. Contact shadow dưới mỗi bàn chân,
  kể cả nhân vật phụ.
- Idle bắt buộc mọi nhân vật: thở, nhún đầu, secondary motion lệch pha.
  Đám đông lệch pha, không clone cùng nhịp. Không ai đứng chết.
- Trọng tâm trên đế đỡ; tay buông theo trọng lực, khuỷu hơi gập;
  cầm vật thì grip ôm đúng vật, vật parent vào xương tay;
  occlusion đúng chiều sâu, không xuyên bàn/tường/người.

## 5. LAYER HÌNH VÀ TIẾNG
Hình dưới lên trên: sky, far env, mid env, ground, contact shadow,
set dressing, crowd, nhân vật phụ, rig nhân vật chính, held props,
foreground DOF, effects, graphic insert, picture-in-picture,
typography, color grading/vignette.
Tiếng dưới lên trên: ambience, music bed, foley, SFX, voice rõ nhất.
- Nhạc: quirky pizzicato/marimba underscore, cue chậm dưới đoạn kể,
  cue nhanh đoạn kết, sidechain ducking dưới voice.
- Foley đáp contact frame; SFX tại hit point; silence trước reveal.
- Mix: integrated -14 đến -16 LUFS, true peak dưới -0,5 dBTP,
  loudness range 3–4 LU, lặng chết dưới 4% thời lượng.
- Caption pop đúng timestamp từng từ trong words.json.

## 6. GIAI ĐOẠN + ĐIỂM DỪNG CHỜ DUYỆT
GIAI ĐOẠN 1 — SHOT LIST + CONTACT SHEET:
Shot list từng beat, render 1 khung tĩnh mỗi shot, ghép contact sheet.
Gửi duyệt. DỪNG.
GIAI ĐOẠN 2 — SHOT KHÓ NHẤT:
Chọn shot dễ hỏng nhất, viết camera brief: camera bắt đầu đâu,
theo cái gì, ở đâu tại từng từ khóa kèm giây, khung kết, một tiêu chí đạt.
Dựng riêng shot đó, render draft. Gửi duyệt. DỪNG.
GIAI ĐOẠN 3 — PROXY TOÀN CLIP:
Render chất lượng thấp đủ thời lượng, đúng timing voice.
Contact sheet 1 khung/giây kèm báo cáo lỗi tự phát hiện. DỪNG chờ duyệt.
GIAI ĐOẠN 4 — BẢN HOÀN CHỈNH:
Render đầy đủ, nhạc + SFX + caption, mix chuẩn mục 5.
Giao: file mp4, contact sheet, báo cáo QC đo số.

## 7. ĐO LỖI BẰNG SỐ — SỬA XONG ĐO LẠI MỚI TÍNH XONG
- Chân trồng: trượt dưới 2px ở khổ render đích khi camera chạy.
- Tỉ lệ đầu: bề ngang/chiều cao nằm trong band khai báo của nhân vật.
- Viền sáng cạnh mặt: sáng hơn má kề bên ít nhất 20% nếu dùng rim light.
- Camera: tốc độ/gia tốc/jerk/xoay từng khung, không spike lẻ,
  trừ điểm cắt.
- Loudness: -14 đến -16 LUFS, true peak dưới -0,5 dBTP.
- Lỗi chưa có cách đo: tạo cách đo (con số, ngưỡng, cách test bị lừa)
  trước, rồi mới sửa, rồi đo lại. Giữ bản cũ, so trước/sau cùng khung.

## 8. SỔ LỖI HỌC — LỖI ĐÃ SỬA KHÔNG ĐƯỢC MẮC LẠI
Luật vĩnh viễn, chỉ gỡ khi người dùng nói rõ:
E001 Không lơ lửng: chân bằng mặt đất hoặc airborne rõ + bóng thu nhỏ.
E002 Effect có nguồn rõ, không che mặt, không mất ở lần lặp hành động.
E003 Nói cao/lớn hơn thì hình phải đọc được so với vật tham chiếu.
E004 Không đứng chết: idle loop bắt buộc, lệch pha.
E005 Cấm vẽ tay tự do: chỉ pose thư viện, đủ ngón, neo cổ tay cố định.
E006 Không xuyên tường/bàn/người; occlusion đúng chiều sâu.
E007 Biểu cảm khớp cảm xúc từng câu, lấy từ thư viện đã đăng ký.
E008 Số trong lời phải có graphic insert.
E009 Voice luôn rõ hơn nhạc, ducking bắt buộc.
Người dùng nêu lỗi mới và đã sửa: ghi thêm vào sổ này kèm luật phòng
tránh + cách kiểm tra. Trước khi dựng và trước khi giao mọi clip,
rà toàn bộ sổ lỗi, báo cáo đã kiểm bao nhiêu luật, đạt hết hay không.

## 9. TỰ KIỂM TRA TRƯỚC KHI GỬI
Check your own pictures and fix what looks wrong before you show me.
Rà từng khung: tay đủ ngón và đúng pose chưa, khớp gập đúng chưa,
chân chạm đất + bóng tiếp xúc chưa, biểu cảm khớp chưa,
effect có nguồn và không che mặt chưa, số có insert chưa,
camera có spike chưa, voice rõ hơn nhạc chưa.
Tự sửa hết rồi mới gửi. Báo cáo mỗi giai đoạn: đã làm gì,
tự phát hiện và sửa lỗi gì kèm số đo, còn lỗi gì chưa sửa,
cần người dùng quyết định gì.
Cấm: đăng/tải lên bất cứ đâu, in API key, render bản full trước proxy,
sửa asset đã khóa ở mục 0.
