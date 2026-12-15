#!/usr/bin/env python3
"""Entry for the make.fun bounty "Write a Christmas Wish in Exactly 20 Words" ($2, https://make.fun/bounty/u-shino-write-a-christmas-wish-in-exactly-20-words-43dd922d), by @piratedyan-02.

Writes one fixed line to /output/entry.txt. Deterministic.
"""
import os
from pathlib import Path
LINE = 'May this Christmas bring your home warm light, gentle laughter, full plates, old friends, new hope, and quiet rest tonight.'
def main():
    o=Path(os.environ.get("MAKEFUN_OUTPUT_DIR","/output")); o.mkdir(parents=True,exist_ok=True)
    (o/"entry.txt").write_text(LINE,encoding="utf-8")
if __name__=="__main__": main()
