# App học tiếng Trung giao tiếp: kế hoạch tính năng

Ngày lập: 2026-12-09 · Trạng thái: **bản thử (prototype) v1.2** đã có trong `index.html`

## 1. Mục tiêu

- Người học: người Việt mới bắt đầu, học trên điện thoại.
- Trọng tâm: **nghe và nói giao tiếp**. Không luyện viết chữ Hán.
- Học theo **câu (phrase) dùng được ngay**, ngữ pháp gắn với câu.
- Mọi câu đều **có âm thanh**, phụ đề song ngữ **tiếng Việt + tiếng Anh**.

## 2. Tính năng

| # | Tính năng | Mô tả | Bản thử v0.1 |
|---|-----------|-------|--------------|
| 1 | Bài học theo chủ đề | Chào hỏi, gọi món, hỏi đường, mua sắm, thời gian & hẹn gặp, đi taxi, khách sạn, công việc & sở thích, gia đình, thời tiết, đi khám bệnh, sân bay (HSK 1–3) | Có (12 bài, 10 câu/bài) |
| 2 | Âm thanh | Nghe từng câu, tốc độ 1× / 0.75× / 0.5× | Có (giọng đọc TTS của máy) |
| 3 | Phụ đề song ngữ | Bật/tắt tiếng Việt, tiếng Anh riêng | Có |
| 4 | Pinyin tô màu thanh điệu | Thanh 1 đỏ, 2 xanh lá, 3 xanh dương, 4 tím, nhẹ xám; bật/tắt pinyin và chữ Hán | Có |
| 5 | Ngữ pháp gắn với câu | Mỗi mẫu: công thức, giải thích Việt/Anh, 3 câu ví dụ có âm thanh | Có (3 mẫu/bài) |
| 6 | Shadowing (nhại) | Nghe 3 lượt 0.6× → 0.8× → 1×, sau mỗi lượt có thanh đếm giờ để nói theo | Có |
| 7 | Kiểm tra phát âm | Nói vào micro, app so từng chữ với câu mẫu, tô xanh/đỏ, cho % khớp | Có (khi trình duyệt hỗ trợ nhận giọng nói) |
| 8 | Hội thoại đóng vai | Chọn vai, app đọc lời người kia, đến lượt mình thì nói; có thể che câu | Có |
| 9 | Quiz | Nghe chọn nghĩa; sắp xếp từ thành câu | Có (8 câu/bộ) |
| 10 | Ôn tập lặp lại ngắt quãng (SRS) | Hai chế độ: Nghe → hiểu, Việt → nói; chấm Quên/Khó/Nhớ/Dễ | Có |
| 10b | Câu khó / Đã quên | Tab Ôn tập chia nhóm Đến hạn, Câu khó, Đã quên, Tất cả; xem danh sách và bấm Ôn ngay không cần chờ lịch. Câu tự vào nhóm khi chấm Quên/Khó, sai quiz, phát âm dưới 60%; có nút Khó để tự đánh dấu | Có (v0.2) |
| 11 | Sổ tay câu | Lưu câu yêu thích | Có |
| 12 | Động lực | Chuỗi ngày học, mục tiêu lượt/ngày (10/15/25) | Có |
| 13 | Chế độ chỉ nghe | Mỗi câu: tiếng Trung → tiếng Anh → tiếng Trung, chỉnh tốc độ 0.5–2×; phát hết bài 2 lượt rồi dừng | Có |
| 14 | Trợ lý AI luyện nói tự do | Đã thử rồi bỏ theo yêu cầu (cần tài khoản Claude hoặc API key) | Bỏ |
| 15 | Âm thanh thu sẵn của người bản xứ | Thay TTS bằng file ghi âm | Chưa |
| 16 | Cài như app (PWA), mở khi không có mạng | manifest + biểu tượng + service worker (`sw.js`): cài lên màn hình chính, giao diện mở được khi mất mạng (giọng đọc qua mạng thì vẫn cần mạng). Nhắc học hằng ngày: chưa làm | Có (trừ nhắc học) |
| 23 | Chỉ nghe trong Ôn tập | Nút "Chỉ nghe" ở từng nhóm Đến hạn / Câu khó / Đã quên / Tất cả: nghe lần lượt các câu của nhóm, dùng cùng bộ phát nền và nút trên màn hình khóa | Có |
| 24 | Pinyin trong tab Ngữ pháp | Tiêu đề, công thức (vd 一 + 碗 + 面) và lời giải thích có chữ Hán đều hiện pinyin phía trên từng chữ; nút Pinyin ẩn/hiện | Có |
| 25 | Tiếng Anh trước, tiếng Việt sau | Mọi thẻ câu, ngữ pháp, bài nghe, ôn tập, quiz, popup từ: English hiện trước (chữ đậm), Tiếng Việt bên dưới (chữ mờ); nút English đứng trước Tiếng Việt | Có |
| 26 | Quiz: nút luôn thấy | Nút Kiểm tra / Câu tiếp dính cố định ở đáy màn hình; khung kết quả (Chính xác / đáp án) hiện ngay đầu câu hỏi, không đè lên ô từ, không cần cuộn | Có |
| 27 | Nút Copy câu tiếng Trung | Thẻ câu (cả trong ngữ pháp, ôn tập, đóng vai) và từng câu trong bài nghe có nút Copy: chép chữ Hán (không pinyin, không dịch) vào clipboard, hiện thông báo "Đã copy" | Có |
| 28 | Nghe nền bền hơn | Chế độ chỉ nghe tải trước toàn bộ âm thanh (thanh "Đang tải âm thanh… x/y", có nút Phát luôn) vào bộ nhớ của app; service worker phát lại từ đó nên tắt màn hình không cần mạng. Lần sau không phải tải lại. Câu lỗi tự thử lại 2 lần rồi bỏ qua sang câu kế; chỉ dừng khi 6 câu liên tiếp lỗi | Có |
| 29 | HSK lên đầu trang chủ | Trang chủ: Giáo trình chuẩn HSK 1–3 và Chủ đề mở rộng (HSK 2–3) nằm trên, rồi mới đến Bài học cơ bản và Nghe đoạn dài | Có |
| 30 | Giọng đọc thu sẵn | Toàn bộ câu, từ, ví dụ ngữ pháp, bài nghe (tiếng Trung) và phần dịch tiếng Anh có file âm thanh riêng (thư mục audio/, ~6.000 file .ogg, giọng máy tổng hợp offline). Phát ổn định hơn, không phụ thuộc giọng của điện thoại; nút "Tải toàn bộ âm thanh" trong Cài đặt để dùng offline. Nếu chưa tải được file thì tự dùng giọng điện thoại | Có |
| 31 | Sao lưu / khôi phục tiến độ | Cài đặt → Sao lưu tiến độ: tải file .json, hoặc Chia sẻ (gửi qua Zalo / Drive / email); Khôi phục từ file. Thống kê nhắc khi quá lâu chưa sao lưu | Có |
| 32 | Thống kê | Chuỗi ngày, tổng ngày học, số thẻ đã học / đã thuộc, biểu đồ 30 ngày, tiến độ HSK 1–4 và theo chủ đề, mức nhớ, độ chính xác thanh điệu | Có |
| 33 | Luyện phát âm | 3 chế độ: Thanh điệu (1 chữ), Từ 2 âm tiết (cặp thanh), Âm dễ nhầm (15 nhóm: n/l, zh/z, ch/c, sh/s, q/ch, x/sh, b/p, d/t, g/k, u/ü, an/ang, en/eng, in/ing, ian/iang, r/l) có mẹo phát âm tiếng Việt; câu sai được hỏi lại | Có |
| 34 | Giáo trình HSK 4 | 20 bài theo mục lục 新HSK教程4 (80 điểm ngữ pháp từ file NguPhap_HSK4), mỗi bài ~24 từ mới theo chủ đề + bài nghe tự soạn; nút HSK 4 ở trang chủ | Có |
| 35 | 2 bài nghe thêm cho mỗi bài giáo trình | 70 bài HSK 1–4 mỗi bài có thêm 2 đoạn nghe (1 độc thoại hoặc thông báo/nhật ký, 1 hội thoại), tổng 3 bài nghe mỗi bài; chọn "Bài nghe 1/2/3" trong tab Bài nghe. Có đủ pinyin, Hán Việt, dịch, giọng thu sẵn | Có |
| 36 | Nghe & dịch | Nút "Nghe & dịch" ở mọi bài nghe và tab Hội thoại: mỗi câu Trung 2 lần, đọc bản dịch tiếng Anh, Trung lần 3, hết đoạn phát lại cả đoạn không dịch | Có |
| 22 | Âm Hán Việt | Nút "Hán Việt" (bật mặc định) hiện âm Hán Việt nghiêng dưới từng từ ở thẻ từ, câu, bài nghe, và trong khung nghĩa khi bấm từ (ví dụ 衣服 → y phục, 美 → mỹ, 女 → nữ). Âm ghép theo từng chữ, lấy từ dữ liệu CVDICT / hanviet-pinyin-wordlist (ph0ngp, MIT), chọn đúng âm theo pinyin (银行 → ngân hàng). Từ không có dữ liệu, từ ngữ pháp (的, 了, 吗…) và đại từ (我, 你, 这…) để trống | Có |
| 21 | Chỉ nghe chạy nền | Chế độ chỉ nghe phát bằng một trình phát âm thanh thật (giọng qua mạng, khoảng lặng là file âm thanh im lặng) nên vẫn chạy khi tắt màn hình hoặc mở app khác. Nút trên thanh thông báo / màn hình khóa: phát, tạm dừng, câu trước, câu sau, dừng. Nếu giọng mạng không phát được thì tự chuyển về giọng máy (chỉ chạy khi mở màn hình) | Có |
| 17 | Bài chủ đề mở rộng (HSK 2–3) | 24 bài: gọi điện thoại, ngân hàng, thuê nhà, công ty, quán cà phê, mua hàng online, tàu hỏa, cắt tóc, xem phim, đến nhà bạn, thể thao, Tết, gọi đồ ăn, lớp học tiếng Trung, bưu điện, sửa đồ, tham quan, hẹn hò, siêu thị, hiệu thuốc, tàu điện ngầm, đám cưới, karaoke, làm SIM. Mỗi bài 8–10 câu, 2–3 mẫu ngữ pháp, hội thoại, quiz | Có (24 bài) |
| 18 | Nghe đoạn dài | 24 bài (12 bài một người nói, 12 bài hội thoại hai người). Nghe cả đoạn (hai giọng khác nhau), chỉnh tốc độ, bấm từng từ xem nghĩa Việt/Anh, dịch từng câu hoặc cả đoạn | Có (24 bài) |
| 19 | Nguồn giọng đọc | Tự động / giọng máy / giọng qua mạng (khi máy không phát được tiếng) | Có |
| 20 | Giáo trình chuẩn HSK 1–3 | Theo mục lục bộ Giáo trình chuẩn HSK (tài liệu trong `Tai lieu`): HSK 1 15 bài, HSK 2 15 bài, HSK 3 20 bài. Mỗi bài có 3 phần: Từ vựng (từ mới của bài, có âm thanh, chấm phát âm, vào ôn tập), Ngữ pháp (các điểm ngữ pháp của bài, ví dụ mới), Bài nghe (hội thoại hoặc đoạn văn mới viết theo chủ đề và từ của bài, bấm từ xem nghĩa, dịch từng câu / cả đoạn). Không có quiz. Bài nghe được viết lại, không chép nguyên văn sách | Có (50 bài) |

## 3. Cấu trúc nội dung mỗi bài

1. **Câu**: 10 câu cốt lõi, mỗi câu có pinyin, chữ Hán, nghĩa Việt, nghĩa Anh.
2. **Ngữ pháp**: 3 mẫu câu rút ra từ chính các câu trong bài.
3. **Hội thoại**: 8–11 lượt lời, 2 vai.
4. **Quiz**: tự sinh từ các câu trong bài.

Dữ liệu câu viết theo dạng `汉字:pin+yin`, mỗi từ cách nhau một dấu cách, dấu câu là một mục riêng. Pinyin ghi theo **cách đọc thực tế** (biến điệu của 一 và 不).

## 4. Kỹ thuật

- Một file `index.html` duy nhất (HTML + CSS + JavaScript), không cần cài đặt.
- Âm thanh: Web Speech API (`speechSynthesis`, giọng `zh-CN`). Trên Android cần có giọng Google tiếng Trung; trên iPhone dùng giọng Tingting.
- Nhận giọng nói: khi mở trong Claude, dùng tính năng dictation của trang; mở trực tiếp bằng trình duyệt thì chưa có (cần thêm Web Speech Recognition ở bản sau).
- Lưu tiến độ: `localStorage` trên máy; khi mở trong Claude còn đồng bộ vào tài khoản.

## 5. Việc tiếp theo đề xuất

1. Dùng thử 3 bài trên điện thoại, ghi lại chỗ khó dùng.
2. Thêm bài nghe đoạn dài và bài HSK 3.
3. Chuyển sang PWA cài được (biểu tượng màn hình chính, offline, nhắc học).
