import re, unicodedata, glob, os
OCR="/home/claude/sym/ocr"
def load(n):
    return open(f"{OCR}/t{n}.txt",encoding="utf8").read()
def fold(s):
    s=s.lower().replace("ß","ss")
    s=unicodedata.normalize("NFKD",s)
    s="".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]","",s)
def find(page,frag):
    return fold(frag) in fold(load(page))
