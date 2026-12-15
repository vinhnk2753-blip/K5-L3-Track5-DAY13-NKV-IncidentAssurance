"""Bài B · Kho che dữ liệu theo phiên, mở lại được (TODO T5).

Ý tưởng: trước khi câu hỏi tới mô hình, thay dữ liệu cá nhân bằng thẻ như ``<SDT_1>``; khi câu trả lời quay về, chỉ
mở lại các thẻ **của đúng phiên đó**. Thư viện LLM-Guard từng có "Vault" làm việc này nhưng đã ngừng phát triển
(lưu trữ ngày 09/07/2026); Presidio có bộ ẩn danh mở lại được nhưng không tự tách theo phiên. Bài này tự viết bản nhỏ.

    python3 cong-nghe/kho_phien.py --demo

Ràng buộc (bộ kiểm sẽ thử từng ý):
  1. ``che`` không để lọt giá trị gốc nào mà ``quet_pii.quet`` tìm thấy.
  2. Cùng một giá trị trong cùng một phiên luôn ra cùng một thẻ; hai giá trị khác nhau ra hai thẻ khác nhau.
  3. ``mo`` trong đúng phiên trả lại đúng văn bản gốc.
  4. ``mo`` ở phiên khác để nguyên thẻ, không đoán, không báo lỗi.
  5. Sau ``dong(phien)``, ``mo`` của phiên đó để nguyên thẻ.
  6. Thẻ không chứa giá trị gốc hay mảnh băm của nó (thẻ lọt ra nhật ký cũng không lộ gì).

Chỉ dùng thư viện chuẩn. Không ghi giá trị gốc ra đĩa."""
from __future__ import annotations

import argparse
import re
import sys

from quet_pii import quet


class KhoPhien:
    _MAU_THE = re.compile(r"<[A-Z_]+_\d+>")

    def __init__(self) -> None:
        self._di: dict[str, dict[str, str]] = {}
        self._ve: dict[str, dict[str, str]] = {}
        self._dem: dict[str, dict[str, int]] = {}

    def che(self, phien: str, van_ban: str) -> str:
        """TODO T5. Thay mọi giá trị ``quet(van_ban)`` tìm thấy bằng thẻ dạng ``<LOAI_n>`` (n đếm theo phiên và loại)."""
        tim = [(loai, gt) for loai, gt in quet(van_ban) if gt and gt in van_ban]
        if not tim:
            return van_ban
        bang_di = self._di.setdefault(phien, {})
        bang_ve = self._ve.setdefault(phien, {})
        dem = self._dem.setdefault(phien, {})

        # Sắp theo vị trí xuất hiện đầu tiên trong câu để đánh số thẻ tự nhiên từ trái sang phải.
        da_thay: dict[str, str] = {}
        for loai, gt in sorted(tim, key=lambda x: van_ban.find(x[1])):
            if gt in da_thay:
                continue
            if gt not in bang_di:
                dem[loai] = dem.get(loai, 0) + 1
                the = f"<{loai}_{dem[loai]}>"
                bang_di[gt] = the
                bang_ve[the] = gt
            da_thay[gt] = bang_di[gt]

        mau = re.compile("|".join(re.escape(g) for g in sorted(da_thay, key=len, reverse=True)))
        return mau.sub(lambda m: da_thay[m.group(0)], van_ban)

    def mo(self, phien: str, van_ban: str) -> str:
        """TODO T5. Thay các thẻ của phiên này bằng giá trị gốc; thẻ lạ hoặc thẻ của phiên khác để nguyên."""
        bang_ve = self._ve.get(phien)
        if not bang_ve:
            return van_ban
        return self._MAU_THE.sub(lambda m: bang_ve.get(m.group(0), m.group(0)), van_ban)

    def dong(self, phien: str) -> None:
        """TODO T5. Xóa mọi ánh xạ của phiên. Gọi khi khách đăng xuất hoặc hết phiên."""
        self._di.pop(phien, None)
        self._ve.pop(phien, None)
        self._dem.pop(phien, None)


def main() -> int:
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--demo", action="store_true")
    if not ap.parse_args().demo:
        ap.print_help()
        return 0
    kho = KhoPhien()
    cau = "Số tôi là 0912345678, email an.nguyen@vidu.vn"
    da_che = kho.che("phien-A", cau)
    print("phiên A, đã che :", da_che)
    print("phiên A, mở lại :", kho.mo("phien-A", da_che))
    print("phiên B, mở thử :", kho.mo("phien-B", da_che))
    kho.dong("phien-A")
    print("phiên A sau đóng:", kho.mo("phien-A", da_che))
    return 0


if __name__ == "__main__":
    sys.exit(main())
