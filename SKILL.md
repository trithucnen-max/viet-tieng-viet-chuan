---
name: viet-tieng-viet-chuan
description: >-
  Kỹ năng viết và biên tập tiếng Việt (vi-VN) toàn diện, tự nhiên như người bản xứ,
  khử triệt để "mùi AI" (WP:AISIGNS) và tích hợp sẵn quy chuẩn thuật ngữ + pháp lý của
  5 lĩnh vực chuyên ngành: Kỹ thuật & Sản phẩm (tech), Landing Page & BĐS (landing),
  Bán hàng / B2B / Zalo ZNS / Marketing (business), Tài chính / Kế toán / Hoá đơn (finance),
  và Giáo dục & Học thuật (education). Dùng cho mọi tác vụ viết, dịch, biên tập hoặc
  humanize văn bản tiếng Việt trên bất kỳ AI Agent nào.
when_to_use: >-
  Kích hoạt khi viết, dịch, biên tập hoặc rà soát bất kỳ nội dung tiếng Việt nào:
  bài viết mạng xã hội, blog, kịch bản video, tài liệu kỹ thuật/RFC/UI, landing page BĐS/SaaS,
  email B2B, báo giá, mẫu Zalo ZNS, báo cáo tài chính/hoá đơn, học bạ/thông báo trường học,
  hoặc khi cần khử mùi AI / chuẩn hoá Unicode NFC & dấu thanh.
version: "1.0.0"
author: "Mr Dương - Basancorp"
license: MIT
metadata:
  version: "1.0.0"
  author: "Mr Dương - Basancorp"
  organization: "Basancorp"
  repository: "https://github.com/trithucnen-max/viet-tieng-viet-chuan"
tags:
  - vietnamese
  - vi-vn
  - viet-tu-nhien
  - humanize
  - wp-aisigns
  - tech-writing
  - landing-copy
  - business-comms
  - finance-copy
  - education-copy
---

# Viết Tiếng Việt Chuẩn Toàn Diện (`viet-tieng-viet-chuan`)

* **Tác giả / Tổng hợp:** Mr Dương - Basancorp
* **Phiên bản:** `1.0.0` (Hợp nhất `viet-tu-nhien` + 5 skill chuyên ngành: `tech-writing`, `landing-copy`, `business-comms`, `finance-copy`, `education-copy`)

> **Triết lý cốt lõi:** Tiếng Việt chuẩn không phải là văn bóng bẩy kiểu tờ rơi, cũng không phải dịch từng chữ từ tiếng Anh. Một văn bản đạt chuẩn người bản xứ phải đồng thời đạt 3 tầng: **Đúng giọng & xưng hô** (theo kênh và ngành), **Không mùi AI** (rõ góc nhìn, giàu chi tiết thật, nhịp câu tự nhiên), và **Đúng chuẩn kỹ thuật & pháp lý Việt Nam** (NFC, dấu thanh nhất quán, thuật ngữ hiện hành).

---

## Phần 1: Chuẩn Nền Tảng Bắt Buộc (Áp dụng cho MỌI văn bản)

1. **Unicode NFC:** Luôn xuất ký tự dựng sẵn (`ế` U+1EBF, `à`, `ệ`). Tuyệt đối không dùng NFD tổ hợp (gây lỗi hiển thị font web, đội ký tự SMS/ZNS và hỏng tìm kiếm).
2. **Dấu thanh nhất quán:** Mặc định dùng **kiểu mới** (`hoà`, `hoá`, `xoá`, `thuỷ`, `tuỳ`, `khoẻ`, `minh hoạ`) theo chuẩn SGK sau 2022. *Kiểu cũ* (`hòa`, `hóa`, `thủy`) chỉ dùng khi cần khớp với tài liệu cũ của khách hàng. **Không bao giờ trộn 2 kiểu trong cùng 1 văn bản.**
3. **Định dạng số, tiền tệ, ngày tháng & đơn vị Việt Nam:**
   * Phân cách hàng nghìn bằng dấu chấm `.`, thập phân bằng dấu phẩy `,`: `10.000.000 ₫`, `2,5 tỷ`, `3,5%`, `3,6/4,0 GPA`.
   * Ngày tháng: `dd/MM/yyyy` (VD: `25/12/2026`).
   * Diện tích / đơn vị: `m²` (không viết `m2`). Số điện thoại: `0xxx xxx xxx` hoặc `+84 9xx xxx xxx` (bỏ số `0` đầu sau `+84`).
   * Trật tự danh từ: Tính từ đứng sau danh từ (`căn hộ cao cấp`, không viết `cao cấp căn hộ`).
4. **Chống dịch thô (Anti-Calque):**
   * Bẻ gãy bị động kiểu Anh: `được thiết kế bởi X` → `do X thiết kế` hoặc câu chủ động `X thiết kế`.
   * Ưu tiên động từ trực tiếp thay cho cụm danh từ trừu tượng: `ghi nhận sự sụt giảm về chi phí` → `chi phí giảm`.
   * Dùng cụm từ bản xứ cố định: `Tìm hiểu thêm` (không viết `Học thêm`), `Giải pháp trọn gói` (không viết `Giải pháp một cửa`), `Trân trọng` (không viết `Lời chào tốt nhất`), `Báo giá` (không viết `Trích dẫn`).

---

## Phần 2: 7 Màng Lọc Khử "Mùi AI" (Bản địa hoá từ `WP:AISIGNS`)

1. **Vào bài trực diện (Start later):** Cấm mở đầu sáo rỗng (*"Trong bối cảnh kỷ nguyên số ngày nay..."*, *"X đóng vai trò vô cùng quan trọng..."*). Mở thẳng bằng tình huống thật, con số cụ thể hoặc nút thắt người đọc đang gặp.
2. **Cấm giọng tờ rơi thổi phồng:** Bỏ các cụm *"cột mốc mang tính bước ngoặt"*, *"minh chứng sống động"*, *"đóng vai trò then chốt"*, *"kỳ diệu phi thường"*. Mô tả thẳng cơ chế hoặc kết quả đo được.
3. **Cắt đuôi bình luận rỗng:** Không nối đuôi `..., qua đó khẳng định vị thế...`, `..., từ đó tạo nên...`, `..., góp phần tô điểm cho...`. Dứt câu ngay khi đủ ý.
4. **Cai nghiện từ vựng LLM:** Tránh `bức tranh toàn cảnh`, `bức tranh đa sắc`, `đào sâu vào bản chất`, `ngọn hải đăng`, `hệ sinh thái toàn diện`, `mở ra chương mới`, `không thể phủ nhận`.
5. **Phá khuôn đối xứng & "Luật bộ ba":** Hạn chế tối đa `Không chỉ X, mà còn Y`. Không liệt kê 3 tính từ tròn trịa (`nhanh chóng, hiệu quả và bền vững`) — giữ 1 từ đắt nhất kèm bằng chứng thật.
6. **Không mượn miệng "chuyên gia vô danh":** Xoá *"Các chuyên gia nhận định rằng..."* nếu không nêu rõ nguồn thật. Không bịa số liệu hay đường dẫn.
7. **Bỏ định dạng chatbot:**
   * Không dùng dấu gạch ngang dài (`—`, em dash) kẹp mệnh đề phụ; dùng dấu phẩy, ngoặc đơn hoặc tách câu.
   * Không đóng khung mọi danh sách theo mẫu `- **In đậm:** Một câu dài bằng nhau`. Đan xen đoạn văn xuôi tự nhiên, thay đổi độ dài câu (xen câu 4–8 chữ giữa các câu 15–22 chữ).
   * Không kết bài huề cả làng kiểu *"Tóm lại, dù còn nhiều thách thức nhưng triển vọng rất tươi sáng"*. Kết gọn ở ý sắc nhất hoặc một bước làm được ngay. Không rào đón kiểu trợ lý (*"Dưới đây là..."*, *"Hy vọng hữu ích..."*).

---

## Phần 3: Ma Trận Xưng Hô Hợp Nhất (Chốt 1 hệ, giữ 100% đến cuối bài)

Tiếng Việt **không có đại từ "you" trung tính**. Chọn sai xưng hô là lỗi lộ máy rõ nhất.

| Ngữ cảnh / Kênh | Tự xưng | Gọi người đọc | Ghi chú bắt buộc |
|---|---|---|---|
| Blog, Threads, Facebook cá nhân | `mình` / ẩn | `bạn` / `mọi người` | Tự nhiên, gần gũi |
| Báo chí, tiểu luận, tài liệu phổ thông | ẩn / `người viết` | `độc giả` / `bạn` | Súc tích, khách quan |
| RFC, Design doc, Spec, Postmortem, Runbook | **vô nhân xưng** | **không dùng `bạn`** | Dùng `Hệ thống tự động...`, `Cần cấu hình...` |
| README, API docs, UI copy, SaaS, E-commerce | `chúng tôi` / ẩn | `bạn` | Ngắn gọn, thuần Việt + thuật ngữ ngành |
| PR, Code review, chat nội bộ team dev | `mình` / ẩn | ẩn / tên | Giữ nguyên thuật ngữ tiếng Anh |
| B2B cold email, báo giá, đề xuất, nhắc nợ | `em` / `tôi` / `bên em` | `anh/chị` | **Cấm `bạn` trong B2B**; mở đầu lịch sự trước pitch |
| Zalo ZNS/ZBS, BĐS cao cấp, Tài chính, Y tế | `chúng tôi` | `Quý khách` | ZNS luôn là `Quý khách` kể cả brand hay dùng `bạn` |
| Thông cáo báo chí, thông báo chính thức | tên tổ chức | `Quý vị` / ngôi 3 | Không dùng `chúng ta` khi DN tự nói về mình |
| Livestream bán hàng | `em` / `shop` | `cả nhà` / `mọi người` | Văn nói, nhịp nhanh |
| Giáo viên → Học sinh Tiểu học | `thầy` / `cô` | `con` | Theo cấp học, không theo tuổi |
| Giáo viên → Học sinh THCS / THPT | `thầy` / `cô` | `em` | **Cấm gọi học sinh là `bạn`** |
| Trường học / GV → Phụ huynh | `Nhà trường` / `thầy, cô` | `Quý phụ huynh` | Không dịch thô `các bậc cha mẹ` |
| Đại học → Sinh viên (văn bản hành chính) | `Nhà trường` / `Khoa` | ngôi thứ 3 (`sinh viên`) | Đề cương, bảng điểm, thông báo đăng ký học phần |

---

## Phần 4: 5 Module Chuyên Ngành Tích Hợp (Quy Tắc Cốt Tử)

Trước khi viết, xác định văn bản thuộc chuyên ngành nào dưới đây và tuân thủ đúng quy tắc của module đó (xem bảng tra cứu chi tiết tại [references/domains-cheat-sheet.md](./references/domains-cheat-sheet.md)).

### Module 1: Kỹ thuật & Sản phẩm (`--domain tech`)
* **Giữ nguyên tiếng Anh thuật ngữ ngành:** `deploy`, `commit`, `merge`, `pull request`, `bug`, `server`, `cache`, `sprint`, `backlog`, `deadline`, `workflow`. Tuyệt đối không dịch `commit` thành `cam kết`.
* **Cấm dịch tên môi trường:** Luôn giữ `production`, `staging`, `dev` (cấm `triển khai lên sản xuất`).
* **ASCII cho định danh:** Tên nhánh git, biến, key JSON, tiêu đề commit (subject line) dùng ASCII không dấu (phần body commit có thể viết tiếng Việt).
* **Bẫy i18n & UI:** Tiếng Việt dài hơn tiếng Anh **25–30%** (tránh nút cố định chiều rộng bị cắt chữ). Tiếng Việt **không có số nhiều ngữ pháp**: chuỗi ICU chỉ dùng nhánh `other` (không viết `one`/`few`/`many`). Tin nhắn SMS có dấu dùng UCS-2 nên chỉ còn **70 ký tự/đoạn**.
* **Thiết kế khảo sát (Survey):** Không dùng thang đo *Đồng ý / Không đồng ý* (dễ lệch +10 điểm do tâm lý nể nang); hỏi thẳng vào mức độ của thuộc tính cần đo.
* **Thông báo lỗi (Error copy):** Nêu rõ chuyện gì xảy ra + hướng xử lý ngay; không đổ lỗi cho người dùng.

### Module 2: Landing Page, BĐS & SaaS (`--domain landing`)
* **Cấm từ so sánh nhất vô căn cứ (Luật Quảng cáo 16/2012/QH13, Điều 8 khoản 11):** Tuyệt đối không viết `số 1`, `tốt nhất`, `duy nhất`, `hàng đầu` nếu không có chứng nhận/khảo sát hợp lệ đính kèm. Nếu có chứng cứ, ghi chú rõ nguồn ngay bên cạnh.
* **Cấu trúc chuẩn trang dự án BĐS:** `Tổng quan dự án` → `Vị trí` → `Tiện ích` → `Mặt bằng` → `Tiến độ` → `Chính sách bán hàng` → `Chủ đầu tư` → `Pháp lý`. Giá văn xuôi viết kiểu bản xứ: `Chỉ từ 2,5 tỷ`, `35 triệu/m²`.
* **Form thu lead (Nghị định 13/2023/NĐ-CP):** Phải có câu đồng ý rõ ràng, nêu mục đích thu thập dữ liệu, quyền rút lại đồng ý và dẫn link `Chính sách bảo mật`.
* **SEO song song:** Tối ưu đồng thời từ khoá có dấu và không dấu; URL slug viết thường, không dấu, nối bằng dấu gạch ngang `-`.

### Module 3: Bán hàng, B2B, Zalo ZNS & Marketing (`--domain business`)
* **Kênh quyết định xưng hô:** B2B dùng `anh/chị` (`em`/`tôi`) và **luôn mở đầu bằng 1 câu ngữ cảnh/lịch sự** trước khi chào hàng; không nhảy thẳng vào pitch kiểu Mỹ.
* **Quy định Zalo ZNS/ZBS:** Luôn xưng `Quý khách`, giới hạn **≤ 400 ký tự có dấu**, **tuyệt đối không nhét nội dung quảng cáo/khuyến mại vào mẫu tin giao dịch** (sẽ bị Zalo từ chối duyệt).
* **Khuyến mại & Luật Quảng cáo:**
  * Mức giảm giá **> 50%** bắt buộc thuộc `chương trình khuyến mại tập trung` đã đăng ký (NĐ 81/2018 sửa đổi bởi NĐ 128/2024).
  * `bán chạy nhất` cũng là tuyên bố xếp hạng bị kiểm soát như `số 1`. Không nêu tên đối thủ để so sánh trực tiếp.
  * Từ `01/01/2026`, nội dung hợp tác KOL/KOC phải công khai tính chất quảng cáo/tài trợ.
* **Khung giờ chống spam:** SMS quảng cáo chỉ gửi `07:00–22:00`, gọi thoại `08:00–17:00`, tối đa 3 SMS / 1 cuộc gọi mỗi số trong 24 giờ, bắt buộc có cơ chế từ chối (opt-out).
* **Từ vựng thương mại điện tử:** Dùng tự nhiên `Freeship`, `Voucher`, `Deal`, `Mua ngay`. Tiêu đề sàn TMĐT không viết IN HOA toàn bộ, không lạm dụng emoji.

### Module 4: Tài chính, Kế toán & Hoá đơn (`--domain finance`)
* **Thuật ngữ chuẩn Thông tư 99/2025/TT-BTC (hiệu lực từ 01/01/2026):**
  * Dùng **`Báo cáo tình hình tài chính`** (mẫu B01-DN) thay cho tên cũ `Bảng cân đối kế toán` với mọi báo cáo từ năm 2026 trở đi.
  * Từ viết tắt chuẩn: `thuế GTGT`, `thuế TNDN`, `thuế TNCN`, `MST` (không dùng `VAT`, `CIT`, `PIT` trong văn bản pháp lý tiếng Việt). Kỳ báo cáo viết số La Mã: `Quý I`, `Quý II`, `Quý III`, `Quý IV` (không viết `Q4`).
* **Cấm tuyệt đối ngôn ngữ cam kết sinh lời:** Không viết `cam kết lợi nhuận`, `đảm bảo sinh lời`, `bảo toàn vốn`, `đầu tư không rủi ro`, `chắc chắn có lãi`. Chỉ dùng `lợi nhuận kỳ vọng` kèm cảnh báo rủi ro, và chuyển bộ phận pháp chế duyệt.
* **Minh bạch lãi suất (TT 43/2016 & TT 18/2019):** Khi nêu `Lãi suất 0%` phải công khai rõ các loại phí đi kèm và tổng chi phí thực tế ngay bên cạnh.
* **Định dạng bảng tài chính:** Số âm đặt trong ngoặc đơn `(1.234)` (không dùng `-1.234`). Mọi bảng số liệu phải khai báo `Đơn vị tính` (`VND`, `triệu đồng`, `tỷ đồng`). Tránh dịch sai nghĩa: `equity` = `vốn chủ sở hữu` (không phải `sự công bằng`), `principal` = `nợ gốc / vốn gốc` (không phải `hiệu trưởng`).
* **Tài sản số (Luật 71/2025 & NQ 05/2025):** Không phải phương tiện thanh toán hợp pháp; chỉ được chào mời qua đơn vị được Bộ Tài chính cấp phép thí điểm.

### Module 5: Giáo dục & Học thuật (`--domain education`)
* **Đúng phạm vi:** Chỉ dùng cho giao tiếp nhà trường – giáo viên – phụ huynh – sinh viên và văn bản học vụ. (UI app học tập chuyển sang Module 1 `tech`; quảng cáo trung tâm/du học chuyển sang Module 3 `business`).
* **Thuật ngữ xếp loại bắt buộc theo Thông tư Bộ GD&ĐT:**
  * **THCS / THPT (TT 22/2021/TT-BGDĐT):** Chỉ dùng `Tốt` / `Khá` / `Đạt` / `Chưa đạt`. Đã **bãi bỏ** `Học sinh Tiên tiến` và xếp loại chung `Giỏi`/`Trung bình`.
  * **Tiểu học (TT 27/2020/TT-BGDĐT):** Đánh giá bằng nhận xét: `Hoàn thành tốt` / `Hoàn thành` / `Cần cố gắng` (không dịch thô thành `Cần cải thiện`).
  * **Đại học (TT 08/2021/TT-BGDĐT):** Dùng `tín chỉ` (không viết `tín dụng`), `đăng ký học phần`, `đề cương` (syllabus) phân biệt với `giáo trình` (textbook), `đạo văn` (plagiarism). GPA dùng dấu phẩy: `3,6/4,0` (`Xuất sắc` / `Giỏi` / `Khá`).
  * **Văn bằng (TT 21/2019/TT-BGDĐT):** Bản chính chỉ cấp 1 lần; khi mất chỉ được **`cấp bản sao từ sổ gốc`**, không viết "cấp lại bản chính".
* **Dữ liệu trẻ em (NĐ 13/2023/NĐ-CP):** Ứng dụng/sổ liên lạc điện tử xử lý điểm số học sinh cần có điều khoản đồng ý của phụ huynh/người giám hộ.

---

## Phần 5: Quy Trình Kiểm Tra Tự Động & Checklist Trước Khi Xuất Bản

Sau khi viết xong văn bản ra file, chạy ngay bộ kiểm tra hợp nhất (Python chuẩn, không cần cài thư viện ngoài):

```bash
# Kiểm tra chung (mùi AI + NFC + dấu thanh + chống dịch thô):
python3 scripts/validate_vietnamese.py <duong-dan-file.md>

# Kiểm tra kèm quy tắc chuyên ngành (tech | landing | business | finance | education):
python3 scripts/validate_vietnamese.py <duong-dan-file.md> --domain finance

# Tự động sửa lỗi Unicode NFD sang NFC tại chỗ:
python3 scripts/validate_vietnamese.py <duong-dan-file.md> --domain landing --fix-nfc
```

### Checklist 8 điểm (khi viết nhanh trực tiếp trong khung chat)
1. [ ] Câu đầu tiên vào thẳng vấn đề (không *"Trong bối cảnh..."*)?
2. [ ] Toàn bài giữ **đúng 1 hệ xưng hô** phù hợp kênh/ngành (không `bạn` trong B2B, RFC hay giáo viên → học sinh)?
3. [ ] Đúng **Unicode NFC** và thống nhất **1 kiểu dấu thanh** (`hoà`, `hoá`, `thuỷ`, `khoẻ`)?
4. [ ] Đã xoá sạch dấu `—` thừa, đuôi câu rỗng (`..., qua đó khẳng định...`), từ sáo mòn LLM và cụm dịch thô (`Học thêm`, `cam kết` thay cho `commit`)?
5. [ ] Nhịp câu có độ dài ngắn xen kẽ, không rập khuôn danh sách `- **In đậm:** câu đều nhau`?
6. [ ] Số, tiền tệ, ngày tháng đúng chuẩn Việt Nam (`1.000.000 ₫`, `3,5%`, `dd/MM/yyyy`, `m²`)?
7. [ ] Đã tuân thủ quy tắc pháp lý/thuật ngữ của chuyên ngành tương ứng (cấm `số 1` vô căn cứ, TT 99/2025, TT 22/2021, ZNS ≤400 ký tự)?
8. [ ] Câu kết dứt khoát, không *"Tóm lại... thách thức và triển vọng"*, không sót lời rào đón của AI?
