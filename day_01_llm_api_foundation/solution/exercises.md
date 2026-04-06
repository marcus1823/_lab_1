# Ngày 1 — Bài Tập & Phản Ánh
## Nền Tảng LLM API | Phiếu Thực Hành

**Thời lượng:** 1:30 giờ  
**Cấu trúc:** Lập trình cốt lõi (60 phút) → Bài tập mở rộng (30 phút)

---

## Phần 1 — Lập Trình Cốt Lõi (0:00–1:00)

Chạy các ví dụ trong Google Colab tại: https://colab.research.google.com/drive/172zCiXpLr1FEXMRCAbmZoqTrKiSkUERm?usp=sharing

Triển khai tất cả TODO trong `template.py`. Chạy `pytest tests/` để kiểm tra tiến độ.

**Điểm kiểm tra:** Sau khi hoàn thành 4 nhiệm vụ, chạy:
```bash
python template.py
```
Bạn sẽ thấy output so sánh phản hồi của GPT-4o và GPT-4o-mini.

---

## Phần 2 — Bài Tập Mở Rộng (1:00–1:30)

### Bài tập 2.1 — Độ Nhạy Của Temperature
Gọi `call_openai` với các giá trị temperature 0.0, 0.5, 1.0 và 1.5 sử dụng prompt **"Hãy kể cho tôi một sự thật thú vị về Việt Nam."**

**Bạn nhận thấy quy luật gì qua bốn phản hồi?** (2–3 câu)
> Khi tăng từ 0.0 đến 1.5 thì câu trả lời trở nên kém ổn định hơn, có nhiều sự sáng tạo và đa dạng hơn. Ở temperature 0.0, câu trả lời rất chính xác và ít biến thể, trong khi ở temperature 1.5, câu trả lời có thể chứa nhiều thông tin không chính xác hoặc không liên quan.

**Bạn sẽ đặt temperature bao nhiêu cho chatbot hỗ trợ khách hàng, và tại sao?**
> Em sẽ đặt temperature ở mức 0.2 hoặc 0.3 để đảm bảo câu trả lời chính xác và nhất quán, đồng thời vẫn có một chút linh hoạt để tránh cảm giác máy móc quá mức.

---

### Bài tập 2.2 — Đánh Đổi Chi Phí
Xem xét kịch bản: 10.000 người dùng hoạt động mỗi ngày, mỗi người thực hiện 3 lần gọi API, mỗi lần trung bình ~350 token.

**Ước tính xem GPT-4o đắt hơn GPT-4o-mini bao nhiêu lần cho workload này:**
> GPT-4o đắt hơn GPT-4o-mini khoảng 16.67 lần ($0.010 / 0.0006$). Với workload 10.000 người dùng x 3 lần/ngày x 350 token (~10.5 triệu token/ngày)

**Mô tả một trường hợp mà chi phí cao hơn của GPT-4o là xứng đáng, và một trường hợp GPT-4o-mini là lựa chọn tốt hơn:**
> Trường hợp dùng GPT-4o: Khi cần phân tích các tài liệu pháp lý phức tạp hoặc giải các bài toán logic khó. Trường hợp dùng GPT-4o-mini: Khi làm các tác vụ đơn giản như phân loại email rác, tóm tắt ý chính của tin nhắn ngắn hoặc dịch thuật cơ bản.

---

### Bài tập 2.3 — Trải Nghiệm Người Dùng với Streaming
**Streaming quan trọng nhất trong trường hợp nào, và khi nào thì non-streaming lại phù hợp hơn?** (1 đoạn văn)
> Streaming cực kỳ quan trọng đối với các ứng dụng Chatbot trực tiếp vì nó giúp giảm "độ trễ cảm nhận" tạo cảm giác giống như giao tiếp trực tiếp, người dùng thấy chữ chạy ra ngay lập tức thay vì đợi 5-10 giây. Ngược lại, non-streaming phù hợp hơn cho các tác vụ xử lý ngầm như gửi mail tự động, phân tích dữ liệu hàng loạt hoặc khi cần xử lý kết quả JSON hoàn chỉnh trước khi làm bước tiếp theo.


## Danh Sách Kiểm Tra Nộp Bài
- [ ] Tất cả tests pass: `pytest tests/ -v`
- [ ] `call_openai` đã triển khai và kiểm thử
- [ ] `call_openai_mini` đã triển khai và kiểm thử
- [ ] `compare_models` đã triển khai và kiểm thử
- [ ] `streaming_chatbot` đã triển khai và kiểm thử
- [ ] `retry_with_backoff` đã triển khai và kiểm thử
- [ ] `batch_compare` đã triển khai và kiểm thử
- [ ] `format_comparison_table` đã triển khai và kiểm thử
- [ ] `exercises.md` đã điền đầy đủ
- [ ] Sao chép bài làm vào folder `solution` và đặt tên theo quy định 
