#!/usr/bin/env python3
"""Đồng bộ bài viết vault → blog/content với tên file ASCII (không dấu).

BẢN AN TOÀN (sửa 10/12/2026 theo đề xuất phòng marketing, anh Hoàng duyệt mục 6):
  - KHÔNG BAO GIỜ xoá file trong blog/content. Bản cũ xoá sạch rồi mới copy
    → chỉ cần nguồn rỗng/thiếu là mất trắng toàn bộ bài đã đăng (hiện 12 file).
  - Chặn cứng nếu thư mục nguồn không tồn tại hoặc rỗng (exit 2, không ghi gì).
  - Tự backup content/ trước khi ghi (~/.hermes/backups/data/<ts>-blog-content).
  - File trong blog không còn ở nguồn: chỉ BÁO; dùng --prune để chuyển vào backup
    (vẫn không xoá).

Cách dùng:
  python3 sync_blog_content.py                 # copy + backup, không xoá gì
  python3 sync_blog_content.py --dry-run       # chỉ in kế hoạch
  python3 sync_blog_content.py --from <dir>    # đổi thư mục nguồn
  python3 sync_blog_content.py --prune         # file thừa → chuyển vào backup
"""
import argparse
import datetime as dt
import os
import re
import shutil
import sys
import unicodedata

VAULT_CONTENT = os.path.expanduser("~/Tài liệu/HoangOS/05_Content")
BLOG_CONTENT = os.path.expanduser("~/blog/content")
BACKUP_ROOT = os.path.expanduser("~/.hermes/backups/data")


def to_ascii_slug(name: str) -> str:
    """Chuyển tên tiếng Việt có dấu → không dấu, thay space bằng -."""
    normalized = unicodedata.normalize("NFD", name)
    ascii_name = "".join(c for c in normalized if unicodedata.category(c) != "Mn")
    ascii_name = ascii_name.replace("Đ", "D").replace("đ", "d")
    ascii_name = ascii_name.replace(" ", "-")
    ascii_name = re.sub(r"[^a-zA-Z0-9-]", "", ascii_name)
    ascii_name = re.sub(r"-+", "-", ascii_name).strip("-")
    return ascii_name


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--from", dest="src", default=VAULT_CONTENT, help="thư mục nguồn")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--prune", action="store_true",
                    help="file thừa trong blog: chuyển vào backup (vẫn không xoá)")
    a = ap.parse_args()

    src = os.path.expanduser(a.src)
    if not os.path.isdir(src):
        print(f"⛔ DỪNG: thư mục nguồn không tồn tại: {src}")
        print("   Bản cũ sẽ xoá sạch blog/content rồi copy 0 file → mất toàn bộ bài. Đã chặn.")
        return 2

    files = sorted(f for f in os.listdir(src) if f.endswith(".md"))
    if not files:
        print(f"⛔ DỪNG: nguồn rỗng (0 file .md) tại {src} — không ghi gì vào blog.")
        return 2

    plan = []
    for f in files:
        new_name = f if f == "INDEX.md" else to_ascii_slug(f[:-3]) + ".md"
        plan.append((f, new_name))
    target_names = {n for _, n in plan}

    stale = []
    if os.path.isdir(BLOG_CONTENT):
        stale = [x for x in sorted(os.listdir(BLOG_CONTENT)) if x not in target_names]

    print(f"Nguồn: {src} → {len(plan)} bài")
    for old, new in plan:
        print(f"  {old} → {new}")
    if stale:
        action = "chuyển vào backup" if a.prune else "GIỮ NGUYÊN (không xoá)"
        print(f"⚠️ {len(stale)} file trong blog/content không có ở nguồn — {action}:")
        for x in stale:
            print(f"  - {x}")

    if a.dry_run:
        print("\n[dry-run] không ghi gì.")
        return 0

    os.makedirs(BLOG_CONTENT, exist_ok=True)
    ts = dt.datetime.now().strftime("%Y%m%d-%H%M%S")
    bk = os.path.join(BACKUP_ROOT, f"{ts}-blog-content")
    if os.path.isdir(BLOG_CONTENT) and os.listdir(BLOG_CONTENT):
        os.makedirs(bk, exist_ok=True)
        for x in os.listdir(BLOG_CONTENT):
            full = os.path.join(BLOG_CONTENT, x)
            if os.path.isfile(full):
                shutil.copy2(full, os.path.join(bk, x))
        print(f"📦 Backup: {bk}")

    for old, new in plan:
        shutil.copy2(os.path.join(src, old), os.path.join(BLOG_CONTENT, new))

    if a.prune and stale:
        os.makedirs(bk, exist_ok=True)
        for x in stale:
            dst = os.path.join(bk, x)
            if not os.path.exists(dst):
                shutil.copy2(os.path.join(BLOG_CONTENT, x), dst)
            os.replace(os.path.join(BLOG_CONTENT, x), dst)
        print(f"→ {len(stale)} file thừa đã chuyển vào backup (không xoá)")

    print(f"✅ Đã copy {len(plan)} bài vào {BLOG_CONTENT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
