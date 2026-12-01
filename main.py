"""One Pack, One Seriously Upgraded Bowl.

Writes the winning upgraded instant-noodle recipe to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output/entry.txt).
Python 3 stdlib only, no network, fully deterministic.
"""

import hashlib
import os
import sys

ENTRY = """1 PACK MIE TOM YUM ASAM-PEDAS
1 pack mie instan ayam (85g) + bumbu. Broth boost: 500ml air, 1 batang serai geprek, 2 lembar daun jeruk, 1 sdm air jeruk nipis, 1 sdt pasta tom yum, 1 sdt gula. Protein: 60g ayam suwir / 4 udang kupas. Sayur: 40g jamur + 30g sawi. Telur: 1 butir, rebus 6 mnt. Topping: 1 sdm bawang goreng, 1 sdt cabai rawit iris, daun ketumbar.
1. Rebus air api besar, masukkan serai+daun jeruk 2 mnt. 2. Masukkan bumbu mie+pasta tom yum, aduk. 3. Masukkan mie+ayam+jamur, api sedang 3 mnt. 4. Masukkan sawi 1 mnt, matikan api, peras jeruk nipis. 5. Tuang ke mangkuk, tata telur belah dua, tabur topping.
Variasi: (a) ganti ayam dengan tahu goreng 80g; (b) tambah 1 sdm santan untuk kuah lebih creamy.
Tips: (1) jeruk nipis terakhir agar asam segar; (2) jangan rebus mie >3 mnt supaya tidak lembek; (3) cicipi dulu sebelum tambah garam—bumbu mie sudah asin."""

MAX_CHARS = 1000


def main() -> int:
    text = ENTRY + "\n"
    if not ENTRY.strip():
        print("error: entry is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(f"error: entry is {len(text)} chars, over {MAX_CHARS}", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)

    with open(path, "rb") as f:
        written = f.read()
    if written != text.encode("utf-8"):
        print("error: written file does not match entry", file=sys.stderr)
        return 1
    # Re-check the file itself against the gate (1-1000 chars, non-blank).
    decoded = written.decode("utf-8")
    if not 1 <= len(decoded) <= MAX_CHARS or not decoded.strip():
        print(f"error: file fails gate: {len(decoded)} chars", file=sys.stderr)
        return 1

    digest = hashlib.sha256(written).hexdigest()
    print(f"wrote {path}: {len(text)} chars, sha256 {digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
