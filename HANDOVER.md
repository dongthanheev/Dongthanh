# Bàn giao dự án "Nói tiếng Trung"

Tài liệu cho AI / lập trình viên tiếp quản. Cập nhật 2026-12-16, phiên bản v2.0.

## 1. Mục tiêu và người dùng
- Người dùng: Thanh Vu, nói tiếng Việt. **Mọi câu trả lời phải bằng tiếng Việt.**
- App học tiếng Trung giao tiếp cho người mới: câu mẫu, ngữ pháp gắn với câu, có âm thanh, phụ đề Anh + Việt (Anh trước, Việt sau), **không luyện viết**.
- Dùng chính trên Chrome Android qua GitHub Pages: https://dongthanheev.github.io/Dongthanh/ (repo `dongthanheev/Dongthanh`, nhánh `main`, Pages phát từ thư mục gốc).
- Đã yêu cầu bỏ: trợ lý AI (không thêm lại nếu không được yêu cầu).
- Không dùng thư mục `E:\AI_Engineering` (dự án khác); thư mục làm việc trên máy người dùng là `E:\AI Chinese`.

## 2. Cấu trúc repo
| Đường dẫn | Nội dung |
|---|---|
| `index.html` | Toàn bộ app (một file ~900 KB, một khối script, không build). |
| `sw.js` | Service worker: cache vỏ app (network-first), `ntt-aud` (cache-first cho `/audio/`), `ntt-tts` (clip Google). Đổi số phiên bản `ntt-vNN` mỗi lần phát hành. |
| `manifest.webmanifest`, `icons/` | PWA. |
| `audio/*.ogg` | 7.829 file giọng thu sẵn (~45 MB, Opus 24 kbps mono). |
| `KE_HOACH.md` | Bảng tính năng (hàng 1–36). Thêm một hàng mỗi khi thêm tính năng. |
| `tools/` | Toàn bộ script tạo nội dung/âm thanh/kiểm thử (xem mục 6). |

## 3. Mô hình dữ liệu trong index.html
- Token một từ: `汉字:pin+yin` (mỗi chữ một âm tiết; từ có 儿 viết `哪儿:nǎ+r`; dấu câu tách riêng `， 。 ？ ！ 、 ： ；`, không dùng dấu ngoặc kép “”).
- Sandhi 一/不 ghi thẳng vào pinyin (一个 → yí ge, 一起 → yì+qǐ, 不是 → bú shì). Bổ ngữ khả năng dùng thanh nhẹ `bu` (拿不了 → bu+liǎo).
- `LESSONS`: `{id,lv,gt,rd,seal,title,en,roles,phrases,grammar:[{t,te,pat,vi,en,ex}],dialog}`.
  - Bài cơ bản: không có `lv`. Chủ đề mở rộng: `lv:3`. Giáo trình chuẩn: `lv:'g1'..'g4'`, `gt:1` (HSK 1: h101–h115, HSK 2: h201–h215, HSK 3: h301–h320, HSK 4: h401–h420). Bài giáo trình không có quiz (người dùng yêu cầu).
- `READS`: các bài nghe `{id,k:'mono'|'dia',roles,lines:[{r,s,vi,en}],gt,of}`.
  - `gh###` = bài nghe gốc của bài giáo trình (`rd` của lesson trỏ tới). `gx<bài><a|b>` có `of:'h###'` = 2 bài nghe thêm. Bài nghe gt:1 không hiện ở mục "Nghe đoạn dài".
  - Tab "Bài nghe" của bài giáo trình hiện chip Bài nghe 1/2/3 (`lessonReads`, `view.rx`).
- `GL` (+ các khối `GL2` ngay sau dòng GL): từ điển bấm-để-xem-nghĩa, khóa là chữ Hán. **Mọi từ trong bài nghe phải có trong GL.**
- `HVC`: bảng Hán Việt theo từng chữ (khóa = chữ + âm tiết). `PYR`: bản đồ pinyin ruby cho phần chữ Hán nằm trong tiêu đề/giải thích ngữ pháp. `AUD`: danh sách khóa file âm thanh nhúng trong `/*AUD*/…/*/AUD*/`.
- Trạng thái người dùng: `localStorage` khóa `zh-giaotiep-v1` (`S`), có sao lưu/khôi phục JSON trong Cài đặt.

## 4. Tính năng chính (đã có)
Bài học (cơ bản, mở rộng, giáo trình HSK 1–4), thẻ câu + ngữ pháp, hội thoại đóng vai, quiz, ôn tập SRS (nhóm Câu khó / Đã quên, "Ôn ngay"), chế độ chỉ nghe (nghe nền, Media Session, tải trước vào Cache API), **Nghe & dịch** (mỗi câu: Trung ×2, Anh, Trung lần 3, hết đoạn phát lại cả đoạn), nói và chấm điểm bằng pinyin, ghi âm nghe lại giọng mình, nút Copy, bật/tắt Pinyin / Chữ Hán / Hán Việt / Anh / Việt, thống kê, luyện phát âm (thanh điệu, từ 2 âm tiết, 15 nhóm âm dễ nhầm), sao lưu/khôi phục tiến độ, PWA.

Sự thật về micro (đã kiểm chứng): trong artifact của Claude, dictation chỉ trả văn bản; trên Android Chrome không chạy đồng thời SpeechRecognition và getUserMedia nên luồng là Nói (chấm điểm) rồi nút "Ghi âm để nghe lại".

## 5. Âm thanh thu sẵn (quan trọng)
- Là **giọng máy tổng hợp**, không phải người thật. Tiếng Trung: sherpa-onnx 2.0.4 + `matcha-icefall-zh-baker` + `vocos-22khz-univ.onnx` (tốc độ 0.8 cho ≤2 chữ, 0.95 còn lại; đã sửa lexicon `shei2`→`shui2`). Tiếng Anh: gói pip `piper-tts` với `en_US-lessac-medium`. Mỗi clip chuẩn hóa đỉnh 0.89, thêm `adelay=100,apad=pad_dur=0.2`, mã hóa libopus 24k.
- Khóa file = `'z'|'e' + cyrb53(text).toString(36)` (bản Python trong `tools/h.py`, đã kiểm khớp JS).
- Trong `speak()`: nếu có file thì phát file, lỗi thì rơi về giọng điện thoại (`speakNative`) rồi giọng mạng. Cài đặt có "Nguồn giọng đọc" và nút tải toàn bộ âm thanh (`audAll`).
- Mô hình TTS (~650 MB) **không** nằm trong bản sao lưu; tải lại từ trang phát hành của k2-fsa/sherpa-onnx (`tts-models`: matcha-icefall-zh-baker, `vocoder-models`: vocos-22khz-univ) và Hugging Face rhasspy/piper-voices.
- Nội dung mới LUÔN cần clip mới: dựng lại `items.json` (`tools/mkitems.py`), chạy `tools/gen.py items.json audio/` (chạy tiếp, bỏ qua file đã có), rồi `tools/embed.py`.

## 6. Quy trình thêm nội dung (tools/)
Các script có đường dẫn cứng `/tmp/...` và `/home/user/dongthanh/` — sửa lại cho môi trường mới.
1. **Bài giáo trình / bài học**: viết `les.js` (xem `tools/content/h4a..h4d` làm mẫu) → `glgen.js <thư mục>` (sinh `gl.txt` từ từ vựng + `glm.txt` viết tay) → `chk.js <thư mục>` (báo token sai và từ thiếu GL) → `integrate.py <thư mục>` (chèn vào index.html). `vdup.py` kiểm từ trùng giữa các bài.
2. **Bài nghe thêm** (cách nhanh): viết file văn bản như `tools/content/h1.txt` (`@h101a|mono|tiêu đề|English|印章|A=..;B=..` rồi mỗi câu `chữ Hán tách từ ‖ Việt ‖ Anh`), chạy `build_reads.py <thư mục ra> files...` → sinh `reads.js` + `missing.txt` (từ chưa có nghĩa; bổ sung `glm.txt`). Pinyin lấy từ chính từ điển của app + pypinyin + sandhi 一/不, nên rà lại từ đa âm.
3. Sau đó: `hvbuild.py` (HVC) và `pybuild.py` (PYR) rồi dán lại vào index.html; `dump.js` + `mkitems.py` + `gen.py` + `embed.py` cho âm thanh.
4. Tăng `ntt-vNN` trong `sw.js`, thêm hàng vào `KE_HOACH.md`, thử bằng Playwright (`tools/tests/*.js`, cần `python3 -m http.server 8765` trong thư mục repo), commit, push.
- Dữ liệu Hán Việt: npm `hanviet-pinyin-words` (CVDICT, ph0ngp, MIT) + opencc s2t.

## 7. Phát hành
Mỗi lần thay đổi, đưa lên cả 3 nơi: (1) push repo (kiểm tra build Pages: `gh api repos/dongthanheev/Dongthanh/actions/runs?per_page=1`), (2) chép vào `E:\AI Chinese` (index.html, sw.js, KE_HOACH.md, audio), (3) artifact "Nói tiếng Trung" (slug `67eaa7af-9259-47e0-986e-c5ba579ea666`, chỉ index.html; artifact không có file audio nên dùng giọng dự phòng; nút tải file sao lưu không chạy trong artifact).

## 8. Quy ước nội dung
- Bài giáo trình HSK 1–3 bám mục lục sách HSK标准教程 trong `E:\AI Chinese\Tai lieu`; HSK 4 bám file ngữ pháp `NguPhap_HSK4_HuongPham.pdf` (20 bài × 4 điểm), **từ vựng HSK 4 chọn theo chủ đề vì chưa có sách HSK 4** — nếu người dùng có sách, đối chiếu lại.
- Bài nghe là văn bản tự soạn, không chép từ sách. Không dùng ngoặc kép “”. Tiếng Anh hiện trước tiếng Việt ở mọi nơi.

## 9. Chưa làm / ý tưởng
Giọng người thật thu âm; nhắc học hằng ngày; lịch sử điểm nói; ôn nội dung theo thanh điệu sai. Nghe nền khi tắt màn hình **chưa xác nhận trên điện thoại thật** (đã có Media Session + audio cache, cần người dùng thử).

## 10. Bẫy đã gặp
- `speechSynthesis` Android có thể treo → đã có cơ chế phục hồi và giọng thay thế.
- Không có dịch vụ phát âm Google trong môi trường dựng (bị chặn) nên không kiểm được `translate_tts`; giờ ưu tiên file cục bộ.
- Pinyin sandhi 一/不 và từ 儿 phải theo quy ước ở mục 3, nếu không `chk.js` báo lỗi.
- Công cụ chép file sang máy người dùng không nhận thư mục: nén thành nhiều file `.pak` (zip), đặt thẳng vào `/mnt/project-files/chinese-app/`, đợi vài phút rồi chép; mỗi đường dẫn từng lỗi 404 phải đổi tên mới.
