# Error Learning — lỗi đã sửa không được mắc lại
Khi người dùng nêu một lỗi và đã sửa xong:
1. Ghi vào assets/error-registry.json bằng python/learn_error.py:
   mô tả lỗi, luật phòng tránh, cách kiểm tra, clip đầu tiên mắc lỗi, ngày.
2. Nếu kiểm tra được bằng máy: thêm luật vào validator tương ứng
   (validate_beats / check_scene_physics / check_expressions).
3. Nếu chỉ kiểm tra được bằng mắt: thêm vào error-catalog và checklist
   tự kiểm tra trong prompt, AI phải rà trước khi gửi.
4. Mọi clip tương tự sau đó: chạy check_error_registry.py trước khi giao,
   và đọc registry trước khi bắt đầu đạo diễn hình.
Luật đã học là vĩnh viễn, chỉ gỡ khi người dùng nói rõ gỡ.
Báo cáo mỗi clip phải nêu: đã kiểm bao nhiêu luật lỗi đã học, đạt hết hay không.
