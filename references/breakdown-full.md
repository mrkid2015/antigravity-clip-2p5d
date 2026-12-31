# BREAKDOWN CLIP DẠNG TOI + CẤU TRÚC SKILL C++ / PYTHON / AI

Ngày lập: 30/12/2026. Mẫu đo: 3 video phân tích 28/12 (bà ngoại tập bí mật 19:59,
chọn tốc độ mỗi sáng 15:45, thành phố cấm ngủ 21:40) + video giày +1kg/ngày
19:14, 1920x1080, 25fps, đo âm thanh 30/12.

Mức độ chắc chắn ghi rõ từng mục: [ĐO] = đo trực tiếp từ file,
[QUAN SÁT] = nhìn khung hình, [SUY LUẬN] = suy ra từ dấu vết, chưa xác nhận
phần mềm gốc của kênh.

---

## PHẦN 1 — SỐ LIỆU CỨNG [ĐO]

- Định dạng: 1920x1080, 25fps, thời lượng 15–22 phút/video.
- Nhịp cắt: 526–757 điểm cắt/video, shot trung bình 1,7–2,1 giây;
  3 phút đầu 1,7–1,9 giây/shot. Hard cut là mặc định, gần như không dissolve.
- Âm thanh tổng: integrated loudness -14 đến -16 LUFS, true peak sát 0 dBTP,
  loudness range hẹp 2,8–3,7 LU, khoảng lặng chết dưới 4% thời lượng.
- Nhạc nền: cue chậm ~70–73 BPM tông trưởng dưới đoạn kể,
  cue kết ~110 BPM tông trưởng; nhạc thư viện sản xuất, không credit,
  không khớp cơ sở dữ liệu nhạc thương mại (đã thử 6 mốc + 3 bản tách giọng).
- Thể loại nhạc: quirky pizzicato/marimba underscore, nhẹ, nghịch, tò mò.

## PHẦN 2 — BREAKDOWN TỪNG LỚP

### 2.1 Lớp kịch bản
- Single premise dạng "Et si tu..." (giả sử bạn...): một luật bất thường duy nhất,
  toàn clip là hệ quả leo thang của luật đó.
- Hook = GIẢ ĐỊNH + CẢNH ĐẦU TIÊN + VẤN ĐỀ NGAY: hiện tượng trước, nguyên nhân sau.
- Nhân vật chính ngôi thứ hai, khán giả là nhân vật.
- Cấu trúc vòng: luật → thử → hệ quả đo được bằng số → leo thang →
  đảo ngược giữa clip → lựa chọn cao trào → payoff → quay về điểm đầu đổi nghĩa.
- Semantic beat 1,7–2,5 giây, một beat một thông tin, chunk 3–5 beat,
  open loop luôn mở ít nhất một, setup–payoff khép kín, causal chain vì vậy/nhưng.
- Số liệu là xương sống: cân nặng, tốc độ, thời gian, tiền — luôn hiện bằng
  graphic insert, không chỉ nói.

### 2.2 Lớp voice
- Narration voice-over dẫn toàn bộ, không đối thoại nhân vật, không lip-sync
  theo âm vị; miệng chỉ mở đóng tượng trưng theo nhịp câu.
- Voice-first: lời có trước, hình bám hit point tại keyword nhấn giọng.
- Prosody động: pitch jump bất ngờ, pause trước reveal, stress một keyword/câu,
  pacing đổi theo beat. Đây là lý do giọng có cảm xúc.
- Câu ngắn, một ý một câu, dấu câu là bản nhạc ngắt nghỉ.

### 2.3 Lớp nhân vật (2D cut-out puppet)
- Nhân vật chính: đầu tròn trắng, hoodie xanh anchor color, silhouette đọc
  trong 1 giây ở mọi cỡ cảnh.
- Bone rig: root/hips → spine → chest → neck → head;
  shoulder → upper arm → forearm → hand; hip → thigh → shin → foot.
  Pivot tại khớp, joint limit giải phẫu.
- Replacement facial parts: mắt, mày, miệng, má thay theo biểu cảm,
  không vẽ lại mặt từng khung. Blink cycle đều.
- Hand-pose library: nắm đấm, mở, chỉ, cầm, chữ V, đếm ngón.
  Tay là mảnh rời, prop parent vào xương tay.
- Idle loop bắt buộc: thở, đầu nhún nhẹ, dây áo/tóc secondary motion lệch pha.
  Không nhân vật nào đứng chết.
- Walk/run cycle tái sử dụng: tay ngược pha chân, contact pose đáp keyword,
  root motion khớp mặt đất, foot sliding bằng không.
  Tốc độ cực đoan dùng smear/motion trail thay vì tăng nhịp chân.
- Hành động: anticipation → action → hold/settle, arcs, easing theo khối lượng.
- Gesture 4 pha: preparation → stroke → hold → retraction, stroke trùng keyword.
- Nhân vật phụ: một rig nhiều skin (tóc, râu, đồng phục, màu áo),
  mỗi người một visual verb mỗi beat, crowd nhân bản lệch pha idle,
  reaction shot của người chứng kiến đóng sau hành động lớn.

### 2.4 Lớp bối cảnh (low-poly 3D)
- Môi trường 3D thật: virtual camera di chuyển thật, parallax,
  occlusion nhân vật sau vật, foreground mờ depth of field.
- Contact shadow dưới chân, đổi theo độ cao, neo nhân vật xuống sàn.
- Perspective scaling: xa nhỏ gần lớn nhất quán theo vị trí trong không gian.
- Color grading khớp ánh sáng cảnh lên nhân vật 2D: hướng sáng,
  nhiệt độ màu, bão hòa đồng bộ, nếu không nhân vật trông dán lên nền.
- Bối cảnh không lặp nguyên giữa các cảnh; establishing wide/aerial 1–2 giây
  mỗi địa điểm mới.

### 2.5 Lớp graphic insert
- Mọi con số/luật đi qua insert: đồng hồ, bảng so sánh, bản đồ, giấy tờ,
  màn hình điện thoại.
- Diegetic interface (nhân vật nhìn thấy) tách rõ non-diegetic overlay
  (chỉ khán giả đọc). Số to, đọc trong 1 giây, không che mặt lúc cảm xúc.
- Phone POV frame-in-frame, picture-in-picture self-view khi video call,
  cross-cutting hai không gian, split-screen đối đầu.

### 2.6 Lớp camera và cắt
- Shot size theo loại thông tin: cảm xúc = close-up/push-in;
  tay/chân = extreme close-up insert + tracking thấp;
  vật/số = insert + rack focus; quan hệ = two-shot/over-shoulder;
  địa điểm/quy mô = wide/aerial; hệ thống/lộ trình = top-down.
- Một camera movement mỗi shot, easing hai đầu: push-in, pull-back, pan,
  tilt, tracking, orbit nhẹ, crane. Cấm pan vô mục đích, zoom chay.
- Continuity: 180-degree rule, screen direction, eyeline match,
  match on action, graphic match, J-cut/L-cut voice phủ qua cắt.
- Công thức khớp: TỪ KHÓA → CHỦ THỂ → ĐỘNG TỪ HÌNH → CỠ CẢNH →
  NHỊP CHẠM → GIỮ 0,3–0,8s → PHẢN ỨNG.

### 2.7 Lớp âm thanh
- Thứ tự lớp: ambience → music bed → foley → SFX → voice rõ nhất.
- Sidechain ducking: nhạc hạ khi voice vào, nâng ở pause/reveal.
- Foley đáp contact frame: bước chân, cầm đặt vật, va chạm.
- SFX tại hit point: whoosh chuyển cảnh, riser trước reveal,
  impact tại payoff, pop/click cho insert, tick đếm số.
- Silence có chủ đích trước reveal là một cue.
- Mix đích: -14 đến -16 LUFS, true peak dưới -0,5 dBTP, LRA 3–4 LU.

### 2.8 Điểm yếu của mẫu (đừng sao chép)
- Rig tái sử dụng lộ ở cảnh đông người, biểu cảm giới hạn bởi bộ phận thay thế,
  miệng không khớp âm vị, bối cảnh low-poly đơn giản, nhạc thư viện dễ trùng.

## PHẦN 3 — PHÂN VAI C++ / PYTHON / AI

Nguyên tắc: AI quyết định nội dung, Python điều phối và kiểm chứng,
C++ render và mô phỏng nặng. Không hệ nào tự giữ nhịp riêng:
một master timeline, voice timing là trục chính.

### AI (LLM + model giọng + model ảnh)
- Viết kịch bản theo rulebook: premise, beat table, keyword, cảm xúc từng beat.
- Đạo diễn hình: mỗi beat xuất subject, visual verb, shot size, camera movement,
  hit point, hold, reaction, insert — dạng JSON theo schema cố định.
- Sinh asset 2D: model sheet nhân vật, replacement parts, hand poses,
  texture bối cảnh, prop — theo consistency bible.
- Giọng: ElevenLabs/VoiceStudio, chunk theo beat, nhãn cảm xúc, tham số riêng.
- QC ngữ nghĩa: đọc beat table tìm vòng lặp hở, setup thiếu payoff, beat thừa.

### Python (điều phối, dữ liệu, kiểm chứng)
- Pipeline orchestrator: script lock → voice lock → animatic → layout →
  animation → render → mix → QC, mỗi cổng có file trạng thái.
- Timing chart: trích cue point từ waveform voice (librosa/whisper alignment),
  xuất timeline JSON cho C++.
- Asset manager: kiểm tra asset đủ bộ phận, đúng kích thước, đúng tên,
  sinh texture atlas, kiểm tra alpha/depth.
- Audio: loudness normalization, ducking automation, đặt foley/SFX theo hit point,
  mix bằng ffmpeg.
- QC tự động: shot duration, foot sliding, layer order, loudness, true peak,
  khoảng lặng, số beat không có reaction, insert che mặt.

### C++ (engine render + physics)
- Render 2.5D: nhân vật billboard/cut-out rig trong không gian 3D,
  camera rig easing, parallax, occlusion, contact shadow, DOF foreground,
  post-processing grading/vignette. Lựa chọn: raylib, bgfx, hoặc tự viết OpenGL/Vulkan.
- Skeletal animation runtime: bone hierarchy, IK tay/chân, replacement parts
  theo timeline, idle/walk/run cycle blending, secondary motion lò xo.
- Physics: Rapier (bản Rust/C++ binding) hoặc Box2D cho vật rơi/nảy/lăn/xếp;
  nhân vật chính kinematic theo keyframe, bàn giao keyframe↔physics tại contact frame.
- Deterministic render: fixed timestep 25/30fps, seed cố định,
  offline frame capture ra PNG/EXR sequence, cùng input ra cùng khung hình.
- Ghép khung: ffmpeg nhận frame sequence + audio mix ra MP4 cuối.

## PHẦN 4 — CẤU TRÚC SKILL CHÍNH XÁC

```
make-2p5d-story-clip/
├── SKILL.md                  # luật đạo diễn, cổng chất lượng, thứ tự chạy
├── references/
│   ├── rulebook-script.md    # premise, hook, beat, flow, chẩn đoán rối
│   ├── rulebook-camera.md    # shot size theo thông tin, sync, cắt
│   ├── rulebook-rig.md       # skeleton, joint limit, cycle, vật lý diễn xuất
│   ├── rulebook-voice.md     # prosody, text direction, tham số giọng
│   ├── rulebook-audio.md     # nhạc cue, ducking, SFX, thông số mix
│   └── consistency-bible.md  # anchor color, palette, typography, sound palette
├── schemas/
│   ├── beat-table.schema.json    # beat: id, keyword, subject, verb, shot,
│   │                             # camera, hit, hold, reaction, insert, emotion
│   ├── timeline.schema.json      # cue point, keyframe, physics event, foley
│   ├── character.schema.json     # rig, parts, poses, skins
│   └── scene.schema.json         # layers, props, lighting, camera rig
├── prompts/
│   ├── script-writer.md      # AI viết kịch bản + beat table
│   ├── visual-director.md    # AI sửa hình theo thoại đã khóa
│   ├── asset-generator.md    # AI sinh model sheet, parts, poses
│   └── qc-reviewer.md        # AI rà soát ngữ nghĩa trước render
├── python/
│   ├── orchestrator.py       # chạy pipeline theo cổng, trạng thái từng bước
│   ├── timing_chart.py       # waveform → cue point → timeline JSON
│   ├── asset_check.py        # kiểm đủ bộ phận, atlas, đặt tên
│   ├── audio_mix.py          # ducking, foley/SFX placement, loudnorm
│   └── qc_report.py          # đo shot, loudness, foot sliding, layer order
├── cpp/
│   ├── CMakeLists.txt
│   ├── src/
│   │   ├── main.cpp          # đọc timeline JSON, render frame sequence
│   │   ├── renderer.cpp      # 2.5D scene, camera rig, DOF, grading
│   │   ├── skeleton.cpp      # bone rig, IK, cycle blending, replacement
│   │   ├── physics.cpp       # rigid body, collider, contact event
│   │   └── timeline.cpp      # fixed timestep, keyframe, easing
│   └── shaders/              # toon/flat, outline, shadow, post
├── assets/
│   ├── characters/           # model sheet, parts, hand poses, skins
│   ├── environments/         # low-poly scene, props
│   ├── graphics/             # insert template: đồng hồ, bảng, bản đồ
│   └── audio/                # nhạc cue, foley, SFX theo sound palette
└── projects/<ten-clip>/
    ├── script.md             # kịch bản khóa
    ├── beat-table.json
    ├── voice/                # chunk giọng theo mã beat
    ├── timeline.json
    ├── frames/               # frame sequence render
    └── final.mp4
```

### Luồng chạy một clip
1. AI viết script + beat table → Python kiểm schema, đếm open loop/setup-payoff.
2. Giọng sinh theo chunk beat → Python trích cue point → timeline.json.
3. AI đạo diễn hình điền shot/camera/hit point vào beat table.
4. Asset sinh theo bible → Python kiểm đủ bộ phận, đóng atlas.
5. Animatic: C++ render bản thô đúng timing → duyệt nhịp trước khi diễn chi tiết.
6. Animation + physics: C++ render frame sequence deterministic.
7. Python mix audio: voice + ducking nhạc + foley/SFX tại hit point → loudnorm.
8. ffmpeg ghép MP4 → QC report: tắt tiếng hiểu mạch, tắt hình hiểu thông tin,
   xem một lần kể lại được luật và hệ quả cuối.

### Thứ tự xây (đừng xây ngược)
1. Schema + beat table + timing chart (xương sống dữ liệu).
2. C++ renderer tối thiểu: một nhân vật rig, một bối cảnh, một camera move.
3. Clip thử 60 giây: 25–35 beat, đủ hook → payoff.
4. Audio mix + QC tự động.
5. Mới mở rộng thư viện asset, skin nhân vật phụ, crowd, graphic template.

## PHẦN 5 — KẾT LUẬN
Clip dạng này không mạnh ở đồ họa mà ở hệ thống: một luật, beat 2 giây,
voice-first, hit point trùng keyword, graphic insert gánh số liệu,
nhạc underscore ducking dưới giọng. Skill đúng cấu trúc là skill khóa được
hệ thống đó thành schema + cổng kiểm chứng, để AI chỉ điền nội dung
vào khuôn, Python giữ nhịp và đo lỗi, C++ render giống hệt mọi lần chạy.

---

## PHẦN 6 — BÓC TÁCH CÚ MÁY, GÓC MÁY, ĐƯỜNG CONG CAMERA

### 6.1 Bảng cỡ cảnh (shot size) và chức năng
| Cỡ cảnh | Khung chứa | Dùng khi | Thời lượng điển hình |
|---|---|---|---|
| Extreme wide / aerial establishing | Toàn địa điểm từ trên cao | Mở địa điểm mới, cho quy mô | 1–2s |
| Wide / full shot | Toàn thân nhân vật + bối cảnh | Hành động toàn thân, quan hệ không gian | 1,5–2,5s |
| Medium shot | Từ hông lên | Kể chuyện mặc định, gesture tay | 1,7–2,5s |
| Medium close-up | Từ ngực lên | Cảm xúc vừa, nói điều quan trọng | 1,5–2s |
| Close-up | Mặt chiếm khung | Cảm xúc, phản ứng, reveal | 1–2s |
| Extreme close-up insert | Tay, chân, mắt, vật | Hành động nhỏ, số liệu, hit point | 0,8–1,5s |
| Two-shot / profile two-shot | Hai nhân vật | Quan hệ, đối đầu, so sánh | 1,5–2,5s |
| Over-the-shoulder | Sau vai người này nhìn người kia | Hội thoại, nhìn vào màn hình/vật | 1,5–2s |
| Top-down / bird's-eye | Từ đỉnh xuống | Hệ thống, lộ trình, bản đồ, đám đông | 1,5–3s |
| Phone POV / frame-in-frame | Màn hình điện thoại | Video call, tin nhắn, số trên app | 1,5–3s |
| Reaction shot | Mặt người chứng kiến | Đóng nhịp sau hành động lớn | 0,8–1,5s |
| Cutaway / insert cutaway | Vật/chi tiết liên quan | Giải thích, chuyển ý, che cắt | 0,8–1,5s |

### 6.2 Góc máy (camera angle)
- Eye-level: trung tính, mặc định kể chuyện.
- Low angle: nhân vật có quyền lực, to lớn, đe dọa; máy dưới tầm mắt nhìn lên.
- High angle: nhân vật yếu thế, nhỏ bé, bị quan sát.
- Dutch angle: nghiêng khung, bất ổn, chóng mặt — dùng rất ít, chỉ điểm nhấn.
- Profile 90 độ: hai nhân vật đối mặt, so sánh tốc độ/kích thước.
- Three-quarter: góc đẹp mặc định cho nhân vật chính, mặt đọc rõ, có chiều sâu.
- 180-degree rule: trục hai nhân vật không nhảy phía; screen direction
  nhân vật đi trái→phải giữ nhất quán trong cùng một hành trình.

### 6.3 Đường cong camera (camera movement + easing curve)
Một movement mỗi shot. Mọi movement có easing hai đầu, không linear.
- Static: máy đứng yên, nhân vật diễn; dùng khi thông tin nằm ở hành động.
- Push-in / dolly-in: tiến vào subject, tăng cảm xúc/căng thẳng;
  ease-out, chậm dần khi tới close-up.
- Pull-back / dolly-out: lùi ra reveal quy mô/bối cảnh; ease-in-out.
- Punch-in: nhảy cỡ cảnh đột ngột bằng cắt, không zoom; nhấn keyword/reveal.
- Pan left/right: lia ngang theo subject hoặc quét không gian;
  tốc độ pan khớp tốc độ subject, dừng có ease-out tại điểm dừng.
- Tilt up/down: lia dọc, từ chân lên mặt hoặc mặt xuống vật.
- Tracking / trucking: máy chạy song song subject đang di chuyển,
  subject giữ nguyên vị trí khung, nền trôi tạo parallax.
- Arc / slight orbit: máy vòng cung nhẹ quanh subject 10–25 độ,
  tạo chiều sâu 3D, dùng ở shot cảm xúc dài hơn 2 giây.
- Crane / aerial move: nâng/hạ máy, mở đầu địa điểm hoặc kết đoạn.
- Rack focus: đổi điểm nét mặt → vật hoặc vật → mặt trong cùng shot,
  không di chuyển máy; dùng cho prop presentation.
- Handheld shake nhẹ: rung biên độ nhỏ khi hoảng loạn/va chạm, dùng tiết kiệm.
- Zoom: gần như không dùng; thay bằng dolly thật hoặc punch-in bằng cắt.
  Zoom chay trên khung tĩnh là dấu hiệu clip rẻ, cấm.

Đường cong tốc độ chuẩn:
- Ease-in-out (cubic): movement kể chuyện mặc định.
- Ease-out: push-in vào cảm xúc, pan dừng tại subject.
- Ease-in: pull-back reveal, vật tăng tốc rời khung.
- Overshoot nhẹ: chỉ cho gag hài, máy/nhân vật vượt điểm dừng rồi hồi lại.
- Hit point nằm ở cuối đường cong: movement kết thúc đúng keyword,
  sau đó hold 0,3–0,8 giây cho khán giả đọc.

### 6.4 Cắt (editing) chi tiết
- Hard cut mặc định; dissolve/fade chỉ chuyển thời gian lớn hoặc kết clip.
- Cut on action: cắt giữa động tác, hai shot nối thành một hành động liền.
- Cut on narration beat: cắt đúng đầu câu/keyword, nhịp cắt = nhịp kể.
- Match on action, eyeline match, graphic match: nối hình theo động tác,
  hướng nhìn, hình dạng/màu.
- J-cut: tiếng cảnh sau vào trước hình; L-cut: tiếng cảnh trước phủ sang hình sau.
- Montage: chuỗi shot ngắn nén thời gian/quá trình.
- Ellipsis: bỏ qua đoạn thừa, cắt thẳng tới hệ quả.
- Callback shot: lặp lại khung đầu clip ở cuối, ý nghĩa đã đổi.
- Cấm: lặp nguyên shot/background, static frame không điểm nhấn quá 3 giây,
  hai movement chồng nhau trong shot ngắn, cắt không lý do thông tin.

## PHẦN 7 — TÁCH LAYER PHẦN HÌNH CHI TIẾT

Thứ tự dưới lên trên, mỗi layer một nhiệm vụ, occlusion đúng độ sâu:

1. Sky/background plate: trời, màu nền xa, gradient ánh sáng.
2. Far environment: núi, tòa nhà xa, lớp parallax chậm nhất.
3. Mid environment: kiến trúc chính, đường, cây, vật cố định tầm trung.
4. Ground plane: mặt đất nhân vật đứng, nhận contact shadow.
5. Ground contact layer: bóng tiếp xúc, vệt chân, dấu vết trên sàn.
6. Set dressing: bàn ghế, biển hiệu, đạo cụ cố định trong cảnh.
7. Crowd/background characters: nhân bản lệch pha, acting nhỏ, LOD thấp.
8. Supporting characters: nhân vật phụ có verb riêng, skin riêng.
9. Main character rig: từng mảnh theo xương — chân, thân, tay sau, đầu,
   tay trước; thứ tự vẽ trong rig theo chiều sâu cơ thể.
10. Held props: vật cầm parent vào xương tay, đi theo gesture.
11. Foreground framing: vật tiền cảnh mờ DOF, khung cửa, lá cây, vai người.
12. Effects: smear trail tốc độ, tia nhấn, bụi, giọt mồ hôi, ký hiệu cảm xúc.
13. Graphic inserts: đồng hồ, bảng số, bản đồ, giấy tờ, màn hình app.
14. Picture-in-picture: self-view video call, khung trong khung.
15. Typography/subtitle: chữ nhấn keyword, phụ đề nếu có.
16. Color grading + vignette + final composite: khớp màu toàn khung cuối cùng.

Luật layer:
- Transparency sorting kiểm từng shot; alpha/depth cấu hình theo lớp.
- Foreground và graphic không che hit point, không che mặt lúc emotional beat.
- Nhân vật chính luôn tách khỏi nền bằng anchor color + viền sáng/tối tương phản.
- Ánh sáng nhân vật khớp hướng sáng và nhiệt độ màu của environment layer.
- Depth sorting sai = nhân vật xuyên bàn/tường/vật cầm, lỗi nghiệm thu cứng.

## PHẦN 8 — TÁCH LAYER PHẦN TIẾNG CHI TIẾT

Thứ tự dưới lên trên, voice intelligibility ưu tiên tuyệt đối:

1. Ambience: tiếng nền địa điểm — phòng, phố, trường, thiên nhiên;
   liên tục qua cú cắt, đổi khi đổi địa điểm, lớp thấp nhất.
2. Music bed: underscore quirky pizzicato/marimba; cue chậm ~70 BPM đoạn kể,
   cue ~110 BPM đoạn kết; loop point sạch, crossfade tại điểm đổi khối kể.
3. Foley: bước chân đáp contact pose, cầm/đặt vật, đóng mở cửa, lật giấy,
   va chạm nhẹ — đồng bộ contact frame.
4. SFX nhấn: whoosh chuyển cảnh/vật bay, riser trước reveal,
   impact/downhit tại payoff, pop/click insert xuất hiện, tick đếm số/đồng hồ,
   ding đúng/thành công, buzz sai/cấm, cartoon SFX chỉ ở gag hài.
5. Voice narration: lớp trên cùng, rõ nhất, trung tâm stereo.

Kỹ thuật mix chi tiết:
- Sidechain/automation ducking: nhạc hạ khi voice vào, nâng nhẹ ở pause,
  reveal, montage; không để nhạc che phụ âm đầu/cuối từ.
- EQ cắt tần số tranh giọng nói khỏi nhạc và SFX nền.
- SFX density: beat nhanh SFX thưa ngắn; một điểm nhấn lớn một SFX chính;
  cấm mọi cú cắt đều có SFX.
- Timing: SFX đáp hit point/contact frame; anticipation SFX đi trước
  hành động một nhịp ngắn; decay tự nhiên không cắt cụt.
- Stereo placement: SFX theo vị trí subject trái/phải trong khung,
  ambience rộng, voice trung tâm; kiểm tra mono loa điện thoại.
- Silence có chủ đích trước reveal: rút nhạc, giữ pause, sting hoặc voice vào.
- Thông số đích [ĐO]: integrated -14 đến -16 LUFS, true peak dưới -0,5 dBTP,
  loudness range 3–4 LU, lặng chết dưới 4% thời lượng.
- Kiểm tra cuối ba môi trường: loa điện thoại, tai nghe, mono.

## PHẦN 9 — ĐỒNG BỘ HÌNH–TIẾNG THEO TỪNG BEAT

Một beat hoàn chỉnh chạy như sau, mọi hệ đọc cùng timing chart:
1. Keyword trong voice được đánh dấu cue point trên waveform.
2. Gesture preparation bắt đầu trước keyword một nhịp ngắn.
3. Stroke hành động + hit point hình + foley/SFX đáp cùng một khung hình.
4. Camera movement kết thúc đường cong đúng khung đó.
5. Graphic insert xuất hiện cùng keyword nếu beat chứa số/luật.
6. Hold 0,3–0,8 giây; nhạc ducking giữ dưới voice.
7. Reaction shot hoặc beat kế tiếp; J-cut/L-cut nối tiếng qua cắt.
