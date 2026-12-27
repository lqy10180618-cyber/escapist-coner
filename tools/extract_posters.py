#!/usr/bin/env python3
"""Extract poster images embedded in an escapist-coner full-backup JSON."""
import argparse, base64, json, re
from pathlib import Path
MIME_EXT={"image/jpeg":"jpg","image/png":"png","image/webp":"webp"}
def safe_id(value,fallback): return re.sub(r"[^A-Za-z0-9._-]","_",str(value or fallback))
def main():
 p=argparse.ArgumentParser(description="Extract posters from escapist-coner JSON backups.")
 p.add_argument("backup_json")
 p.add_argument("--output-dir",default="posters")
 p.add_argument("--manifest",default=None)
 a=p.parse_args()
 source=Path(a.backup_json);out=Path(a.output_dir);out.mkdir(parents=True,exist_ok=True)
 manifest_path=Path(a.manifest) if a.manifest else out/"manifest.json"
 data=json.loads(source.read_text(encoding="utf-8"));records=data.get("records",[])
 result={"backupFile":source.name,"exportedAt":data.get("exportedAt"),"totalRecords":len(records),"posterCount":0,"missing":[],"records":[]}
 seen=set()
 for i,r in enumerate(records,1):
  rid=safe_id(r.get("id"),f"record-{i}");poster=r.get("poster")
  if not poster: result["missing"].append({"id":r.get("id"),"title":r.get("title","")});continue
  m=re.fullmatch(r"data:(image/[A-Za-z0-9.+-]+);base64,([A-Za-z0-9+/=]+)",poster)
  if not m: raise ValueError(f"Malformed poster data: {rid}")
  mime,b64=m.groups()
  if mime not in MIME_EXT: raise ValueError(f"Unsupported image type: {mime}")
  raw=base64.b64decode(b64,validate=True)
  if mime=="image/jpeg" and not raw.startswith(b"\xff\xd8\xff"): raise ValueError(f"Invalid JPEG: {rid}")
  if mime=="image/png" and not raw.startswith(b"\x89PNG\r\n\x1a\n"): raise ValueError(f"Invalid PNG: {rid}")
  if mime=="image/webp" and not (raw.startswith(b"RIFF") and raw[8:12]==b"WEBP"): raise ValueError(f"Invalid WebP: {rid}")
  name=f"{rid}.{MIME_EXT[mime]}";relative=f"posters/{name}"
  if relative in seen: raise ValueError(f"Duplicate poster path: {relative}")
  seen.add(relative);(out/name).write_bytes(raw)
  result["records"].append({"id":r.get("id"),"title":r.get("title",""),"releaseYear":r.get("releaseYear"),"watchedYear":r.get("watchedYear"),"country":r.get("country",""),"category":r.get("category",""),"path":relative,"mime":mime,"bytes":len(raw)})
 result["posterCount"]=len(result["records"])
 manifest_path.parent.mkdir(parents=True,exist_ok=True)
 manifest_path.write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding="utf-8")
 print(f"Records: {len(records)} | Posters: {result['posterCount']} | Missing: {len(result['missing'])}")
 for x in result["missing"]: print("NO POSTER:",x.get("title"),x.get("id"))
if __name__=="__main__": main()
