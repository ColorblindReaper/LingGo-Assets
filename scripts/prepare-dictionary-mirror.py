"""Publish licensed dictionary data only. BKRS terms are checked at source on each run."""
import gzip
import hashlib
import json
import re
from html.parser import HTMLParser
import shutil
import sys
import urllib.parse
import urllib.request
from pathlib import Path

OUT=Path(sys.argv[1] if len(sys.argv)>1 else "dictionary-mirror")
TAG=sys.argv[2] if len(sys.argv)>2 else "dictionary-preview"
BASE=f"https://github.com/ColorblindReaper/LingGo-Assets/releases/download/{TAG}/"
SOURCES=[
 ("zh-ru-kaikki","zh-ru-words.jsonl.gz","https://kaikki.org/ruwiktionary/Китайский%20(Гуаньхуа)/kaikki.org-dictionary-КитайскийГуаньхуа.jsonl"),
 ("zh-ru-kaikki","zh-ru-characters.jsonl.gz","https://kaikki.org/ruwiktionary/Китайский%20иероглиф/kaikki.org-dictionary-Китайскийиероглиф.jsonl"),
 ("ja-ru-kaikki","ja-ru-words.jsonl.gz","https://kaikki.org/ruwiktionary/Японский/kaikki.org-dictionary-Японский.jsonl")]
OUT.mkdir(parents=True,exist_ok=True)
manifest={"schema":1,"packs":{},"license":"Per-source; see ATTRIBUTION.txt","source":"https://kaikki.org/ruwiktionary/"}
for pack,name,source in SOURCES:
    url=urllib.parse.quote(source,safe=":/%()?=&")
    request=urllib.request.Request(url,headers={"User-Agent":"LingGo mirror preparation","Accept-Encoding":"identity"})
    file=OUT/name
    with urllib.request.urlopen(request,timeout=60) as response, gzip.open(file,"wb",compresslevel=6) as output:
        first=response.readline()
        assert "word" in json.loads(first), "Unexpected dictionary format"
        output.write(first);shutil.copyfileobj(response,output,length=1024*1024)
    with file.open("rb") as f: digest=hashlib.file_digest(f,"sha256").hexdigest()
    manifest["packs"].setdefault(pack,[]).append({"url":BASE+name,"bytes":file.stat().st_size,"sha256":digest,"source":source,"license":"CC BY-SA 4.0"})
    print(name,file.stat().st_size,digest)
# Full BKRS archive is distributed unchanged under its original source terms.
bkrs_page="https://bkrs.info/p47"
headers={"User-Agent":"LingGo dictionary mirror","Accept-Encoding":"identity"}
def get(url):
    return urllib.request.urlopen(urllib.request.Request(url,headers=headers),timeout=90)
with get(bkrs_page) as response:
    page=response.read(2*1024*1024).decode("utf-8","replace")
class VisibleText(HTMLParser):
    def __init__(self): super().__init__();self.parts=[]
    def handle_data(self,data): self.parts.append(data)
parser=VisibleText();parser.feed(page)
notice=" ".join(" ".join(parser.parts).split())
permission="Базы можно использовать свободно в любых целях"
assert permission.casefold() in notice.casefold(), "BKRS source terms changed; manual review required"
# Pin the exact archive verified in the private compatibility run and approved for
# public distribution by the owner of LingGo-Assets. Future snapshots need review.
bkrs_source="https://bkrs.info/downloads/daily/dabkrs_261216.gz"
bkrs_sha256="93a2076052aeadcbc839121212adbe5fb192c21d6dbffda2244d95be01fe7bc3"
bkrs_bytes=87908335
assert urllib.parse.urlparse(bkrs_source).hostname=="bkrs.info"
name="bkrs-original.gz"
file=OUT/name
with get(bkrs_source) as response,file.open("wb") as output:
    expected=int(response.headers.get("Content-Length") or 0)
    shutil.copyfileobj(response,output,length=1024*1024)
assert file.stat().st_size==bkrs_bytes and (expected==0 or file.stat().st_size==expected)
with file.open("rb") as f: digest=hashlib.file_digest(f,"sha256").hexdigest()
assert digest==bkrs_sha256, "BKRS content differs from approved snapshot"
# Verify gzip checksum and size to EOF before publication.
with gzip.open(file,"rb") as f:
    expanded=0
    while block:=f.read(1024*1024): expanded+=len(block)
assert expanded>100_000_000
manifest["packs"]["zh-ru-bkrs"]=[{"url":BASE+name,"bytes":file.stat().st_size,"sha256":digest,
                                  "source":bkrs_source,"license":"BKRS source terms","terms":bkrs_page}]
print("BKRS terms verified:",permission)
print(name,file.stat().st_size,digest,"uncompressed bytes",expanded)
(OUT/"dictionary-manifest.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding="utf-8")
(OUT/"ATTRIBUTION.txt").write_text(
  "Russian Wiktionary contributors; extracted by Kaikki / Wiktextract (Tatu Ylonen).\n"
  "Source data (original and contribution history): https://ru.wiktionary.org/\n"
  "Extraction source and license: https://kaikki.org/ruwiktionary/\n"
  "Distributed under Creative Commons Attribution-ShareAlike 4.0: https://creativecommons.org/licenses/by-sa/4.0/\n"
  "Changes: individual source feeds have been gzip-compressed without altering their JSONL records.\n"
  "Full per-file source URLs are in dictionary-manifest.json.\n"
  "BKRS contributors: https://bkrs.info/ (source usage terms: https://bkrs.info/p47).\n"
  "BKRS archive is reproduced unchanged from the verified 2026-12-16 daily dump, with explicit source credit.\n"
  "Source terms state that the databases may be used freely for any purpose. This is not a CC BY-SA declaration for BKRS.\n"
  "WARODAI is excluded. No LingGo application code or signing credentials are included.\n",encoding="utf-8")
