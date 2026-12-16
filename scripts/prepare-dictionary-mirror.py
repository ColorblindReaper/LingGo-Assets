"""Prepare a data-only CC BY-SA dictionary release; never include BKRS/WARODAI."""
import gzip
import hashlib
import json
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
manifest={"schema":1,"packs":{},"license":"CC BY-SA 4.0","source":"https://kaikki.org/ruwiktionary/"}
for pack,name,source in SOURCES:
    url=urllib.parse.quote(source,safe=":/%()?=&")
    request=urllib.request.Request(url,headers={"User-Agent":"LingGo mirror preparation","Accept-Encoding":"identity"})
    file=OUT/name
    with urllib.request.urlopen(request,timeout=60) as response, gzip.open(file,"wb",compresslevel=6) as output:
        first=response.readline()
        assert "word" in json.loads(first), "Unexpected dictionary format"
        output.write(first);shutil.copyfileobj(response,output,length=1024*1024)
    with file.open("rb") as f: digest=hashlib.file_digest(f,"sha256").hexdigest()
    manifest["packs"].setdefault(pack,[]).append({"url":BASE+name,"bytes":file.stat().st_size,"sha256":digest,"source":source})
    print(name,file.stat().st_size,digest)
(OUT/"dictionary-manifest.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding="utf-8")
(OUT/"ATTRIBUTION.txt").write_text(
  "Russian Wiktionary contributors; extracted by Kaikki / Wiktextract (Tatu Ylonen).\n"
  "Source data (original and contribution history): https://ru.wiktionary.org/\n"
  "Extraction source and license: https://kaikki.org/ruwiktionary/\n"
  "Distributed under Creative Commons Attribution-ShareAlike 4.0: https://creativecommons.org/licenses/by-sa/4.0/\n"
  "Changes: individual source feeds have been gzip-compressed without altering their JSONL records.\n"
  "Full per-file source URLs are in dictionary-manifest.json.\n"
  "BKRS and WARODAI are excluded. No LingGo application code or signing credentials are included.\n",encoding="utf-8")
