#!/usr/bin/env python3
"""My Cursor Got Promoted — slot 2 revisi lane Meguri.

Revisi sesudah verdict panel sudut baru 12/18 TOLAK (A5 3-0,
A1 0-3, Postgres 0-3): gabung tiga kelas sekaligus — densitas
reversal A1 (tiap beat kerugian/reversal baru, bukan arahan
panggung), citra mengejutkan A5 (cursor dipromosikan HR), dan
suara monolog wit Postgres ("I'd click restart, but...").
Callback akhir membalik premis: yang bekerja tanpa saya yang
naik jabatan. Punch di kata terakhir, nol komentar meta.
Runner-up pendek: fridge applauds my salad. Duel internal
juara 6/6, rebut A1 + Postgres tipis, A5 tipis.
BELUM LOLOS, jangan submit sebelum verdict panel tertulis.
"""

import os
import sys
import tempfile

ENTRY = (
    "I'd click restart, but last time my cursor worked without "
    "me: sent the email, signed my name, answered my boss, "
    "ordered lunch, and HR promoted it over me."
)


def validate(text):
    if not isinstance(text, str):
        return False
    if not 1 <= len(text) <= 199:
        return False
    if text != text.strip() or "\n" in text or "\r" in text:
        return False
    return text.isascii() and bool(text.strip())


def output_dir():
    candidates = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        candidates.append(env_dir)
    candidates.append("/output")
    candidates.append(os.path.join(os.getcwd(), "output"))
    for path in candidates:
        try:
            os.makedirs(path, exist_ok=True)
            if os.path.isdir(path) and os.access(path, os.W_OK):
                return path
        except OSError:
            continue
    return tempfile.mkdtemp(prefix="restart-required-revisi2-")


def main():
    if not validate(ENTRY):
        print("entry failed validation", file=sys.stderr)
        return 1
    directory = output_dir()
    target = os.path.join(directory, "entry.txt")
    fd, tmp_path = tempfile.mkstemp(dir=directory, prefix=".entry-")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as handle:
            handle.write(ENTRY)
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, target)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
