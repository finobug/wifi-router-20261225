#!/usr/bin/env python3
"""Wi-Fi router excuse entry for make.fun (stdlib only)."""
import os
import pathlib

TEXT = "Sorry — I dropped the call on purpose. The second I heard 'quick sync,' I knew that meeting should have been an email."
LIMIT = 160


def main() -> None:
    assert len(TEXT) <= LIMIT, f"{len(TEXT)} chars exceeds limit {LIMIT}"
    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
