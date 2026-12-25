#!/usr/bin/env python3
"""
Unified Vietnamese Writing Validator (`viet-tieng-viet-chuan`)
Combines:
  - Unicode NFC check (+ optional --fix-nfc)
  - Tone-mark consistency (kiểu mới vs kiểu cũ)
  - AI-writing tells (WP:AISIGNS) & Anti-Calque
  - 5 Domain Compliance Modules: tech, landing, business, finance, education

Zero external dependencies (Python 3 stdlib only).
"""

import argparse
import re
import sys
import unicodedata
from pathlib import Path

OLD_TONES = re.compile(r"\b(hòa|hóa|xóa|thủy|tủy|tùy|khỏe|họa|tòa|xòa|lòa|qủa|quả)\b", re.IGNORECASE)
NEW_TONES = re.compile(r"\b(hoà|hoá|xoá|thuỷ|tuỷ|tuỳ|khoẻ|hoạ|toà|xoà|loà)\b", re.IGNORECASE)

AI_OPENERS = [
    r"trong bối cảnh (kỷ nguyên|thế giới|cuộc sống|hiện đại)",
    r"trong cuộc sống hiện đại ngày nay",
    r"đóng vai trò vô cùng (quan trọng|then chốt)",
]

AI_CLICHES = [
    r"bức tranh toàn cảnh",
    r"bức tranh đa sắc",
    r"đào sâu vào bản chất",
    r"ngọn hải đăng",
    r"hệ sinh thái toàn diện",
    r"mở ra một chương mới",
    r"minh chứng sống động",
    r"cột mốc mang tính bước ngoặt",
    r"qua đó khẳng định",
    r"từ đó khẳng định",
    r"góp phần tô điểm",
    r"không thể phủ nhận rằng",
    r"các chuyên gia nhận định rằng",
    r"nhiều nhà quan sát cho rằng",
]

CALQUES = [
    (r"\bhọc thêm\b", "Nghi ngờ dịch thô CTA 'Learn more' -> dùng 'Tìm hiểu thêm' (bỏ qua nếu nói về đi học thêm)"),
    (r"\bgiải pháp một cửa\b", "Dịch thô 'one-stop solution' -> dùng 'giải pháp trọn gói'"),
    (r"\blời chào tốt nhất\b", "Dịch thô 'Best regards' -> dùng 'Trân trọng'"),
    (r"\btriển khai (đến|lên) sản xuất\b", "Dịch thô 'deploy to production' -> giữ nguyên 'deploy lên production'"),
    (r"\bnhư một\s+\w+,\s*tôi muốn\b", "Dịch thô User Story 'As a..., I want' -> dùng 'Là [vai trò], tôi muốn'"),
]

SUPERLATIVES = re.compile(
    r"\b(số\s*1|số một|tốt nhất|duy nhất|hàng đầu|bán chạy nhất|cao nhất thị trường)\b",
    re.IGNORECASE,
)

US_NUMBER_FMT = re.compile(r"\b\d{1,3},\d{3}(?:,\d{3})+\b")


def check_text(text: str, domain: str) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []

    # 1. Unicode NFC
    if text != unicodedata.normalize("NFC", text):
        errors.append("[NFC001] Phát hiện ký tự Unicode NFD (tổ hợp). Chạy kèm --fix-nfc để chuẩn hoá sang NFC.")

    # 2. Tone-mark mixing
    old_hits = set(m.group(0).lower() for m in OLD_TONES.finditer(text) if m.group(0).lower() != "quả")
    new_hits = set(m.group(0).lower() for m in NEW_TONES.finditer(text))
    if old_hits and new_hits:
        warnings.append(
            f"[TONE001] Trộn lẫn dấu thanh kiểu cũ ({', '.join(sorted(old_hits))}) và kiểu mới ({', '.join(sorted(new_hits))})."
        )

    # 3. AI tells (WP:AISIGNS)
    first_chunk = text[:240].lower()
    for pat in AI_OPENERS:
        if re.search(pat, first_chunk):
            warnings.append(f"[AI001] Mở bài sáo rỗng kiểu AI: khớp mẫu '{pat}'. Hãy vào thẳng vấn đề.")

    for pat in AI_CLICHES:
        if re.search(pat, text, re.IGNORECASE):
            warnings.append(f"[AI002] Cụm từ sáo mòn của LLM: '{pat}'.")

    em_dashes = text.count("—")
    if em_dashes >= 2:
        warnings.append(f"[AI003] Xuất hiện {em_dashes} dấu gạch ngang dài (—). Nên thay bằng dấu phẩy, ngoặc đơn hoặc tách câu.")

    not_only = len(re.findall(r"không chỉ\b.{1,60}\bmà còn\b", text, re.IGNORECASE))
    if not_only >= 2:
        warnings.append(f"[AI004] Lặp cấu trúc 'không chỉ... mà còn' ({not_only} lần).")

    for pat, msg in CALQUES:
        if re.search(pat, text, re.IGNORECASE):
            warnings.append(f"[CALQUE] {msg}")

    # 4. US-style comma-grouped thousands (e.g. 2,500,000)
    us_nums = US_NUMBER_FMT.findall(text)
    if us_nums:
        errors.append(f"[FMT001] Số định dạng kiểu Mỹ ({', '.join(us_nums[:3])}). Tiếng Việt dùng dấu chấm phân cách hàng nghìn (VD: 2.500.000).")

    # 5. Domain-specific rules
    if domain in ("landing", "business", "finance", "tech"):
        sups = [m.group(0) for m in SUPERLATIVES.finditer(text)]
        if sups and "<!-- proof:" not in text.lower():
            warnings.append(
                f"[LAW001] Từ so sánh nhất cần chứng cứ hợp pháp theo Luật Quảng cáo Đ.8 K.11: {', '.join(set(sups))}."
            )

    if domain == "tech":
        if re.search(r"\bcam kết\s+(mã|code|thay đổi|nhánh|git)\b", text, re.IGNORECASE):
            errors.append("[TECH001] Dịch sai 'commit' thành 'cam kết' -> giữ nguyên 'commit'.")
        if re.search(r"\{\s*\w+\s*,\s*plural\s*,[^}]*\b(one|few|many)\s*\{", text):
            errors.append("[TECH002] Lỗi ICU plural tiếng Việt: chỉ được dùng nhánh 'other' (không dùng one/few/many).")

    if domain == "business":
        if re.search(r"\bchào bạn\b", text, re.IGNORECASE):
            warnings.append("[BIZ001] Phát hiện 'Chào bạn'. Nếu đây là email B2B/báo giá/nhắc nợ, phải dùng 'anh/chị'.")
        if re.search(r"giảm\s+(?:tới\s+|đến\s+)?([5-9]\d|100)\s*%", text, re.IGNORECASE):
            m = re.search(r"giảm\s+(?:tới\s+|đến\s+)?(\d+)\s*%", text, re.IGNORECASE)
            if m and int(m.group(1)) > 50 and "khuyen-mai-tap-trung" not in text.lower():
                warnings.append(f"[BIZ002] Khuyến mại giảm {m.group(1)}% (>50%) cần thuộc chương trình khuyến mại tập trung đã đăng ký (NĐ 81/2018 & 128/2024).")

    if domain == "finance":
        if re.search(r"bảng cân đối kế toán", text, re.IGNORECASE):
            errors.append("[FIN001] Tên cũ 'Bảng cân đối kế toán' đã đổi thành 'Báo cáo tình hình tài chính' theo TT 99/2025/TT-BTC (từ 01/01/2026).")
        if re.search(r"(cam kết lợi nhuận|đảm bảo sinh lời|bảo toàn vốn|đầu tư không rủi ro|chắc chắn có lãi)", text, re.IGNORECASE):
            errors.append("[FIN002] Ngôn ngữ cam kết sinh lời bị cấm. Đổi sang 'lợi nhuận kỳ vọng' kèm cảnh báo rủi ro và gửi pháp chế duyệt.")
        if re.search(r"\b(PIT|CIT)\b", text):
            warnings.append("[FIN003] Dùng viết tắt tiếng Việt chuẩn: 'thuế TNCN', 'thuế TNDN', 'thuế GTGT'.")

    if domain == "education":
        if re.search(r"học sinh tiên tiến", text, re.IGNORECASE):
            errors.append("[EDU001] Danh hiệu 'Học sinh Tiên tiến' đã bãi bỏ theo TT 22/2021/TT-BGDĐT (dùng Tốt / Khá / Đạt / Chưa đạt).")
        if re.search(r"\bcần cải thiện\b", text, re.IGNORECASE):
            warnings.append("[EDU002] Tiểu học (TT 27/2020) dùng chuẩn 'Cần cố gắng', không dùng dịch thô 'Cần cải thiện'.")
        if re.search(r"cấp lại (bằng|bản chính)", text, re.IGNORECASE):
            errors.append("[EDU003] Theo TT 21/2019/TT-BGDĐT không cấp lại bản chính văn bằng -> dùng 'cấp bản sao từ sổ gốc'.")
        if re.search(r"\b\d\.\d\s*/\s*4\.0\b", text):
            errors.append("[EDU004] GPA tiếng Việt dùng dấu phẩy thập phân (VD: 3,6/4,0).")

    return errors, warnings


def main() -> int:
    ap = argparse.ArgumentParser(description="Kiểm tra chuẩn tiếng Việt (viet-tieng-viet-chuan)")
    ap.add_argument("path", help="Đường dẫn tới file văn bản (.md, .txt, .json)")
    ap.add_argument(
        "--domain",
        choices=["general", "tech", "landing", "business", "finance", "education"],
        default="general",
        help="Chuyên ngành kiểm tra bổ sung",
    )
    ap.add_argument("--fix-nfc", action="store_true", help="Tự động chuẩn hoá Unicode NFD sang NFC tại chỗ")
    args = ap.parse_args()

    p = Path(args.path)
    if not p.exists():
        print(f"ERROR: Không tìm thấy file: {p}", file=sys.stderr)
        return 2

    text = p.read_text(encoding="utf-8")
    if args.fix_nfc:
        fixed = unicodedata.normalize("NFC", text)
        if fixed != text:
            p.write_text(fixed, encoding="utf-8")
            text = fixed
            print(f"FIXED: Đã chuẩn hoá Unicode NFC cho {p}")

    errors, warnings = check_text(text, args.domain)

    for e in errors:
        print(f"ERROR   {e}")
    for w in warnings:
        print(f"WARNING {w}")

    if not errors and not warnings:
        print(f"OK: Văn bản đạt chuẩn viet-tieng-viet-chuan (domain={args.domain}).")
        return 0
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
