# `viet-tieng-viet-chuan` — Skill Viết Tiếng Việt Chuẩn Toàn Diện cho AI Agent

Một thư mục skill **duy nhất, độc lập (zero dependencies)** tích hợp trọn bộ:
- **`viet-tu-nhien`** (7 màng lọc khử mùi AI `WP:AISIGNS`, chống dịch thô, nhịp câu tự nhiên, Unicode NFC, dấu thanh kiểu mới).
- **5 chuyên ngành viết tiếng Việt:** Kỹ thuật & Sản phẩm (`tech`), Landing Page & BĐS (`landing`), Bán hàng / B2B / Zalo ZNS (`business`), Tài chính & Hoá đơn (`finance`), Giáo dục & Học thuật (`education`).
- **Công cụ kiểm lỗi tự động:** `scripts/validate_vietnamese.py` (chạy bằng Python 3 có sẵn, không cần cài gói ngoài).

---

## Cách đưa cho AI Agent khác học

Chỉ cần copy nguyên thư mục `viet-tieng-viet-chuan/` này vào thư mục skills của AI Agent bạn đang dùng:

| AI Agent / Nền tảng | Vị trí đặt thư mục `viet-tieng-viet-chuan/` |
|---|---|
| **Google Antigravity** | `~/.gemini/config/skills/viet-tieng-viet-chuan/` (hoặc `.agents/skills/` trong dự án) |
| **Claude Code** | `~/.claude/skills/viet-tieng-viet-chuan/` (hoặc `.claude/skills/` trong dự án) |
| **Cursor** | `.cursor/skills/viet-tieng-viet-chuan/` |
| **Codex / Gemini CLI** | `~/.agents/skills/viet-tieng-viet-chuan/` |
| **ChatGPT Custom GPT / Gemini Gem** | Tải trực tiếp 2 file `SKILL.md` và `references/domains-cheat-sheet.md` lên mục Knowledge / Instructions |

## Kiểm tra nhanh văn bản bằng dòng lệnh

```bash
python3 scripts/validate_vietnamese.py bai-viet.md --domain general --fix-nfc
python3 scripts/validate_vietnamese.py bctc-2026.md --domain finance
python3 scripts/validate_vietnamese.py email-b2b.md --domain business
python3 scripts/validate_vietnamese.py hoc-ba.md --domain education
```
