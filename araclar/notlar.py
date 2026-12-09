"""KONUSMA.md'deki '**N · Başlık**' bloklarını slides.md'deki N. slaydın sonuna <!-- --> notu olarak ekler.
Var olan notları (<!-- ... --> ile biten blok) önce kaldırır. Kullanım: python3 araclar/notlar.py IPUCLARI.md slides/slides.md"""
import re, sys

konusma, slides = sys.argv[1], sys.argv[2]

notes = {}
cur = None
for line in open(konusma, encoding="utf-8"):
    m = re.match(r"^\*\*(\d+) · (.+)\*\*\s*$", line)
    if m:
        cur = int(m.group(1)); notes[cur] = []
        continue
    if line.startswith("## ") or line.startswith("---"):
        cur = None; continue
    if cur is not None and line.strip():
        notes[cur].append(line.strip())

text = open(slides, encoding="utf-8").read()
lines = text.split("\n")

# Slayt sınırları: ilk frontmatter + her '---' ayırıcı (ardından 'key: value' satırları ve '---' gelirse o da frontmatter)
slides_ = []  # her eleman: (header_lines, body_lines)
i = 0
def read_fm(i):
    # lines[i] == '---'; frontmatter mı?
    j = i + 1
    while j < len(lines) and re.match(r"^[A-Za-z][\w-]*:\s?.*$|^\s+.*$", lines[j]) and lines[j] != "---":
        j += 1
    if j < len(lines) and lines[j] == "---" and j > i + 1:
        return j + 1, lines[i:j + 1]
    return i + 1, [lines[i]]

assert lines[0] == "---"
i, hdr = read_fm(0)
body = []
while i < len(lines):
    if lines[i] == "---":
        slides_.append((hdr, body))
        i, hdr = read_fm(i)
        body = []
    else:
        body.append(lines[i]); i += 1
slides_.append((hdr, body))

print("slayt sayısı:", len(slides_), "not sayısı:", len(notes))
out = []
for n, (hdr, body) in enumerate(slides_, 1):
    while True:
        while body and not body[-1].strip():
            body.pop()
        if body and body[-1].strip() == "-->" and "<!--" in body:
            k = len(body) - 1 - body[::-1].index("<!--")
            body = body[:k]
            continue
        break
    if n in notes:
        body = body + ["", "<!--", "\n\n".join(notes[n]), "-->"]
    out += hdr + body + [""]
open(slides, "w", encoding="utf-8").write("\n".join(out))
